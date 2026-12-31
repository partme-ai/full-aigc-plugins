import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';

export const SANDBOX_VERSION = '1.0.0';
export const REMOTION_VERSION = '4.0.484';

export function getSandboxDir() {
  return process.env.SHOTCRAFT_RUNTIME_DIR || join(homedir(), '.partme', 'shotcraft-runtime');
}

const BROWSER_CANDIDATES = process.platform === 'darwin'
  ? [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
  ]
  : process.platform === 'win32'
    ? [
      'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
      'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
      'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
    ]
    : [
      '/usr/bin/google-chrome',
      '/usr/bin/chromium',
      '/usr/bin/chromium-browser',
      '/usr/bin/microsoft-edge',
    ];

export function findLocalBrowser() {
  if (process.env.REMOTION_BROWSER_EXECUTABLE && existsSync(process.env.REMOTION_BROWSER_EXECUTABLE)) {
    return process.env.REMOTION_BROWSER_EXECUTABLE;
  }
  return BROWSER_CANDIDATES.find((candidate) => existsSync(candidate)) ?? null;
}

export function sandboxStatus(sandboxDir = getSandboxDir()) {
  const pkgPath = join(sandboxDir, 'package.json');
  const remotionBin = join(sandboxDir, 'node_modules', '.bin', process.platform === 'win32' ? 'remotion.cmd' : 'remotion');
  const ready = existsSync(pkgPath) && existsSync(remotionBin);
  const browserExecutable = findLocalBrowser();
  return {
    sandboxDir,
    ready,
    remotionVersion: REMOTION_VERSION,
    browserExecutable,
  };
}

export function ensureSandbox({ autoInstall = false, sandboxDir = getSandboxDir(), runner = spawnSync } = {}) {
  const status = sandboxStatus(sandboxDir);
  if (status.ready) return status;
  if (!autoInstall) {
    throw new Error(`Remotion runtime sandbox not initialized at ${sandboxDir}; run "video-shotcraft bootstrap" first`);
  }
  mkdirSync(sandboxDir, { recursive: true });
  const pkgPath = join(sandboxDir, 'package.json');
  if (!existsSync(pkgPath)) {
    writeFileSync(pkgPath, `${JSON.stringify({
      name: 'shotcraft-runtime-sandbox',
      private: true,
      version: SANDBOX_VERSION,
      dependencies: {
        '@remotion/cli': REMOTION_VERSION,
        '@remotion/motion-blur': REMOTION_VERSION,
        '@remotion/three': REMOTION_VERSION,
        '@react-three/fiber': '9.6.1',
        react: '19.2.7',
        'react-dom': '19.2.7',
        remotion: REMOTION_VERSION,
        three: '0.185.1',
        typescript: '~5.8.3',
      },
    }, null, 2)}\n`);
  }
  const npmCmd = process.platform === 'win32' ? 'npm.cmd' : 'npm';
  const res = runner(npmCmd, ['install', '--no-audit', '--no-fund'], {
    cwd: sandboxDir,
    encoding: 'utf8',
    timeout: 300000,
  });
  if (res.status !== 0) {
    throw new Error(`Remotion sandbox bootstrap failed: ${res.stderr || res.stdout || 'unknown error'}`);
  }
  return sandboxStatus(sandboxDir);
}
