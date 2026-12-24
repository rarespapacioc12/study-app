// Rulează codul exercițiilor și verificările întrebărilor cu GHC, în Docker.
import { spawnSync } from 'node:child_process'
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs'
import path from 'node:path'

const IMAGE = 'haskell:9.6.7-slim'
const subject = process.argv[2] ?? 'pf'
const root = path.resolve('content', subject)
const only = process.argv[3]
const docker = (cwd: string, script: string) =>
  spawnSync('docker', ['run', '--rm', '-i', '--network', 'none', '-v', `${cwd}:/w:ro`, '-w', '/w', IMAGE, 'sh', '-c', script],
    { encoding: 'utf8', maxBuffer: 1 << 26, timeout: 300_000, env: { ...process.env, MSYS_NO_PATHCONV: '1' } })
let failed = 0
const fail = (m: string) => { failed++; console.log('FAIL ' + m) }

if (only !== 'intrebari') {
  const files = readdirSync(path.join(root, 'code')).filter(f => f.endsWith('.hs'))
  const r = docker(path.join(root, 'code'),
    `printf '%s\\n' ${files.join(' ')} | xargs -P 4 -I{} sh -c 'o=$(LANG=C.UTF-8 timeout 100 runghc {} 2>&1); c=$?; printf "== %s exit=%s\\n%s\\n" {} $c "$o"'`)
  const out = r.stdout ?? ''
  const okFiles = [...out.matchAll(/^== (\S+) exit=0$/gm)].map(m => m[1])
  for (const f of files) if (!okFiles.includes(f)) fail(`${f} nu a rulat până la capăt`)
  for (const l of out.split('\n')) if (l.startsWith('FAIL ')) fail(l.slice(5))
  if (failed) console.log(out + r.stderr)
  console.log(`cod: ${okFiles.length}/${files.length} fișiere, ${(out.match(/^ok /gm) ?? []).length} teste trecute`)
}

const checksDir = path.join(root, 'checks')
if (only !== 'cod' && existsSync(checksDir)) {
  type C = { decl?: string; expr: string; expect?: string; error?: string }
  const checks: Record<string, C[]> = Object.assign({}, ...readdirSync(checksDir).map(f => JSON.parse(readFileSync(path.join(checksDir, f), 'utf8'))))
  const flat = Object.entries(checks).flatMap(([id, cs]) => cs.map((c, i) => ({ id: `${id}#${i + 1}`, ...c })))
  const tmp = path.resolve('node_modules', '.cache', 'checks'); mkdirSync(tmp, { recursive: true })
  // câte un proces GHCi pe grup; :l resetează declarațiile între verificări
  const N = 4
  for (let g = 0; g < N; g++) writeFileSync(path.join(tmp, `g${g}.ghci`), flat.filter((_, i) => i % N === g).map(c =>
    [':l', ':m Prelude', `putStrLn "\\n@@${c.id}"`, ...(c.decl ? [':{', c.decl, ':}'] : []), c.expr, 'putStrLn "\\n@@end"'].join('\n')).join('\n') + '\n')
  const r = docker(tmp, `for g in 0 1 2 3; do (LANG=C.UTF-8 timeout 100 ghci -v0 -w -ignore-dot-ghci < g$g.ghci > /tmp/o$g 2>&1) & done; wait; cat /tmp/o0 /tmp/o1 /tmp/o2 /tmp/o3`)
  const got = new Map([...(r.stdout ?? '').matchAll(/@@(\S+#\d+)\n([\s\S]*?)\n@@end/g)].map(m => [m[1], m[2].trim()]))
  const norm = (s: string) => s.replace(/\s+/g, ' ').trim()
  for (const c of flat) {
    const o = got.get(c.id)
    if (o === undefined) { fail(`${c.id}: fără rezultat`); continue }
    if (c.expect !== undefined && norm(o) !== norm(c.expect)) fail(`${c.id}: așteptat «${norm(c.expect)}», obținut «${norm(o).slice(0, 400)}»`)
    if (c.error !== undefined && !(/error|Exception/.test(o) && norm(o).includes(c.error))) fail(`${c.id}: trebuia eroare cu «${c.error}», obținut «${norm(o).slice(0, 400)}»`)
  }
  console.log(`întrebări și ghid: ${flat.length} verificări rulate, din ${Object.keys(checks).length} întrebări sau capitole`)
  if (!got.size) console.log(r.stderr, r.error)
}
console.log(failed ? `${failed} probleme` : 'totul e în regulă')
process.exit(failed ? 1 : 0)
