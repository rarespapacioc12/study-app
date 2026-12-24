import { useEffect, useMemo, useState } from 'react'
import { Link, useParams, useSearchParams } from 'react-router-dom'
import { ArrowLeft, ArrowRight, Bookmark, Check, Dumbbell, ListChecks } from 'lucide-react'
import { Loading, useProgress, useSubject } from '../components/ui'
import { Md } from '../components/Md'
import { loadGuide, useLoad } from '../lib/content'
import { slug } from '../lib/text'

const go = (id: string) => document.getElementById(id)?.scrollIntoView()
export default function Guide() {
  const s = useSubject(), { ch = '' } = useParams(), [q] = useSearchParams(), p = useProgress(s.id)
  const { data, error } = useLoad(() => loadGuide(s.id, ch), [s.id, ch])
  const i = s.chapters.findIndex(c => c.id === ch), c = s.chapters[i]
  const toc = useMemo(() => [...(data ?? '').replace(/```[\s\S]*?```/g, '').matchAll(/^## (.+)$/gm)].map(m => m[1].replace(/`/g, '')), [data])
  const target = q.get('s'), [here, setHere] = useState(''), [read, setRead] = useState(0)
  useEffect(() => { if (!data) return
    const f = () => {
      const max = document.documentElement.scrollHeight - innerHeight
      setRead(max > 0 ? Math.min(1, scrollY / max) : 1)
      setHere([...document.querySelectorAll<HTMLElement>('.md h2')].filter(h => h.getBoundingClientRect().top < 140).pop()?.id ?? '')
    }
    f(); window.addEventListener('scroll', f, { passive: true }); return () => window.removeEventListener('scroll', f)
  }, [data])
  useEffect(() => { if (c) document.title = `${c.title} · ${s.short}` }, [c, s])
  useEffect(() => { if (data && target) go(target) }, [data, target])
  if (!c) return <Loading error="Capitolul nu există." />
  if (!data) return <Loading error={error} />
  const key = `${s.id}/${ch}`, learned = !!p.marks?.has(`learned:${key}`), saved = !!p.marks?.has(`bookmark:${key}`)
  const prev = s.chapters[i - 1], next = s.chapters[i + 1]
  const contents = toc.map(t => <button className="link" key={t} aria-current={here === slug(t) || undefined} onClick={() => go(slug(t))}>{t}</button>)
  return <div className="guide"><div className="read" aria-hidden style={{ transform: `scaleX(${read})` }} />
    <article>
      <p className="muted small">Capitolul {+ch} · <span>{[...c.courses, ...c.labs].map(x => s.sources[x].label).join(', ')}</span></p>
      <h1>{c.title}</h1>
      {c.prereq.length > 0 && <p className="muted">Ai nevoie de: {c.prereq.map((x, k) => <span key={x}>{k > 0 && ', '}<Link to={`/${s.id}/ghid/${x}`}>{s.chapters.find(y => y.id === x)?.title}</Link></span>)}</p>}
      <div className="row">
        <button className="btn" aria-pressed={saved} onClick={() => p.mark(`bookmark:${key}`, !saved)}><Bookmark size={17} fill={saved ? 'currentColor' : 'none'} aria-hidden />{saved ? 'Semn de carte pus' : 'Pune semn de carte'}</button>
        <Link className="btn" to={`/${s.id}/test?cap=${ch}&start=1`}><ListChecks size={17} aria-hidden />Test din capitol</Link>
        <Link className="btn" to={`/${s.id}/exercitii?cap=${ch}`}><Dumbbell size={17} aria-hidden />Exerciții</Link>
      </div>
      <details className="toc-small"><summary>Cuprins</summary><div className="toc">{contents}</div></details>
      <Md subject={s.id}>{data}</Md>
      <p><button className={'btn' + (learned ? '' : ' main')} aria-pressed={learned} onClick={() => p.mark(`learned:${key}`, !learned)}><Check size={18} aria-hidden />{learned ? 'Capitol învățat' : 'Marchează capitolul ca învățat'}</button></p>
      <nav className="around" aria-label="Capitole vecine">
        {prev ? <Link to={`/${s.id}/ghid/${prev.id}`}><ArrowLeft size={18} aria-hidden />{prev.title}</Link> : <span />}
        {next && <Link to={`/${s.id}/ghid/${next.id}`}>{next.title}<ArrowRight size={18} aria-hidden /></Link>}
      </nav>
    </article>
    <nav className="toc wide" aria-label="Cuprins"><b>Cuprins</b>{contents}</nav>
  </div>
}
