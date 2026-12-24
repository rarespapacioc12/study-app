import { Link } from 'react-router-dom'
import { Loading, Page, Status, useProgress, useSubject } from '../components/ui'
import { chapterScore, nextChapter } from '../lib/score'

export const REASON = { slab: 'Este capitolul cu cel mai slab scor.', neparcurs: 'Este primul capitol pe care nu l-ai marcat ca învățat.', netestat: 'L-ai parcurs, dar nu are destule răspunsuri pentru un scor.', mediu: 'Este capitolul cu cel mai mare loc de îmbunătățire.' }
export function Next({ s, p }: { s: ReturnType<typeof useSubject>; p: ReturnType<typeof useProgress> }) {
  if (!p.answers) return null
  const learned = new Set(s.chapters.filter(c => p.marks!.has(`learned:${s.id}/${c.id}`)).map(c => c.id))
  const n = nextChapter(s.chapters, p.answers, learned)
  return <section className="panel"><h2>Ce urmează</h2>{n
    ? <><p><b>{n.chapter.title}.</b> {REASON[n.reason]}</p><div className="row">
      <Link className={'btn' + (n.reason === 'netestat' ? '' : ' main')} to={`/${s.id}/ghid/${n.chapter.id}`}>Deschide ghidul</Link>
      <Link className={'btn' + (n.reason === 'netestat' ? ' main' : '')} to={`/${s.id}/test?cap=${n.chapter.id}&start=1`}>Test din capitol</Link></div></>
    : <p>Toate capitolele au scor bun. Continuă cu <Link to={`/${s.id}/test?mod=recapitulare&start=1`}>recapitularea</Link>.</p>}</section>
}
export default function SubjectPage() {
  const s = useSubject(), p = useProgress(s.id)
  if (!p.answers) return <Loading error={p.error} />
  const saved = s.chapters.filter(c => p.marks!.has(`bookmark:${s.id}/${c.id}`))
  return <Page title={s.title}>
    <Next s={s} p={p} />
    {saved.length > 0 && <p>Semne de carte: {saved.map((c, i) => <span key={c.id}>{i > 0 && ', '}<Link to={`/${s.id}/ghid/${c.id}`}>{c.title}</Link></span>)}</p>}
    <h2>Capitole</h2>
    <ul className="list">{s.chapters.map(c => <li key={c.id}>
      <span className="num">{+c.id}</span>
      <div className="grow"><Link className="title" to={`/${s.id}/ghid/${c.id}`}>{c.title}</Link>
        <div className="muted small">{[...c.courses, ...c.labs].map(x => s.sources[x].label).join(', ')}{p.marks!.has(`learned:${s.id}/${c.id}`) && ' · ✓ învățat'}</div></div>
      <Status score={chapterScore(p.answers!.filter(a => a.chapter === c.id))} />
    </li>)}</ul>
    <p className="row"><Link to={`/${s.id}/harta`}>Harta curs ↔ laborator</Link><Link to={`/${s.id}/glosar`}>Glosar</Link><Link to={`/${s.id}/probleme`}>Greșeli în materiale</Link><Link to="/setari">Backup</Link></p>
  </Page>
}
