#!/usr/bin/env node

const fs = require('fs');
const path = require('path');
const os = require('os');
const { execSync } = require('child_process');

function detectPython() {
  for (const cmd of ['python3', 'python']) {
    try {
      const version = execSync(`${cmd} --version 2>&1`, { encoding: 'utf8' }).trim();
      if (/Python 3\.\d+/.test(version)) {
        return { cmd, version };
      }
    } catch {}
  }
  return null;
}

function detectPip(pythonCmd) {
  for (const cmd of [`${pythonCmd} -m pip`, 'pip3', 'pip']) {
    try {
      execSync(`${cmd} --version`, { stdio: 'ignore' });
      return cmd;
    } catch {}
  }
  return null;
}

console.log('Installing paper-note skill for Claude Code...\n');

// 1. Copy skill files
const destDir = path.join(os.homedir(), '.claude', 'commands');
const srcDir = path.join(__dirname, '..', 'commands');
fs.mkdirSync(destDir, { recursive: true });

for (const file of ['paper_note.md', 'paper_note_step0.py']) {
  fs.copyFileSync(path.join(srcDir, file), path.join(destDir, file));
  console.log(`  copied: ${path.join(destDir, file)}`);
}
console.log();

// 2. Check Python
const python = detectPython();
if (!python) {
  console.log('Skill files installed, but Python 3 was not found.\n');
  console.log('Please install Python 3 first:');
  console.log('  https://www.python.org/downloads/\n');
  console.log('Then run:');
  console.log('  pip install pymupdf pymupdf4llm');
  console.log('\nOnce done, open any folder in Claude Code and run:');
  console.log('  /paper_note <path-to-pdf>');
  process.exit(0);
}

console.log(`Found ${python.version}`);

// 3. Check pip
const pip = detectPip(python.cmd);
if (!pip) {
  console.log('pip not found. Please install pip and then run:');
  console.log('  pip install pymupdf pymupdf4llm');
  process.exit(0);
}

// 4. Install Python dependencies
console.log('Installing Python dependencies...\n');
try {
  execSync(`${pip} install pymupdf pymupdf4llm`, { stdio: 'inherit' });
  console.log('\nDone! Open any folder in Claude Code and run:');
  console.log('  /paper_note <path-to-pdf>');
} catch {
  console.log('\npip install failed. Please run manually:');
  console.log('  pip install pymupdf pymupdf4llm');
}
