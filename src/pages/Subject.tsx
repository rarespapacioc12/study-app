import { Link } from 'react-router-dom'
import { ArrowRight, Bookmark, Check } from 'lucide-react'
import { Bar, Loading, Page, Ring, Status, useProgress, useSubject } from '../components/ui'
import { chapterScore, nextChapter } from '../lib/score'

export const REASON = { slab: 'Este capitolul cu cel mai slab scor.', neparcurs: 'Este primul capitol pe care nu l-ai marcat ca învățat.', netestat: 'L-ai parcurs, dar nu are destule răspunsuri pentru un scor.', mediu: 'Este capitolul cu cel mai mare loc de îmbunătățire.' }
export function Next({ s, p }: { s: ReturnType<typeof useSubject>; p: ReturnType<typeof useProgress> }) {
  if (!p.answers) return null
  const learned = new Set(s.chapters.filter(c => p.marks!.has(`learned:${s.id}/${c.id}`)).map(c => c.id))
  const n = nextChapter(s.chapters, p.answers, learned), test = n?.reason === 'netestat'
  return <section className="next"><h2>Ce urmează</h2>{n
    ? <><p className="big">{n.chapter.title}</p><p>{REASON[n.reason]}</p><div className="row">
      <Link className={'btn' + (test ? '' : ' main')} to={`/${s.id}/ghid/${n.chapter.id}`}>Deschide ghidul{!test && <ArrowRight size={18} aria-hidden />}</Link>
      <Link className={'btn' + (test ? ' main' : '')} to={`/${s.id}/test?cap=${n.chapter.id}&start=1`}>Test din capitol</Link></div></>
    : <><p className="big">Toate capitolele au scor bun</p><p>Continuă cu <Link to={`/${s.id}/test?mod=recapitulare&start=1`}>recapitularea</Link>.</p></>}</section>
}
export default function SubjectPage() {
  const s = useSubject(), p = useProgress(s.id)
  if (!p.answers) return <Loading error={p.error} />
  const has = (k: string, id: string) => p.marks!.has(`${k}:${s.id}/${id}`)
  const learned = s.chapters.filter(c => has('learned', c.id)).length, due = p.cards!.filter(c => c.due <= Date.now()).length
  return <Page title={s.title} wide>
    <div className="hero">
      <Next s={s} p={p} />
      <section className="summary" aria-label="Pe scurt">
        <Ring value={learned / s.chapters.length} label={`${learned} din ${s.chapters.length} capitole învățate`}><b>{learned}</b><span>din {s.chapters.length}</span></Ring>
        <div><b>Capitole învățate</b><p className="muted">{p.answers.length ? p.answers.length === 1 ? '1 răspuns dat' : `${p.answers.length} răspunsuri date` : 'Niciun răspuns dat încă'}</p>
          {due > 0 && <Link to={`/${s.id}/test?mod=recapitulare&start=1`}>{due} de repetat azi</Link>}</div>
      </section>
    </div>
    <h2>Capitole</h2>
    <ul className="cards">{s.chapters.map(c => { const score = chapterScore(p.answers!.filter(a => a.chapter === c.id))
      return <li key={c.id}><Link to={`/${s.id}/ghid/${c.id}`}>
        <span className="top"><span className="no">{+c.id}</span>
          {has('bookmark', c.id) && <Bookmark size={17} role="img" aria-label="Semn de carte" />}
          {has('learned', c.id) && <span className="learned"><Check size={14} aria-hidden />învățat</span>}</span>
        <span className="name">{c.title}</span>
        <span className="muted small">{[...c.courses, ...c.labs].map(x => s.sources[x].label).join(', ')}</span>
        <span className="foot"><Bar value={score.value ?? 0} /><Status score={score} /></span>
      </Link></li> })}</ul>
    <p className="row phone"><Link to={`/${s.id}/harta`}>Curs ↔ laborator</Link><Link to={`/${s.id}/glosar`}>Glosar</Link><Link to={`/${s.id}/probleme`}>Greșeli în materiale</Link><Link to="/setari">Backup</Link></p>
  </Page>
}
