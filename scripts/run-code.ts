// Rulează codul exercițiilor și verificările întrebărilor cu GHC, în Docker.
import { existsSync, readFileSync, readdirSync } from 'node:fs'
import path from 'node:path'
import { docker, runChecks, type C } from './ghc'

const subject = process.argv[2] ?? 'pf'
const root = path.resolve('content', subject)
const only = process.argv[3]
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
  const checks: Record<string, C[]> = Object.assign({}, ...readdirSync(checksDir).map(f => JSON.parse(readFileSync(path.join(checksDir, f), 'utf8'))))
  const r = runChecks(checks)
  r.problems.forEach(fail)
  console.log(`întrebări și ghid: ${r.count} verificări rulate, din ${Object.keys(checks).length} întrebări sau capitole`)
}
console.log(failed ? `${failed} probleme` : 'totul e în regulă')
process.exit(failed ? 1 : 0)
