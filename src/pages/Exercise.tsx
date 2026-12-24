import { useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { Check, Lightbulb } from 'lucide-react'
import { Loading, Page, useProgress, useSubject } from '../components/ui'
import { Md } from '../components/Md'
import { loadCode, loadExercises, refText, useLoad } from '../lib/content'

export default function ExercisePage() {
  const s = useSubject(), { id } = useParams(), p = useProgress(s.id)
  const [hints, setHints] = useState(0), [open, setOpen] = useState(false)
  const { data, error } = useLoad(async () => {
    const all = await loadExercises(s.id), i = all.findIndex(e => e.id === id), e = all[i]
    if (!e) throw new Error('Exercițiul nu există.')
    return { e, next: all[i + 1], code: e.code ? await loadCode(s.id, e.code.file, e.code.region) : undefined }
  }, [s.id, id])
  if (!data) return <Loading error={error} />
  const { e, code, next } = data, key = `done:${e.id}`, done = !!p.marks?.has(key), md = (x: string) => <Md subject={s.id}>{x}</Md>
  return <Page title={e.title}>
    <p className="muted small">{refText(s, e.source)}{e.extra && ' · suplimentar'}</p>
    {md(e.statement)}
    <p className="muted">Noțiuni: {e.concepts.map((c, i) => <span key={c}>{i > 0 && ', '}<Link to={`/${s.id}/ghid/${c}`}>{s.chapters.find(x => x.id === c)?.title}</Link></span>)}</p>
    {hints > 0 && <div className="panel"><h3>Indicii</h3><ol>{e.hints.slice(0, hints).map(h => <li key={h}><Md inline subject={s.id}>{h}</Md></li>)}</ol></div>}
    <div className="row">
      {hints < e.hints.length && <button className="btn" onClick={() => setHints(hints + 1)}><Lightbulb size={17} aria-hidden />Indiciul {hints + 1} din {e.hints.length}</button>}
      <button className="btn" aria-expanded={open} onClick={() => setOpen(!open)}>{open ? 'Ascunde rezolvarea' : 'Arată rezolvarea'}</button>
      <button className={'btn' + (done ? '' : ' main')} aria-pressed={done} onClick={() => p.mark(key, !done)}><Check size={17} aria-hidden />{done ? 'Rezolvat' : 'Marchează ca rezolvat'}</button>
    </div>
    {open && <section>
      <h2>Abordare</h2>{md(e.approach)}
      <h2>Pași</h2><ol className="steps">{e.steps.map(x => <li key={x.text} className="step">{md(x.text)}<div className="muted">{md(x.why)}</div></li>)}</ol>
      {code && <><h2>Cod</h2>{md('```' + s.language + '\n' + code + '\n```')}</>}
      <h2>Rezultat și verificare</h2>{md(e.result)}{md(e.check)}
      <p className="status bine">{e.status === 'verificat' ? <><i aria-hidden>✓</i>Codul a fost rulat cu {s.runner}.</> : <>Neverificat prin rulare. {e.reason}</>}</p>
    </section>}
    <nav className="around"><Link to={`/${s.id}/exercitii`}>← Toate exercițiile</Link>{next && <Link to={`/${s.id}/exercitii/${next.id}`}>{next.title} →</Link>}</nav>
  </Page>
}
