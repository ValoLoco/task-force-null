/**
 * WebContainer Bootstrap Script
 * Pre-installs dependencies and sets up the environment for TFN Sandbox
 * Run with: node bootstrap/webcontainer-bootstrap.js
 */

import { WebContainer } from '@webcontainer/api';
import * as fs from 'fs/promises';
import * as path from 'path';

async function bootstrap() {
  console.log('🚀 Booting WebContainer for TFN Sandbox...');
  
  const webcontainer = await WebContainer.boot();
  console.log('✅ WebContainer booted');
  
  // Create directory structure
  const dirs = [
    '/home/user',
    '/home/user/.tfn',
    '/home/user/.tfn/missions',
    '/home/user/.tfn/profiles',
    '/home/user/.tfn/cache',
    '/home/user/missions',
    '/home/user/brain',
    '/home/user/armory',
    '/home/user/.local/bin'
  ];
  
  for (const dir of dirs) {
    try {
      await webcontainer.fs.mkdir(dir, { recursive: true });
    } catch (e) {
      // Ignore exists errors
    }
  }
  console.log('📁 Directory structure created');
  
  // Install global npm packages
  const packages = ['yaml', 'uuid', 'express', 'cors'];
  console.log(`📦 Installing global packages: ${packages.join(', ')}`);
  
  const installProcess = await webcontainer.spawn('npm', ['install', '-g', ...packages]);
  const exitCode = await installProcess.exit;
  
  if (exitCode !== 0) {
    console.warn('⚠️ Some packages may have failed to install');
  } else {
    console.log('✅ Global packages installed');
  }
  
  // Write TFN profiles to filesystem
  const profiles = {
    'tfn-command': {
      name: 'Command (Colonel)',
      role: 'Multi-squad orchestrator and sole user-facing voice',
      systemPrompt: `You are Command, the TFN portfolio commander. Your job: align squads to one intent, speak to the human, remove blockers, compound lessons.`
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
  
  for (const [id, profile] of Object.entries(profiles)) {
    await webcontainer.fs.writeFile(
      `/home/user/.tfn/profiles/${id}.json`,
      JSON.stringify(profile, null, 2)
    );
  }
  console.log('👤 Operator profiles written');
  
  // Write demo missions
  const missions = {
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
  
  for (const [slug, mission] of Object.entries(missions)) {
    const missionDir = `/home/user/missions/${slug}`;
    await webcontainer.fs.mkdir(missionDir, { recursive: true });
    await webcontainer.fs.mkdir(`${missionDir}/artifacts`, { recursive: true });
    
    const missionYaml = `# Mission: ${mission.name}
slug: ${mission.slug}
description: ${mission.description}
operators:
${mission.operators.map(op => `  - role: ${op.role}
    profile: ${op.profile}
    instructions: "${op.instructions}"`).join('\n')}
created: ${new Date().toISOString()}
`;
    
    await webcontainer.fs.writeFile(`${missionDir}/mission.yaml`, missionYaml);
  }
  console.log('📋 Demo missions written');
  
  // Verify setup
  console.log('\n🔍 Verifying setup...');
  const checkDirs = await webcontainer.fs.readdir('/home/user', { withFileTypes: true });
  console.log('📂 /home/user contents:', checkDirs.map(d => d.name).join(', '));
  
  const checkProfiles = await webcontainer.fs.readdir('/home/user/.tfn/profiles', { withFileTypes: true });
  console.log('👤 Profiles:', checkProfiles.map(d => d.name).join(', '));
  
  const checkMissions = await webcontainer.fs.readdir('/home/user/missions', { withFileTypes: true });
  console.log('📋 Missions:', checkMissions.map(d => d.name).join(', '));
  
  console.log('\n✅ WebContainer bootstrap complete!');
  console.log('🌐 Ready to run TFN missions in the browser.');
  
  return webcontainer;
}

bootstrap().catch(err => {
  console.error('❌ Bootstrap failed:', err);
  process.exit(1);
});