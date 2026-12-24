// Rulează verificările unui capitol în lucru: npx tsx scripts/parti.ts <fișier.json> [materie]
import { readFileSync } from 'node:fs'
import { runChecks } from './gcc'
const [file, subject = 'af'] = process.argv.slice(2)
const r = runChecks({ [file.replace(/^.*[\\/]/, '')]: JSON.parse(readFileSync(file, 'utf8')).checks }, subject)
r.problems.forEach(p => console.log('PROBLEMĂ ' + p))
console.log(r.problems.length ? `${r.problems.length} probleme` : `${r.count} verificări, totul e în regulă`)
process.exit(r.problems.length ? 1 : 0)
