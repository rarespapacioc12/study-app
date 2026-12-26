// Programele și verificările Python (NumPy, SciPy, SymPy), într-un mediu separat de Python-ul din sistem.
import { spawnSync } from 'node:child_process'
import path from 'node:path'
import type { C } from './ghc'

const EXE = process.env.PS_PYTHON ?? 'D:/Unelte/python-ps/Scripts/python.exe'
const run = (script: string, args: string[], input = '') =>
  spawnSync(EXE, ['-X', 'utf8', '-B', path.resolve('scripts/run', script), ...args], { input, encoding: 'utf8', maxBuffer: 1 << 27, timeout: 400_000, env: { ...process.env, MPLBACKEND: 'Agg', OPENBLAS_NUM_THREADS: '1' } })

export function runChecks(checks: Record<string, C[]>, subject: string) {
  const flat = Object.entries(checks).flatMap(([id, cs]) => cs.map((c, i) => ({ id: `${id}#${i + 1}`, ...c }))), problems: string[] = []
  if (!flat.length) return { count: 0, problems }
  const r = run('verifica_ps.py', [path.resolve('content', subject, 'checks')], JSON.stringify(flat))
  let got: string[]
  try { got = JSON.parse(r.stdout) } catch { return { count: flat.length, problems: [`Python: ${r.stderr ?? ''} ${r.error ?? ''}`] } }
  const norm = (s: string) => s.replace(/\s+/g, ' ').trim()
  flat.forEach((c, i) => {
    const o = norm(got[i])
    if (c.expect !== undefined && o !== norm(c.expect)) problems.push(`${c.id}: așteptat «${norm(c.expect)}», obținut «${o.slice(0, 400)}»`)
    if (c.error !== undefined && !(/error/i.test(o) && o.includes(c.error))) problems.push(`${c.id}: trebuia eroare cu «${c.error}», obținut «${o.slice(0, 400)}»`)
  })
  return { count: flat.length, problems }
}

export function runPrograms(subject: string, only: string[] = []) {
  const r = run('programe_ps.py', [path.resolve('content', subject), ...only])
  return (r.stdout ?? '').replace(/\r/g, '') + (r.status ? r.stderr : '')
}
