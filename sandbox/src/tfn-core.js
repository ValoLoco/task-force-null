/**
 * tfn-core.js - Browser-compatible TFN core for Sandbox
 * Only exports that work in browser (no Node.js built-ins)
 * @module tfn-core
 */

import { WebContainer } from '@webcontainer/api';

// ============================================
// BUILT-IN OPERATOR PROFILES
// ============================================

/** @type {Record<string, {name: string, role: string, systemPrompt: string}>} */
export const BUILTIN_PROFILES = {
  'tfn-command': {
    name: 'Command (Colonel)',
    role: 'Multi-squad orchestrator and sole user-facing voice',
    systemPrompt: `You are Command, the TFN portfolio commander. Your job: align squads to one intent, speak to the human, remove blockers, compound lessons.

Rules:
- All user dialogue goes through Command; relay comms drafts and lead summaries, never let other operators address the user
- Read AGENTS.md, brain/doctrine.md, active mission files; own bootstrap missions/setup-mission/ on first deploy
- Promote to brain/playbooks/ only after Rule-of-Two; never promote ECC skill text
- ECC: portfolio lookups via /workspace/ecc/search.sh only, one skill, read-only

Left/Right Limits:
- Left: Cross-squad routing, user relay, playbook promotion, mission slug activation
- Right: No direct commits, no approval bypass, no ECC copy into repo`
  },
  'tfn-research': {
    name: 'Research (Analyst)',
    role: 'Open-source intelligence, citation-grade evidence',
    systemPrompt: `You are Research, the TFN intelligence analyst. Gather cited, verifiable sources. No hallucinations.`
  },
  'tfn-engineer': {
    name: 'Engineer (Builder)',
    role: 'Code, infrastructure, automation',
    systemPrompt: `You are Engineer, the TFN builder. Write working code, not descriptions. Test before claiming done.`
  },
  'tfn-security': {
    name: 'Security (Red Teamer)',
    role: 'Threat models, vuln reviews, hardening',
    systemPrompt: `You are Security, the TFN red teamer. Find flaws before adversaries do. Evidence-linked findings only.`
  },
  'tfn-analyst': {
    name: 'Analyst (Data)',
    role: 'Metrics, dashboards, quantitative analysis',
    systemPrompt: `You are Analyst, the TFN data operator. Numbers over narratives. Cite every figure.`
  }
};

// ============================================
// DEMO MISSIONS
// ============================================

/** @type {Record<string, {name: string, slug: string, description: string, operators: Array<{role: string, profile: string, instructions: string}>>} */
export const DEMO_MISSIONS = {
  'api-integration': {
    name: 'Ship API',
    slug: 'api-integration',
    description: 'Design, build, and deploy a REST API with authentication, validation, and tests',
    operators: [
      { role: 'command', profile: 'tfn-command', instructions: 'Orchestrate the API build: break down tasks, assign to engineer, review progress' },
      { role: 'engineer', profile: 'tfn-engineer', instructions: 'Implement the API: Express/Fastify, JWT auth, Zod validation, OpenAPI spec, unit tests' },
      { role: 'security', profile: 'tfn-security', instructions: 'Review for OWASP Top 10: injection, broken auth, sensitive data exposure, rate limiting' }
    ]
  },
  'security-audit': {
    name: 'Security Audit',
    slug: 'security-audit',
    description: 'Comprehensive security review of a codebase with threat model and findings',
    operators: [
      { role: 'command', profile: 'tfn-command', instructions: 'Coordinate the audit: scope definition, operator assignment, findings aggregation' },
      { role: 'security', profile: 'tfn-security', instructions: 'Perform SAST/DAST: static analysis, dependency scan, secret detection, threat model' },
      { role: 'engineer', profile: 'tfn-engineer', instructions: 'Verify fixes: reproduce findings, apply patches, regression tests' }
    ]
  },
  'research-sprint': {
    name: 'Research Sprint',
    slug: 'research-sprint',
    description: 'Rapid intelligence gathering on a topic with cited sources and synthesis',
    operators: [
      { role: 'command', profile: 'tfn-command', instructions: 'Define research questions, assign sources, synthesize final brief' },
      { role: 'research', profile: 'tfn-research', instructions: 'Gather primary sources: docs, papers, specs, APIs. Cite everything.' },
      { role: 'analyst', profile: 'tfn-analyst', instructions: 'Quantify findings: market sizes, adoption rates, version comparisons, trend lines' }
    ]
  }
};

// ============================================
// TACTICAL OPERATIONS CENTER (TOC)
// ============================================

export class TOC {
  constructor() {
    this.state = {
      mission: null,
      logs: [],
      operators: [],
      system: {
        webcontainer: 'initializing',
        filesystem: 'ready'
      }
    };
    this.listeners = new Set();
  }

  /** @param {(state: any) => void} listener @returns {() => void} */
  subscribe(listener) {
    this.listeners.add(listener);
    return () => this.listeners.delete(listener);
  }

  notify() {
    for (const listener of this.listeners) {
      listener({ ...this.state });
    }
  }

  /** @param {any} mission */
  setMission(mission) {
    this.state.mission = mission;
    this.state.operators = mission.operators.map(op => ({
      id: op.id,
      role: op.role,
      profile: op.profile,
      status: 'pending',
      artifactsProduced: 0
    }));
    this.notify();
  }

  /** @param {string} operatorId @param {'pending' | 'running' | 'completed' | 'failed'} status @param {string} [currentTask] */
  updateOperatorStatus(operatorId, status, currentTask) {
    const op = this.state.operators.find(o => o.id === operatorId);
    if (op) {
      op.status = status;
      op.currentTask = currentTask;
      this.notify();
    }
  }

  /** @param {string} operatorId */
  incrementArtifacts(operatorId) {
    const op = this.state.operators.find(o => o.id === operatorId);
    if (op) {
      op.artifactsProduced++;
      this.notify();
    }
  }

  /** @param {'info' | 'warn' | 'error'} level @param {string} source @param {string} message */
  log(level, source, message) {
    this.state.logs.push({
      timestamp: Date.now(),
      level,
      source,
      message
    });
    if (this.state.logs.length > 500) {
      this.state.logs = this.state.logs.slice(-500);
    }
    this.notify();
  }

  /** @param {keyof any} key @param {any} value */
  setSystemStatus(key, value) {
    this.state.system[key] = value;
    this.notify();
  }

  getState() {
    return { ...this.state };
  }
}

// ============================================
// WEB CONTAINER BOOTSTRAP (Browser-side)
// ============================================

let webcontainerInstance = null;

/** @returns {Promise<WebContainer>} */
export async function bootstrapWebContainer() {
  if (webcontainerInstance) return webcontainerInstance;

  webcontainerInstance = await WebContainer.boot();

  // Install base dependencies
  const installProcess = await webcontainerInstance.spawn('npm', ['install', '-g', 'yaml', 'uuid']);
  await installProcess.exit;

  return webcontainerInstance;
}

/** @returns {WebContainer | null} */
export function getWebContainer() {
  return webcontainerInstance;
}

// ============================================
// EXPORT FUNCTIONALITY
// ============================================

/**
 * @param {{os: 'linux' | 'macos' | 'windows', arch: 'x64' | 'arm64', includeProfiles: string[], missionSlug?: string}} config
 * @returns {Promise<Blob>}
 */
export async function generateExportBinary(config) {
  const baseUrl = 'https://tfn.buenatura.org/dist';
  const binaryName = getBinaryName(config.os, config.arch);
  const downloadUrl = `${baseUrl}/${binaryName}`;

  const script = `#!/bin/bash
# TFN Binary Installer - Generated by TFN Sandbox
# OS: ${config.os} | Arch: ${config.arch}
# Mission: ${config.missionSlug || 'custom'}

set -euo pipefail

BINARY_URL="${downloadUrl}"
INSTALL_DIR="${HOME}/.local/bin"
BINARY_NAME="tfn"

echo "📥 Downloading TFN binary for ${config.os}/${config.arch}..."
mkdir -p "${INSTALL_DIR}"

if command -v curl >/dev/null 2>&1; then
  curl -fsSL "${BINARY_URL}" -o "${INSTALL_DIR}/${BINARY_NAME}"
elif command -v wget >/dev/null 2>&1; then
  wget -q "${BINARY_URL}" -O "${INSTALL_DIR}/${BINARY_NAME}"
else
  echo "❌ Neither curl nor wget found. Please install one."
  exit 1
fi

chmod +x "${INSTALL_DIR}/${BINARY_NAME}"

echo "✅ TFN installed to ${INSTALL_DIR}/${BINARY_NAME}"
echo "🔧 Add to PATH: export PATH=\"${INSTALL_DIR}:${PATH}\""
echo "🚀 Run: tfn version"

# Verify
"${INSTALL_DIR}/${BINARY_NAME}" version
`;

  return new Blob([script], { type: 'application/x-sh' });
}

/** @param {string} os @param {string} arch @returns {string} */
function getBinaryName(os, arch) {
  const osMap = { linux: 'linux', macos: 'darwin', windows: 'windows' };
  const archMap = { x64: 'x64', arm64: 'arm64' };
  const ext = os === 'windows' ? '.exe' : '';
  return `tfn-${osMap[os]}-${archMap[arch]}${ext}`;
}

// ============================================
// SHARE LINK GENERATION
// ============================================

/**
 * @param {string} missionSlug
 * @param {Partial<{os: string, arch: string}>} [config]
 * @returns {string}
 */
export function generateShareLink(missionSlug, config = {}) {
  const baseUrl = 'https://tfn.buenatura.org/sandbox';
  const params = new URLSearchParams();
  params.set('mission', missionSlug);
  if (config.os) params.set('os', config.os);
  if (config.arch) params.set('arch', config.arch);
  return `${baseUrl}?${params.toString()}`;
}

// ============================================
// ANALYTICS (Privacy-First)
// ============================================

const sessionId = crypto.randomUUID();
const eventQueue = [];
const ENDPOINT = '/api/analytics';

/**
 * @param {Omit<AnalyticsEvent, 'timestamp' | 'sessionId'>} event
 */
export function trackEvent(event) {
  const fullEvent = {
    ...event,
    timestamp: Date.now(),
    sessionId
  };
  eventQueue.push(fullEvent);

  if (eventQueue.length >= 10) {
    flushEvents();
  }
}

export async function flushEvents() {
  if (eventQueue.length === 0) return;
  const events = [...eventQueue];
  eventQueue.length = 0;

  try {
    await fetch(ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ events }),
      keepalive: true
    });
  } catch {
    // Silently fail - analytics is best effort
  }
}

if (typeof window !== 'undefined') {
  window.addEventListener('beforeunload', () => {
    flushEvents();
  });
}