// node scenariu.mjs <tests/app.mjs> <adresa>: export default async ({ w, ok, egal, sql }) => …
import { spawnSync } from 'node:child_process'
import { pathToFileURL } from 'node:url'
import { Client } from './web.mjs'
const [file, base, db] = process.argv.slice(2)
let bad = 0
const ok = (nume, cond, detaliu = '') => { if (cond) console.log('ok ' + nume); else { bad++; console.log(`FAIL ${nume} ${typeof detaliu === 'string' ? detaliu.slice(0, 500) : JSON.stringify(detaliu).slice(0, 500)}`) } }
const egal = (nume, are, vrea) => ok(nume, JSON.stringify(are) === JSON.stringify(vrea), `așteptat ${JSON.stringify(vrea)}, obținut ${JSON.stringify(are)}`)
/** Rulează SQL direct în baza aplicației; întoarce rândurile, cu coloanele separate prin „|”. */
const sql = q => {
  const r = spawnSync('docker', ['exec', '-i', 'study-mssql', '/opt/mssql-tools18/bin/sqlcmd', '-S', 'localhost', '-U', 'sa', '-P', 'Studiu_local1', '-C', '-d', db, '-h', '-1', '-W', '-s', '|', '-b', '-f', '65001', '-I'], { input: `SET NOCOUNT ON;\n${q}\nGO\n`, encoding: 'utf8', env: { ...process.env, MSYS_NO_PATHCONV: '1' } })
  if (r.status) throw new Error('sqlcmd: ' + r.stdout + r.stderr)
  return r.stdout.replace(/\r/g, '').split('\n').filter(l => l.trim())
}
try { await (await import(pathToFileURL(file).href)).default({ w: new Client(base), ok, egal, sql }) } catch (e) { ok('scenariul a rulat până la capăt', false, String(e.stack ?? e)) }
// pe Windows, ieșirea imediat după fetch poate opri Node cu „UV_HANDLE_CLOSING”
await new Promise(r => setTimeout(r, 500))
process.exit(bad ? 1 : 0)
