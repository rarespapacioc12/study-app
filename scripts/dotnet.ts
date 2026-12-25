// Verificările C#, Razor și EF Core și programele DAW, rulate cu .NET 10 (implicit D:\Unelte\dotnet10; altfel, variabila DOTNET10).
import { spawn, spawnSync } from 'node:child_process'
import { cpSync, existsSync, mkdirSync, openSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import type { C } from './ghc'

const unelte = 'D:\\Unelte', home = process.env.DOTNET10 ?? `${unelte}\\dotnet10`
const cale = Object.keys(process.env).find(k => k.toUpperCase() === 'PATH') ?? 'PATH'
export const env: NodeJS.ProcessEnv = { ...process.env, [cale]: `${home};${process.env[cale]}`, DOTNET_ROOT: home, DOTNET_CLI_HOME: `${unelte}\\dotnet-home`, NUGET_PACKAGES: `${unelte}\\nuget`, DOTNET_CLI_TELEMETRY_OPTOUT: '1', DOTNET_NOLOGO: '1', DOTNET_CLI_UI_LANGUAGE: 'en', MSBUILDDISABLENODEREUSE: '1' }
export const dotnet = (args: string[], cwd: string, timeout = 300_000) => spawnSync(path.join(home, 'dotnet.exe'), args, { cwd, env, encoding: 'utf8', maxBuffer: 1 << 27, timeout })
const src = path.resolve('scripts', 'run', 'daw'), cache = path.resolve('node_modules', '.cache', 'daw')

function host() {
  const dir = path.join(cache, 'verifica'), dll = path.join(dir, 'gata', 'Verifica.dll'), files = readdirSync(src)
  if (!existsSync(dll) || files.some(f => statSync(path.join(src, f)).mtimeMs > statSync(dll).mtimeMs)) {
    mkdirSync(dir, { recursive: true }); files.forEach(f => cpSync(path.join(src, f), path.join(dir, f)))
    const r = dotnet(['build', '-c', 'Release', '-o', 'gata', '-v', 'q'], dir)
    if (r.status) throw new Error(r.stdout + r.stderr)
  }
  return dll
}

const norm = (s: string) => s.replace(/\s+/g, ' ').trim()
export function runChecks(checks: Record<string, C[]>) {
  const flat = Object.entries(checks).flatMap(([id, cs]) => cs.map((c, i) => ({ id: `${id}#${i + 1}`, ...c }))), problems: string[] = []
  if (!flat.length) return { count: 0, problems }
  const dll = host(), dir = path.join(cache, 'lucru'), file = path.join(dir, `${process.pid}`); mkdirSync(dir, { recursive: true })
  writeFileSync(`${file}.in`, JSON.stringify(flat.map(c => ({ decl: c.decl, expr: c.expr }))))
  const r = dotnet([dll, `${file}.in`, `${file}.out`], dir, 560_000)
  if (!existsSync(`${file}.out`)) return { count: flat.length, problems: [`.NET: ${r.stdout}${r.stderr}${r.error ?? ''}`] }
  const got: string[] = JSON.parse(readFileSync(`${file}.out`, 'utf8'))
  flat.forEach((c, i) => {
    const o = norm(got[i])
    if (c.expect !== undefined && o !== norm(c.expect)) problems.push(`${c.id}: așteptat «${norm(c.expect)}», obținut «${o.slice(0, 700)}»`)
    if (c.error !== undefined && !o.includes(norm(c.error))) problems.push(`${c.id}: trebuia să conțină «${c.error}», obținut «${o.slice(0, 700)}»`)
  })
  return { count: flat.length, problems }
}

const code = path.resolve('content', 'daw', 'code'), tests = path.join(code, 'tests')
type App = { sablon: 'Mvc' | 'MvcAuth'; nume: string; peste?: string; sterge?: string[]; pachete?: string[]; context?: string; conexiune?: string }
const appOf = (n: string): App => JSON.parse(readFileSync(path.join(code, n, 'app.json'), 'utf8'))
const sleep = (ms: number) => Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, ms)

/** Copiază șablonul „dotnet new”, apoi fișierele aplicației de bază și pe ale celei cerute. */
function pregateste(n: string, dir: string) {
  const a = appOf(n), model = path.join(cache, 'sabloane', `${a.sablon}-${a.nume}`, a.nume)
  if (!existsSync(model)) {
    mkdirSync(path.dirname(model), { recursive: true })
    const r = dotnet(['new', 'mvc', ...(a.sablon === 'MvcAuth' ? ['--auth', 'Individual', '--use-local-db'] : []), '-o', a.nume], path.dirname(model))
    if (r.status) throw new Error(r.stdout + r.stderr)
  }
  const strat = (m: string): string[] => { const b = appOf(m); return b.peste ? [...strat(b.peste), m] : [m] }
  for (const f of existsSync(dir) ? readdirSync(dir) : []) if (!['obj', 'bin'].includes(f)) rmSync(path.join(dir, f), { recursive: true, force: true })
  cpSync(model, dir, { recursive: true, filter: s => !/[\\/](obj|bin)$/.test(s) })
  const pachete = new Set<string>()
  for (const m of strat(n)) {
    cpSync(path.join(code, m), dir, { recursive: true, filter: s => !s.endsWith('app.json') })
    appOf(m).sterge?.forEach(f => rmSync(path.join(dir, f), { recursive: true, force: true })); appOf(m).pachete?.forEach(p => pachete.add(p))
  }
  const proj = path.join(dir, `${a.nume}.csproj`), ver = '10.0.16'
  if (pachete.size) writeFileSync(proj, readFileSync(proj, 'utf8').replace('</Project>', `  <ItemGroup>\n${[...pachete].map(p => { const [id, v] = p.split('@'); return `    <PackageReference Include="${id}" Version="${v ?? ver}" />` }).join('\n')}\n  </ItemGroup>\n</Project>`))
  return a
}

function sqlServer() {
  const d = (args: string[]) => spawnSync('docker', args, { encoding: 'utf8', env: { ...process.env, MSYS_NO_PATHCONV: '1' } }), N = 'study-mssql'
  const state = d(['inspect', '-f', '{{.State.Status}}', N]).stdout.trim()
  if (!state) { const r = d(['run', '-d', '--name', N, '--memory', '2500m', '-p', '127.0.0.1:14333:1433', '-e', 'ACCEPT_EULA=Y', '-e', 'MSSQL_PID=Developer', '-e', 'MSSQL_SA_PASSWORD=Studiu_local1', '-e', 'MSSQL_MEMORY_LIMIT_MB=1500', 'mcr.microsoft.com/mssql/server:2022-latest']); if (r.status) throw new Error(r.stderr) }
  else if (state !== 'running') d(['start', N])
  for (let i = 0; i < 60; i++) { if (!d(['exec', N, '/opt/mssql-tools18/bin/sqlcmd', '-S', 'localhost', '-U', 'sa', '-P', 'Studiu_local1', '-C', '-Q', 'SELECT 1']).status) return; sleep(2000) }
  throw new Error('SQL Server nu a pornit')
}

/** Programe de consolă (code/x.cs, cu tests/x.txt: „<<< intrare / >>> ieșire”) și aplicații (code/x/app.json, cu tests/x.mjs). */
export function runPrograms(_subject: string, only: string[] = []) {
  const all = readdirSync(code).filter(f => f !== 'tests'), files = all.filter(f => f.endsWith('.cs')).map(f => f.slice(0, -3)), apps = all.filter(f => existsSync(path.join(code, f, 'app.json')))
  const unknown = only.filter(n => !files.includes(n) && !apps.includes(n))
  if (unknown.length) return `programe inexistente: ${unknown.join(', ')}`
  const want = (n: string) => !only.length || only.includes(n), out: string[] = []
  const checks: Record<string, C[]> = {}
  for (const n of files.filter(want)) {
    const t = path.join(tests, `${n}.txt`)
    if (!existsSync(t)) { out.push(`== ${n} exit=1\nFAIL lipsește tests/${n}.txt`); continue }
    checks[n] = readFileSync(t, 'utf8').replace(/\r/g, '').split(/^<<<[^\n]*\n/m).slice(1).map(b => { const [i, o] = b.split(/^>>>[^\n]*\n/m); return { decl: '//@simplu\n' + readFileSync(path.join(code, `${n}.cs`), 'utf8'), expr: i, expect: o } })
  }
  const r = runChecks(checks)
  for (const n of Object.keys(checks)) { const bad = r.problems.filter(p => p.startsWith(`${n}#`) || p.startsWith('.NET')); out.push(`== ${n} exit=${bad.length ? 1 : 0}\n${bad.length ? bad.map(p => 'FAIL ' + p).join('\n') : checks[n].map((_, i) => `ok testul ${i + 1}`).join('\n')}`) }
  for (const n of apps.filter(want)) out.push(runApp(n))
  return out.join('\n')
}

function runApp(n: string) {
  const fail = (m: string) => `== ${n} exit=1\nFAIL ${m.slice(-3000)}`, dir = path.join(cache, 'aplicatii', n), lock = path.join(cache, 'aplicatii', `${n}.lucru`)
  mkdirSync(dir, { recursive: true })
  for (let i = 0; existsSync(lock) && Date.now() - statSync(lock).mtimeMs < 240_000 && i < 240; i++) sleep(1000)
  writeFileSync(lock, String(process.pid))
  try {
    const a = pregateste(n, dir), dll = path.join('bin', 'Debug', 'net10.0', `${a.nume}.dll`), db = `studiu_${n}`
    const vars: NodeJS.ProcessEnv = { ...env, ASPNETCORE_ENVIRONMENT: 'Development', DOTNET_ENVIRONMENT: 'Development' }
    if (a.context) vars[`ConnectionStrings__${a.conexiune ?? 'DefaultConnection'}`] = `Server=127.0.0.1,14333;Database=${db};User Id=sa;Password=Studiu_local1;TrustServerCertificate=True;MultipleActiveResultSets=true`
    const b = dotnet(['build', '-v', 'q', '-clp:NoSummary'], dir)
    if (b.status) return fail(b.stdout + b.stderr)
    const warnings = [...new Set((b.stdout.match(/warning (?!NU)[^\[\n]*/g) ?? []))]
    if (a.context) {
      sqlServer()
      const ef = (args: string[]) => { const r = spawnSync(`${unelte}\\dotnet-ef\\dotnet-ef.exe`, [...args, '--context', a.context!], { cwd: dir, env: vars, encoding: 'utf8', timeout: 200_000 }); if (r.status) throw new Error(`dotnet ef ${args.join(' ')}: ${r.stdout}${r.stderr}`) }
      ef(['migrations', 'add', 'Verificare']); ef(['database', 'drop', '-f']); ef(['database', 'update'])
    }
    const port = 20000 + Math.floor(Math.random() * 20000), base = `http://127.0.0.1:${port}`, log = path.join(dir, 'server.log')
    const fd = openSync(log, 'w'), server = spawn(path.join(home, 'dotnet.exe'), [dll, '--urls', base], { cwd: dir, env: vars, stdio: ['ignore', fd, fd] })
    try {
      let up = false
      for (let i = 0; i < 80 && !up; i++) { sleep(500); up = spawnSync('curl', ['-s', '-o', process.platform === 'win32' ? 'NUL' : '/dev/null', base]).status === 0 }
      if (!up) return fail('aplicația nu a pornit: ' + readFileSync(log, 'utf8'))
      const t = spawnSync(process.execPath, [path.join(src, 'scenariu.mjs'), path.join(tests, `${n}.mjs`), base, db], { encoding: 'utf8', timeout: 200_000 })
      return `== ${n} exit=${t.status === 0 ? 0 : 1}\n${warnings.map(w => 'avertisment ' + w).join('\n')}\n${t.stdout}${t.stderr}${t.status ? '\njurnal: ' + readFileSync(log, 'utf8').split('\n').filter(l => /exception|error|fail/i.test(l)).slice(-12).join('\n') : ''}`
    } finally { server.kill() }
  } catch (e) { return fail(String((e as Error).message)) } finally { rmSync(lock, { force: true }) }
}
