// Rularea verificărilor Python, C și C++ și a programelor, într-un container fără rețea.
import { spawnSync } from 'node:child_process'
import { mkdirSync, rmSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import type { C } from './ghc'

const IMAGE = 'gcc:14'
const docker = (mounts: string[], args: string[]) =>
  spawnSync('docker', ['run', '--rm', '--init', '--network', 'none', '--memory', '3g', '-e', 'PYTHONHASHSEED=0', '-e', 'PYTHONIOENCODING=utf-8', '-e', 'PYTHONUTF8=1', '-e', 'PYTHONDONTWRITEBYTECODE=1', ...mounts.flatMap(m => ['-v', `${m}:ro`]), IMAGE, 'python3', ...args],
    { encoding: 'utf8', maxBuffer: 1 << 27, timeout: 400_000, env: { ...process.env, MSYS_NO_PATHCONV: '1' } })
const run = path.resolve('scripts/run')

export function runChecks(checks: Record<string, C[]>, subject: string) {
  const flat = Object.entries(checks).flatMap(([id, cs]) => cs.map((c, i) => ({ id: `${id}#${i + 1}`, ...c }))), problems: string[] = []
  if (!flat.length) return { count: 0, problems }
  const tmp = path.resolve('node_modules', '.cache', `checks-${process.pid}`); mkdirSync(tmp, { recursive: true })
  writeFileSync(path.join(tmp, 'checks.json'), JSON.stringify(flat))
  const r = docker([`${run}:/run1`, `${tmp}:/in`, `${path.resolve('content', subject, 'checks')}:/w`], ['/run1/verifica.py'])
  rmSync(tmp, { recursive: true, force: true })
  let got: string[]
  try { got = JSON.parse(r.stdout) } catch { return { count: flat.length, problems: [`Docker: ${r.stderr ?? ''} ${r.error ?? ''}`] } }
  const norm = (s: string) => s.replace(/\s+/g, ' ').trim()
  flat.forEach((c, i) => {
    const o = norm(got[i])
    if (c.expect !== undefined && o !== norm(c.expect)) problems.push(`${c.id}: așteptat «${norm(c.expect)}», obținut «${o.slice(0, 400)}»`)
    if (c.error !== undefined && !(/error/i.test(o) && o.includes(c.error))) problems.push(`${c.id}: trebuia eroare cu «${c.error}», obținut «${o.slice(0, 400)}»`)
  })
  return { count: flat.length, problems }
}

export function runPrograms(subject: string, only: string[] = []) {
  const r = docker([`${run}:/run1`, `${path.resolve('content', subject, 'code')}:/w`, `${path.resolve('content', subject, 'checks')}:/checks`], ['/run1/programe.py', ...only])
  return (r.stdout ?? '') + (r.status ? r.stderr : '')
}
