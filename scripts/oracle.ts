// Rularea programelor și verificărilor SQL și PL/SQL în Oracle Database Free, într-un container local fără porturi publicate.
import { spawnSync } from 'node:child_process'
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import type { C } from './ghc'

const IMAGE = 'container-registry.oracle.com/database/free:latest-lite', NAME = 'study-oracle'
const jobs = path.resolve('node_modules', '.cache', 'oracle')
const docker = (args: string[], timeout = 600_000) => spawnSync('docker', args, { encoding: 'utf8', maxBuffer: 1 << 27, timeout, env: { ...process.env, MSYS_NO_PATHCONV: '1' } })

function ready() {
  mkdirSync(jobs, { recursive: true })
  const state = docker(['inspect', '-f', '{{.State.Status}}', NAME]).stdout.trim()
  if (!state) {
    const r = docker(['run', '-d', '--name', NAME, '--memory', '3g', '-e', 'ORACLE_PWD=Studiu_local1', '-v', `${path.resolve('content', 'sabd')}:/w:ro`, '-v', `${path.resolve('scripts', 'run')}:/run1:ro`, '-v', `${jobs}:/in:ro`, IMAGE])
    if (r.status) throw new Error(r.stderr)
  } else if (state !== 'running') docker(['start', NAME])
  for (let i = 0; i < 100; i++) {
    const r = docker(['exec', NAME, 'bash', '-c', `echo "select open_mode from v\\$pdbs where name='FREEPDB1';" | sqlplus -s "/ as sysdba"`])
    if (r.stdout.includes('READ WRITE')) {
      // Imaginea „lite” nu are spațiul de tabele USERS.
      const s = `ALTER SESSION SET CONTAINER = FREEPDB1;\nBEGIN FOR x IN (SELECT 1 FROM dual WHERE NOT EXISTS (SELECT 1 FROM dba_tablespaces WHERE tablespace_name = 'USERS')) LOOP EXECUTE IMMEDIATE 'CREATE TABLESPACE users DATAFILE ''/opt/oracle/oradata/FREE/users_studiu.dbf'' SIZE 100M AUTOEXTEND ON NEXT 50M MAXSIZE 1G'; END LOOP; END;\n/\n`
      const c = spawnSync('docker', ['exec', '-i', NAME, 'sqlplus', '-s', '/', 'as', 'sysdba'], { input: s, encoding: 'utf8' })
      if (/ORA-/.test(c.stdout)) throw new Error(c.stdout)
      // Jurnalele arhivate cresc cu gigaocteți și nu folosesc la nimic într-o bază de test.
      docker(['exec', NAME, 'bash', '-c', "find /opt/oracle/oradata/dbconfig/FREE/dbs -name 'arch1_*.dbf' -mmin +2 -delete"])
      return
    }
    spawnSync(process.execPath, ['-e', 'setTimeout(()=>{},3000)'])
  }
  throw new Error('baza de date nu a pornit')
}

/** Comenzile care lasă urme după ROLLBACK cer o schemă curată pentru lucrarea următoare. */
const dirty = /\b(create|alter|drop|truncate|commit|grant|nextval|immediate|purge|autonomous_transaction|rename|dbms_errlog|(add|scrie|log)_\w+)\b/i
function batch(files: Record<string, string>, forced = false) {
  ready()
  const name = `l${process.pid}`, dir = path.join(jobs, name)
  rmSync(dir, { recursive: true, force: true }); mkdirSync(dir, { recursive: true })
  for (const [n, text] of Object.entries(files)) {
    writeFileSync(path.join(dir, `${n}.sql`), text.endsWith('\n') ? text : text + '\n')
    if (forced || dirty.test(text)) writeFileSync(path.join(dir, `${n}.dirty`), '')
  }
  const n = Object.keys(files).length
  const r = docker(['exec', NAME, 'bash', '/run1/oracle.sh', `/in/${name}`, String(Math.min(4, Math.ceil(n / 3)))])
  const all = docker(['exec', NAME, 'bash', '-c', `cd /tmp/iesiri/${name} && for f in *.out; do echo "@@@ $f"; cat "$f"; echo; done; cat reset_*.log | grep -hE "ORA-|SP2-" ; rm -rf /tmp/iesiri/${name}`]).stdout
  rmSync(dir, { recursive: true, force: true })
  const out: Record<string, string> = {}
  for (const p of all.split(/^@@@ /m).slice(1)) { const i = p.indexOf('\n'); out[p.slice(0, i).replace(/\.out$/, '')] = p.slice(i + 1).replace(/[ \t]+$/gm, '').trim() }
  return { out, log: r.stdout + r.stderr }
}

const norm = (s: string) => s.replace(/\s+/g, ' ').trim()
export function runChecks(checks: Record<string, C[]>) {
  const flat = Object.entries(checks).flatMap(([id, cs]) => cs.map((c, i) => ({ id: `${id}#${i + 1}`, ...c }))), problems: string[] = []
  if (!flat.length) return { count: 0, problems }
  const { out, log } = batch(Object.fromEntries(flat.map((c, i) => [`v${String(i).padStart(4, '0')}`, `SET HEADING OFF PAGESIZE 0\n${c.decl ?? ''}\n${c.expr}`])))
  flat.forEach((c, i) => {
    const o = out[`v${String(i).padStart(4, '0')}`]
    if (o === undefined) return problems.push(`${c.id}: nu a rulat ${i ? '' : log.slice(-600)}`)
    const t = norm(o)
    if (c.expect !== undefined && t !== norm(c.expect)) problems.push(`${c.id}: așteptat «${norm(c.expect)}», obținut «${t.slice(0, 400)}»`)
    if (c.error !== undefined && !t.includes(c.error)) problems.push(`${c.id}: trebuia eroare cu «${c.error}», obținut «${t.slice(0, 400)}»`)
  })
  return { count: flat.length, problems }
}

/** Rulează code/<nume>.sql prin tests/<nume>.sql și compară ieșirea cu tests/<nume>.out (scrisă cu write după ce a fost citită de autor). */
export function runPrograms(subject: string, only: string[] = [], write = false) {
  const code = path.resolve('content', subject, 'code'), tests = path.join(code, 'tests')
  const names = readdirSync(code).filter(f => f.endsWith('.sql')).map(f => f.slice(0, -4)).filter(n => !only.length || only.includes(n))
  if (!names.length) return 'niciun program'
  const unknown = only.filter(n => !names.includes(n))
  if (unknown.length) return `programe inexistente: ${unknown.join(', ')}`
  const { out, log } = batch(Object.fromEntries(names.map(n => {
    const t = path.join(tests, `${n}.sql`)
    return [n, existsSync(t) ? readFileSync(t, 'utf8') : `@/w/code/${n}.sql`]
  })), true)
  return names.map(n => {
    const f = path.join(tests, `${n}.out`), got = out[n], fail = (m: string) => `== ${n} exit=1\nFAIL ${m}`
    if (got === undefined) return fail(`nu a rulat ${log.slice(-600)}`)
    if (/^error cod|^SP2-/m.test(got)) return fail(got)
    if (write) { mkdirSync(tests, { recursive: true }); writeFileSync(f, got + '\n'); return `== ${n} exit=0\nok scris\n${got}` }
    if (!existsSync(f)) return fail('lipsește ieșirea așteptată din tests/')
    const want = readFileSync(f, 'utf8').replace(/\r/g, '').trim()
    if (want === got) return `== ${n} exit=0\nok ieșirea este cea așteptată`
    const a = want.split('\n'), b = got.split('\n'), i = a.findIndex((l, k) => l !== b[k]), k = i < 0 ? a.length : i
    return fail(`linia ${k + 1}: așteptat «${a[k] ?? ''}», obținut «${b.slice(k, k + 3).join(' | ')}»`)
  }).join('\n')
}
