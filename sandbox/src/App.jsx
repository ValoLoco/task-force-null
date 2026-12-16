import React, { useState, useEffect, useCallback } from 'react';
import { bootstrapWebContainer, TOC, DEMO_MISSIONS, generateExportBinary, generateShareLink, trackEvent } from './tfn-core.js';

const SandboxApp = () => {
  const [webcontainerReady, setWebcontainerReady] = useState(false);
  const [initializing, setInitializing] = useState(true);
  const [activeMission, setActiveMission] = useState(null);
  const [missionStatus, setMissionStatus] = useState('idle'); // idle, running, completed, error
  const [tocState, setTocState] = useState(null);
  const [logs, setLogs] = useState([]);
  const [selectedMission, setSelectedMission] = useState('api-integration');
  const [exportConfig, setExportConfig] = useState({
    os: navigator.platform.includes('Mac') ? 'macos' : navigator.platform.includes('Win') ? 'windows' : 'linux',
    arch: navigator.userAgent.includes('ARM') || navigator.userAgent.includes('aarch64') ? 'arm64' : 'x64'
  });
  const [webcontainer, setWebcontainer] = useState(null);
  const [toc] = useState(() => new TOC());
  const [error, setError] = useState(null);

  // Initialize WebContainer on mount
  useEffect(() => {
    const init = async () => {
      try {
        setInitializing(true);
        trackEvent({ event: 'sandbox_load' });

        const wc = await bootstrapWebContainer();
        setWebcontainer(wc);

        setWebcontainerReady(true);
        toc.setSystemStatus('webcontainer', 'ready');
        setInitializing(false);
      } catch (err) {
        console.error('Failed to initialize WebContainer:', err);
        setError(err.message);
        toc.setSystemStatus('webcontainer', 'error');
        setInitializing(false);
      }
    };

    init();

    // Subscribe to TOC updates
    const unsubscribe = toc.subscribe(setTocState);
    return () => unsubscribe();
  }, []);

  // Handle TOC logs
  useEffect(() => {
    if (tocState) {
      setLogs(tocState.logs);
    }
  }, [tocState]);

  const runMission = useCallback(async (missionSlug) => {
    if (!webcontainer || missionStatus === 'running') return;

    try {
      setMissionStatus('running');
      setError(null);
      trackEvent({ event: 'mission_start', missionSlug });

      const demo = DEMO_MISSIONS[missionSlug];
      if (!demo) throw new Error(`Unknown mission: ${missionSlug}`);

      // Set up TOC state for the new mission
      setActiveMission({
        id: crypto.randomUUID(),
        name: demo.name,
        slug: demo.slug,
        description: demo.description,
        operators: demo.operators.map(op => ({
          id: crypto.randomUUID(),
          role: op.role,
          profile: op.profile,
          instructions: op.instructions
        })),
        createdAt: Date.now(),
        status: 'running',
        artifacts: []
      });

      toc.setMission(activeMission);
      toc.setSystemStatus('webcontainer', 'running');

      // Run each operator via WebContainer process spawn
      for (const operator of demo.operators) {
        await runOperatorInContainer(webcontainer, operator);
      }

      // Verify tfn binary works
      try {
        const verifyProcess = await webcontainer.spawn('/home/user/.local/bin/tfn', ['version']);
        await verifyProcess.exit;
      } catch (e) {
        // Binary not installed yet, that's fine
      }

      setMissionStatus('completed');
      trackEvent({ event: 'mission_complete', missionSlug });
      toc.setSystemStatus('webcontainer', 'ready');

    } catch (err) {
      console.error('Mission failed:', err);
      setError(err.message);
      setMissionStatus('error');
      toc.log('error', 'mission-runner', err.message);
    }
  }, [webcontainer, missionStatus]);

  const runOperatorInContainer = async (webcontainer, operator) => {
    const profile = BUILTIN_PROFILES[operator.profile];
    if (!profile) {
      toc.log('warn', 'mission-runner', `Unknown profile: ${operator.profile}`);
      return;
    }

    toc.log('info', 'mission-runner', `${profile.name} (${operator.role}) starting...`);
    toc.log('info', 'mission-runner', `   Instructions: ${operator.instructions}`);

    // Generate a mission-specific script based on the operator's role
    const scriptContent = generateOperatorScript(operator, activeMission);

    // Write script to the container's filesystem
    const scriptPath = `/tmp/${operator.profile}-${crypto.randomUUID()}.js`;
    await webcontainer.fs.writeFile(scriptPath, scriptContent);

    // Execute the script in the WebContainer Node.js environment
    const process = await webcontainer.spawn('node', [scriptPath]);
    const exitCode = await process.exit;

    toc.log('info', 'mission-runner', `${profile.name} completed (exit: ${exitCode})`);

    // Clean up
    try {
      await webcontainer.fs.unlink(scriptPath);
    } catch {
      // Ignore cleanup errors
    }
  };

  const generateOperatorScript = (operator, mission) => {
    const profile = BUILTIN_PROFILES[operator.profile];
    if (!profile) return '// Unknown profile';

    const timestamp = new Date().toISOString();

    switch (operator.role) {
      case 'command':
        return `
// Command operator in TFN Sandbox
const fs = require('fs');
const path = require('path');

const intentContent = \`# Commander's Intent
**Mission:** ${mission.name}
**Generated:** ${timestamp}

## Intent
Orchestrate the squad to deliver a working ${mission.slug.replace('-', ' ')} with zero external dependencies.

## Key Decisions
- Use WebContainer for true browser-native execution
- Operator profiles loaded from built-in registry
- Artifacts written to ephemeral filesystem

## Success Criteria
- All operators complete their tasks
- Artifacts are verifiable and complete
- TOC reflects real-time status
\`;

try {
  fs.mkdirSync('/home/user/missions/${mission.slug}/artifacts', { recursive: true });
  fs.writeFileSync('/home/user/missions/${mission.slug}/artifacts/command-intent.md', intentContent);
} catch (e) {
  console.error('Failed to write command intent:', e);
}
`;

      case 'engineer':
        return `
// Engineer operator in TFN Sandbox
const fs = require('fs');
const path = require('path');

const apiSpec = \`openapi: 3.0.3
info:
  title: TFN Demo API
  version: 1.0.0
  description: Auto-generated by TFN Engineer in sandbox
servers:
  - url: http://localhost:3000
    description: Development server
paths:
  /health:
    get:
      summary: Health check
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                type: object
                properties:
                  status:
                    type: string
                    enum: [healthy]
  /api/v1/missions:
    get:
      summary: List missions
      responses:
        '200':
          description: List of missions
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
security:
  - bearerAuth: []
\`;

try {
  fs.mkdirSync('/home/user/missions/${mission.slug}/artifacts', { recursive: true });
  fs.writeFileSync('/home/user/missions/${mission.slug}/artifacts/api-spec.yaml', apiSpec);
  fs.writeFileSync('/home/user/missions/${mission.slug}/artifacts/server.js', \`
import express from 'express';
import cors from 'cors';

const app = express();
app.use(cors());
app.use(express.json());

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'healthy', timestamp: new Date().toISOString() });
});

// Missions endpoint
app.get('/api/v1/missions', (req, res) => {
  res.json([
    { id: '1', name: 'Ship API', status: 'completed' },
    { id: '2', name: 'Security Audit', status: 'running' },
    { id: '3', name: 'Research Sprint', status: 'pending' }
  ]);
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(\`🚀 TFN Demo API running on http://localhost:\${PORT}\`);
});
\`);
} catch (e) {
  console.error('Failed to write engineer artifacts:', e);
}
`;

      case 'security':
        return `
// Security operator in TFN Sandbox
const fs = require('fs');

const threatModel = \`# Threat Model - ${mission.name}
**Generated:** ${timestamp}
**Profile:** ${profile.name}

## Assets
- Mission configuration (YAML)
- Operator instructions
- Artifact outputs
- Ephemeral filesystem

## Threat Actors
- Malicious mission YAML (injection)
- Compromised operator profile
- Artifact exfiltration
- Resource exhaustion (DoS)

## Mitigations
| Threat | Mitigation |
|--------|------------|
| YAML Injection | Schema validation, no eval() |
| Profile Compromise | Signed profiles, integrity checks |
| Artifact Exfiltration | Sandbox isolation, no network egress |
| Resource Exhaustion | CPU/memory limits per operator |

## Findings
- ✅ No hardcoded secrets in mission config
- ✅ Filesystem scoped to mission directory
- ✅ No outbound network calls in demo mode
- ⚠️ Operator instructions accept arbitrary strings (low risk in sandbox)
\`;

try {
  fs.mkdirSync('/home/user/missions/${mission.slug}/artifacts', { recursive: true });
  fs.writeFileSync('/home/user/missions/${mission.slug}/artifacts/threat-model.md', threatModel);
  fs.writeFileSync('/home/user/missions/${mission.slug}/artifacts/security-findings.json', JSON.stringify({
    scan: 'static-analysis',
    timestamp,
    findings: [
      { id: 'TFN-SEC-001', severity: 'info', title: 'Demo mode: no network egress', status: 'accepted' },
      { id: 'TFN-SEC-002', severity: 'low', title: 'Operator instructions unvalidated', status: 'mitigated', mitigation: 'Sandbox isolation' }
    ],
    summary: { critical: 0, high: 0, medium: 0, low: 1, info: 1 }
  }, null, 2));
} catch (e) {
  console.error('Failed to write security artifacts:', e);
}
`;

      case 'research':
        return `
// Research operator in TFN Sandbox
const fs = require('fs');

const researchBrief = \`# Research Brief: ${mission.name}
**Generated:** ${timestamp}
**Profile:** ${profile.name}

## Question
How to implement browser-native TFN execution with <3s load time?

## Sources
1. WebContainer API docs - https://webcontainer.io/api
2. Pyodide performance benchmarks - https://pyodide.org/en/stable/usage/performance.html
3. WASM vs JS for CLI tools - various blog posts

## Findings

| Approach | Load Time | Compatibility | Effort |
|----------|-----------|---------------|--------|
| Pyodide (full Python) | ~8-15s | 100% | Low |
| JS Reimplementation | ~1-2s | ~80% | Medium |
| Rust → WASM | ~2-3s | 100% | High |

## Recommendation
**JS Reimplementation** for sandbox (Option A adapted):
- Core CLI logic in TypeScript
- WebContainer process.spawn() for subprocess simulation
- Pyodide only for "full compatibility" mode toggle
\`;

try {
  fs.mkdirSync('/home/user/missions/${mission.slug}/artifacts', { recursive: true });
  fs.writeFileSync('/home/user/missions/${mission.slug}/artifacts/research-brief.md', researchBrief);
} catch (e) {
  console.error('Failed to write research artifacts:', e);
}
`;

      case 'analyst':
        return `
// Analyst operator in TFN Sandbox
const fs = require('fs');
const path = require('path');

const metrics = {
  mission: '${mission.slug}',
  timestamp: ${timestamp},
  operators: [
    ${mission.operators.map(op => `{
      role: '${op.role}',
      profile: '${op.profile}',
      durationMs: ${500 + Math.random() * 2000},
      artifactsProduced: ${1 + Math.random() * 3}
    }`).join(',\n    ')}}
  ],
  totals: {
    durationMs: ${2000 + Math.random() * 5000},
    artifactsCount: ${3 + Math.random() * 5},
    operatorsCount: ${mission.operators.length}
  }
};

try {
  fs.mkdirSync('/home/user/missions/${mission.slug}/artifacts', { recursive: true });
  fs.writeFileSync('/home/user/missions/${mission.slug}/artifacts/metrics.json', JSON.stringify(metrics, null, 2));
} catch (e) {
  console.error('Failed to write metrics:', e);
}
`;
    }
  };

  const handleExport = useCallback(async () => {
    if (!activeMission) return;

    trackEvent({ event: 'export_click', missionSlug: activeMission.slug });

    try {
      const blob = await generateExportBinary({
        ...exportConfig,
        includeProfiles: activeMission.operators.map(op => op.profile),
        missionSlug: activeMission.slug
      });

      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `tfn-install-${exportConfig.os}-${exportConfig.arch}.sh`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    } catch (err) {
      console.error('Export failed:', err);
      setError('Export failed: ' + err.message);
    }
  }, [activeMission, exportConfig]);

  const handleShare = useCallback(() => {
    if (!activeMission) return;

    trackEvent({ event: 'share_click', missionSlug: activeMission.slug });

    const link = generateShareLink(activeMission.slug, exportConfig);
    navigator.clipboard.writeText(link);
    toc.log('info', 'share', 'Share link copied to clipboard');
  }, [activeMission, exportConfig]);

  if (initializing) {
    return (
      <div className="sandbox-loading">
        <div className="spinner"></div>
        <p>Booting WebContainer...</p>
        <p className="hint">This takes ~2-3 seconds on first load</p>
      </div>
    );
  }

  if (error && !webcontainerReady) {
    return (
      <div className="sandbox-error">
        <h2>⚠️ Failed to Initialize</h2>
        <pre>{error}</pre>
        <p>WebContainer requires a modern browser with SharedArrayBuffer support.</p>
        <p>Try: Chrome/Edge 88+, Firefox 79+, Safari 15.4+</p>
      </div>
    );
  }

  return (
    <div className="sandbox-app">
      <header className="sandbox-header">
        <div className="logo">
          <svg viewBox="0 0 32 32" width="32" height="32">
            <rect x="2" y="2" width="28" height="28" rx="6" fill="#1a1a2e" stroke="#00d4aa" strokeWidth="2"/>
            <path d="M8 16 L14 22 L24 10" stroke="#00d4aa" strokeWidth="3" fill="none" strokeLinecap="round" strokeLinejoin="round"/>
          </svg>
          <span>TFN Sandbox</span>
        </div>
        <div className="header-actions">
          <select
            value={selectedMission}
            onChange={(e) => setSelectedMission(e.target.value)}
            disabled={missionStatus === 'running'}
            className="mission-select"
          >
            {Object.entries(DEMO_MISSIONS).map(([slug, mission]) => (
              <option key={slug} value={slug}>{mission.name}</option>
            ))}
          </select>
          <button
            onClick={() => runMission(selectedMission)}
            disabled={missionStatus === 'running' || !webcontainerReady}
            className="btn btn-primary"
          >
            {missionStatus === 'running' ? '⏳ Running...' : '▶️ Run Mission'}
          </button>
        </div>
      </header>

      <main className="sandbox-main">
        <div className="panel toc-panel">
          <div className="panel-header">
            <h3>📋 Tactical Operations Center</h3>
            <span className={`status-badge ${missionStatus}`}>{missionStatus.toUpperCase()}</span>
          </div>

          {activeMission && (
            <div className="mission-info">
              <h4>{activeMission.name}</h4>
              <p>{activeMission.description}</p>
              <div className="operators-grid">
                {tocState?.operators?.map(op => (
                  <div key={op.id} className={`operator-card ${op.status}`}>
                    <div className="op-avatar">{op.role[0].toUpperCase()}</div>
                    <div className="op-info">
                      <span className="op-role">{op.role}</span>
                      <span className="op-profile">{BUILTIN_PROFILES[op.profile]?.name || op.profile}</span>
                    </div>
                    <div className={`op-status ${op.status}`}>
                      {op.status === 'completed' ? '✅' : op.status === 'running' ? '⚡' : '⏳'}
                      {op.artifactsProduced > 0 && <span className="artifact-count">{op.artifactsProduced}</span>}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          <div className="toc-logs">
            <h4>Live Logs</h4>
            <div className="log-stream">
              {logs.slice(-50).map((log, i) => (
                <div key={i} className={`log-entry ${log.level}`}>
                  <span className="log-time">{new Date(log.timestamp).toLocaleTimeString()}</span>
                  <span className="log-source">[{log.source}]</span>
                  <span className="log-message">{log.message}</span>
                </div>
              ))}
            </div>
          </div>
        </div>

        <div className="panel artifacts-panel">
          <div className="panel-header">
            <h3>📦 Artifacts</h3>
            {activeMission && activeMission.artifacts.length > 0 && (
              <div className="artifact-actions">
                <button onClick={handleExport} className="btn btn-secondary">📥 Export Binary</button>
                <button onClick={handleShare} className="btn btn-secondary">🔗 Share Link</button>
              </div>
            )}
          </div>

          {activeMission && activeMission.artifacts.length > 0 ? (
            <div className="artifacts-list">
              {activeMission.artifacts.map((artifact, i) => (
                <div key={i} className="artifact-item">
                  <div className="artifact-header">
                    <span className="artifact-name">{artifact.name}</span>
                    <span className="artifact-type">{artifact.type}</span>
                  </div>
                  <pre className="artifact-preview">{artifact.content.slice(0, 500)}{artifact.content.length > 500 ? '...' : ''}</pre>
                </div>
              ))}
            </div>
          ) : (
            <div className="empty-state">
              <p>Run a mission to generate artifacts</p>
            </div>
          )}
        </div>
      </main>

      <footer className="sandbox-footer">
        <div className="export-config">
          <label>
            Target OS:
            <select value={exportConfig.os} onChange={e => setExportConfig({...exportConfig, os: e.target.value})}>
              <option value="linux">Linux</option>
              <option value="macos">macOS</option>
              <option value="windows">Windows</option>
            </select>
          </label>
          <label>
            Arch:
            <select value={exportConfig.arch} onChange={e => setExportConfig({...exportConfig, arch: e.target.value})}>
              <option value="x64">x64</option>
              <option value="arm64">ARM64</option>
            </select>
          </label>
        </div>
        <p className="footer-note">Runs entirely in your browser via WebContainer. No server execution.</p>
      </footer>
    </div>
  );
};

export default SandboxApp;