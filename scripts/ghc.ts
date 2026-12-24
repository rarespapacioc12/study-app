// Rularea verificărilor Haskell într-un container GHC fără rețea.
import { spawnSync } from 'node:child_process'
import { mkdirSync, rmSync, writeFileSync } from 'node:fs'
import path from 'node:path'

const IMAGE = 'haskell:9.6.7-slim'
export type C = { lang?: string; decl?: string; expr: string; expect?: string; error?: string }
export const docker = (cwd: string, script: string) =>
  spawnSync('docker', ['run', '--rm', '-i', '--network', 'none', '-v', `${cwd}:/w:ro`, '-w', '/w', IMAGE, 'sh', '-c', script],
    { encoding: 'utf8', maxBuffer: 1 << 27, timeout: 400_000, env: { ...process.env, MSYS_NO_PATHCONV: '1' } })

/** Rulează fiecare verificare în GHCi; `procs` procese în paralel. */
export function runChecks(checks: Record<string, C[]>, procs = 4) {
  const flat = Object.entries(checks).flatMap(([id, cs]) => cs.map((c, i) => ({ id: `${id}#${i + 1}`, ...c }))), problems: string[] = []
  if (!flat.length) return { count: 0, problems }
  const tmp = path.resolve('node_modules', '.cache', `checks-${process.pid}`); mkdirSync(tmp, { recursive: true })
  const groups = [...Array(procs).keys()]
  // :l resetează declarațiile între verificări
  for (const g of groups) writeFileSync(path.join(tmp, `g${g}.ghci`), flat.filter((_, i) => i % procs === g).map(c =>
    [':l', ':m Prelude', `putStrLn "\\n@@${c.id}"`, ...(c.decl ? [':{', c.decl, ':}'] : []), c.expr, 'putStrLn "\\n@@end"'].join('\n')).join('\n') + '\n')
  const r = docker(tmp, `for g in ${groups.join(' ')}; do (LANG=C.UTF-8 timeout 300 ghci -v0 -w -ignore-dot-ghci +RTS -M1g -RTS < g$g.ghci > /tmp/o$g 2>&1) & done; wait; cat ${groups.map(g => `/tmp/o${g}`).join(' ')}`)
  rmSync(tmp, { recursive: true, force: true })
  const got = new Map([...(r.stdout ?? '').matchAll(/@@(\S+#\d+)\n([\s\S]*?)\n@@end/g)].map(m => [m[1], m[2].trim()]))
  const norm = (s: string) => s.replace(/\s+/g, ' ').trim()
  for (const c of flat) {
    const o = got.get(c.id)
    if (o === undefined) { problems.push(`${c.id}: fără rezultat (buclă infinită sau verificare precedentă blocată?)`); continue }
    if (c.expect !== undefined && norm(o) !== norm(c.expect)) problems.push(`${c.id}: așteptat «${norm(c.expect)}», obținut «${norm(o).slice(0, 400)}»`)
    if (c.error !== undefined && !(/error|Exception/.test(o) && norm(o).includes(c.error))) problems.push(`${c.id}: trebuia eroare cu «${c.error}», obținut «${norm(o).slice(0, 400)}»`)
  }
  if (!got.size) problems.push(`Docker: ${r.stderr ?? ''} ${r.error ?? ''}`)
  return { count: flat.length, problems }
}
