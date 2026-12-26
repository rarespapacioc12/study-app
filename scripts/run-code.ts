// Rulează codul exercițiilor și verificările întrebărilor, în Docker.
//   npx tsx scripts/run-code.ts <materie> [cod|intrebari] [nume programe…] [--scrie]   (--scrie: doar SQL, salvează ieșirea ca așteptată)
import { existsSync, readFileSync, readdirSync } from 'node:fs'
import path from 'node:path'
import { runChecks as gcc, runPrograms } from './gcc'
import { docker, runChecks as ghc, type C } from './ghc'
import { runChecks as net, runPrograms as netProg } from './dotnet'
import { runChecks as python, runPrograms as pythonProg } from './python'
import { runChecks as oracle, runPrograms as oracleProg } from './oracle'

const subject = process.argv[2] ?? 'pf'
const root = path.resolve('content', subject)
const only = process.argv[3], language = JSON.parse(readFileSync(path.join(root, 'subject.json'), 'utf8')).language, haskell = language === 'haskell'
const names = process.argv.slice(4).filter(x => x !== '--scrie'), write = process.argv.includes('--scrie')
let failed = 0
const fail = (m: string) => { failed++; console.log('FAIL ' + m) }

if (only !== 'intrebari' && !haskell) {
  const out = language === 'sql' ? oracleProg(subject, names, write) : language === 'csharp' ? netProg(subject, names) : language === 'python' ? pythonProg(subject, names) : runPrograms(subject, names), files = [...out.matchAll(/^== (\S+) exit=(\d)\n([\s\S]*?)(?=^== |$(?![\s\S]))/gm)]
  for (const [, f, code, text] of files) if (code !== '0') fail(`${f}: ${text}`)
  if (write) console.log(out)
  if (!files.length) fail(out || 'niciun program')
  console.log(`cod: ${files.filter(f => f[2] === '0').length}/${files.length} programe, ${(out.match(/^ok /gm) ?? []).length} teste trecute`)
}
if (only !== 'intrebari' && haskell) {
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
  const checks: Record<string, C[]> = Object.assign({}, ...readdirSync(checksDir).filter(f => f.endsWith('.json')).map(f => JSON.parse(readFileSync(path.join(checksDir, f), 'utf8'))))
  const r = haskell ? ghc(checks) : language === 'sql' ? oracle(checks) : language === 'csharp' ? net(checks) : language === 'python' ? python(checks, subject) : gcc(checks, subject)
  r.problems.forEach(fail)
  console.log(`întrebări și ghid: ${r.count} verificări rulate, din ${Object.keys(checks).length} întrebări sau capitole`)
}
console.log(failed ? `${failed} probleme` : 'totul e în regulă')
process.exit(failed ? 1 : 0)
