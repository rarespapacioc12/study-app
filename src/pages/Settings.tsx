import { useRef, useState } from 'react'
import { Page } from '../components/ui'
import { exportAll, importAll, parseBackup, resetAll, type Backup } from '../lib/db'
import { plural } from '../lib/text'

export default function Settings() {
  const [msg, setMsg] = useState(''), [pending, setPending] = useState<Backup>(), [reset, setReset] = useState(false)
  const file = useRef<HTMLInputElement>(null)
  const run = (f: () => Promise<string>) => f().then(setMsg, e => setMsg(`Nu a reușit: ${e.message}`))
  const save = () => run(async () => {
    const b = await exportAll(), a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([JSON.stringify(b, null, 1)], { type: 'application/json' }))
    a.download = `progres-${new Date().toLocaleDateString('sv')}.json`
    a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000)
    return `Backup creat: ${plural(b.answers.length, 'răspuns', 'răspunsuri')}, ${plural(b.marks.length, 'marcaj', 'marcaje')}.`
  })
  return <Page title="Backup și resetare">
    <p>Progresul este păstrat doar în acest browser, pe acest dispozitiv. Fă un backup înainte să ștergi datele browserului sau ca să îl muți pe alt dispozitiv.</p>
    <p role="status"><b>{msg}</b></p>
    <h2>Exportă progresul</h2><button className="btn main" onClick={save}>Descarcă backup</button>
    <h2>Importă progresul</h2><p className="muted">Fișierul înlocuiește tot progresul existent.</p>
    <input ref={file} type="file" accept=".json,application/json" aria-label="Fișier de backup" onChange={e => { const f = e.target.files?.[0]; setPending(undefined); if (f) void run(async () => { setPending(parseBackup(await f.text())); return '' }) }} />
    {pending && <div className="panel"><p>Backup din {new Date(pending.exported).toLocaleString('ro')}: {plural(pending.answers.length, 'răspuns', 'răspunsuri')}, {plural(pending.marks.length, 'marcaj', 'marcaje')}. Progresul actual va fi înlocuit.</p>
      <div className="row"><button className="btn danger" onClick={() => run(async () => { await importAll(pending); setPending(undefined); file.current!.value = ''; return 'Progresul a fost importat.' })}>Înlocuiește progresul</button><button className="btn" onClick={() => { setPending(undefined); file.current!.value = '' }}>Renunță</button></div></div>}
    <h2>Resetează</h2>
    {!reset ? <button className="btn danger" onClick={() => setReset(true)}>Șterge tot progresul…</button>
      : <div className="panel"><p>Se șterg toate răspunsurile, repetițiile și marcajele, la toate materiile. Fără backup, nu pot fi recuperate.</p>
        <div className="row"><button className="btn danger" onClick={() => run(async () => { await resetAll(); setReset(false); return 'Progresul a fost șters.' })}>Da, șterge tot</button><button className="btn" onClick={() => setReset(false)}>Renunță</button></div></div>}
  </Page>
}
