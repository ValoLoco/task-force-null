#!/usr/bin/env node
/** Post-install setup for TFN Squad Pi package. */
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const PKG_ROOT = path.resolve(__dirname, '..');
const EXTENSIONS_DIR = path.join(PKG_ROOT, 'extensions');
const SKILLS_DIR = path.join(PKG_ROOT, 'skills');
const PROMPTS_DIR = path.join(PKG_ROOT, 'prompts');

console.log('🎯 Task Force Null Squad - Pi Package Setup');
console.log('============================================');

try {
  // 1. Check if we're in a Pi project
  const cwd = process.cwd();
  const piConfig = path.join(cwd, '.pi', 'agent', 'settings.json');
  
  if (!fs.existsSync(piConfig)) {
    console.log('ℹ️  Not in a Pi project root. Run `pi init` first, then reinstall this package.');
    console.log('   Or run this package from your project root: pi install npm:@buenatura/tfn-squad');
    process.exit(0);
  }

  // 2. Install skills
  const skills = fs.readdirSync(SKILLS_DIR).filter(f => f.endsWith('.md'));
  console.log(`📚 Installing ${skills.length} skills...`);
  
  for (const skill of skills) {
    const skillPath = path.join(SKILLS_DIR, skill);
    const targetDir = path.join(cwd, '.pi', 'agent', 'skills', 'tfn');
    fs.mkdirSync(targetDir, { recursive: true });
    fs.copyFileSync(skillPath, path.join(targetDir, skill));
    console.log(`   ✓ ${skill}`);
  }

  // 3. Install prompts
  const prompts = fs.readdirSync(PROMPTS_DIR).filter(f => f.endsWith('.md'));
  console.log(`📝 Installing ${prompts.length} prompts...`);
  
  for (const prompt of prompts) {
    const promptPath = path.join(PROMPTS_DIR, prompt);
    const targetDir = path.join(cwd, '.pi', 'agent', 'prompts', 'tfn');
    fs.mkdirSync(targetDir, { recursive: true });
    fs.copyFileSync(promptPath, path.join(targetDir, prompt));
    console.log(`   ✓ ${prompt}`);
  }

  // 4. Install extensions
  const extensions = fs.readdirSync(EXTENSIONS_DIR).filter(f => f.endsWith('.ts') || f.endsWith('.js'));
  console.log(`🔧 Installing ${extensions.length} extensions...`);
  
  for (const ext of extensions) {
    const extPath = path.join(EXTENSIONS_DIR, ext);
    const targetDir = path.join(cwd, '.pi', 'agent', 'extensions', 'tfn');
    fs.mkdirSync(targetDir, { recursive: true });
    fs.copyFileSync(extPath, path.join(targetDir, ext));
    console.log(`   ✓ ${ext}`);
  }

  // 5. Update Pi settings to include TFN skills
  const settings = JSON.parse(fs.readFileSync(piConfig, 'utf-8'));
  if (!settings.packages) settings.packages = [];
  
  const tfnPackage = settings.packages.find(p => p.source && p.source.includes('tfn-squad'));
  if (!tfnPackage) {
    settings.packages.push({
      source: 'npm:@buenatura/tfn-squad',
      skills: ['tfn/*'],
      prompts: ['tfn/*'],
      extensions: ['tfn/*']
    });
    fs.writeFileSync(piConfig, JSON.stringify(settings, null, 2));
    console.log('⚙️  Updated Pi settings with TFN squad package');
  }

  console.log('\n✅ TFN Squad installed successfully!');
  console.log('\nNext steps:');
  console.log('  1. Run `pi reload` to load new skills/prompts');
  console.log('  2. Start a mission: `/tfn deploy "ship the dashboard"`');
  console.log('  3. View TOC: `/tfn toc`');

} catch (err) {
  console.error('❌ Setup failed:', err.message);
  process.exit(1);
}