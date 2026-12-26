// Rulează verificările unui capitol în lucru: npx tsx scripts/parti.ts <fișier.json> [materie]
import { readFileSync } from 'node:fs'
import { runChecks as gcc } from './gcc'
import { runChecks as python } from './python'
import { runChecks as oracle } from './oracle'
import { runChecks as net } from './dotnet'
const [file, subject = 'af'] = process.argv.slice(2)
const checks = { [file.replace(/^.*[\\/]/, '')]: JSON.parse(readFileSync(file, 'utf8')).checks }
const r = subject === 'daw' ? net(checks) : subject === 'ps' ? python(checks, subject) : subject === 'sabd' ? oracle(checks) : gcc(checks, subject)
r.problems.forEach(p => console.log('PROBLEMĂ ' + p))
console.log(r.problems.length ? `${r.problems.length} probleme` : `${r.count} verificări, totul e în regulă`)
process.exit(r.problems.length ? 1 : 0)
