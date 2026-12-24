import { useEffect, useMemo } from 'react'
import { Link, useParams, useSearchParams } from 'react-router-dom'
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
  const target = q.get('s')
  useEffect(() => { if (c) document.title = `${c.title} · ${s.short}` }, [c, s])
  useEffect(() => { if (data && target) go(target) }, [data, target])
  if (!c) return <Loading error="Capitolul nu există." />
  if (!data) return <Loading error={error} />
  const key = `${s.id}/${ch}`, learned = !!p.marks?.has(`learned:${key}`), saved = !!p.marks?.has(`bookmark:${key}`)
  const prev = s.chapters[i - 1], next = s.chapters[i + 1]
  const contents = toc.map(t => <button className="link" key={t} onClick={() => go(slug(t))}>{t}</button>)
  return <div className="guide">
    <article>
      <p className="muted small">Capitolul {+ch} · <span>{[...c.courses, ...c.labs].map(x => s.sources[x].label).join(', ')}</span></p>
      <h1>{c.title}</h1>
      {c.prereq.length > 0 && <p className="muted">Ai nevoie de: {c.prereq.map((x, k) => <span key={x}>{k > 0 && ', '}<Link to={`/${s.id}/ghid/${x}`}>{s.chapters.find(y => y.id === x)?.title}</Link></span>)}</p>}
      <div className="row">
        <button className="btn" aria-pressed={saved} onClick={() => p.mark(`bookmark:${key}`, !saved)}>{saved ? 'Semn de carte pus' : 'Pune semn de carte'}</button>
        <Link className="btn" to={`/${s.id}/test?cap=${ch}&start=1`}>Test din capitol</Link>
        <Link className="btn" to={`/${s.id}/exercitii?cap=${ch}`}>Exerciții</Link>
      </div>
      <details className="toc-small"><summary>Cuprins</summary><div className="toc">{contents}</div></details>
      <Md subject={s.id}>{data}</Md>
      <p><button className={'btn' + (learned ? '' : ' main')} aria-pressed={learned} onClick={() => p.mark(`learned:${key}`, !learned)}>{learned ? '✓ Capitol învățat' : 'Marchează capitolul ca învățat'}</button></p>
      <nav className="row between" aria-label="Capitole vecine">
        {prev ? <Link to={`/${s.id}/ghid/${prev.id}`}>← {prev.title}</Link> : <span />}
        {next && <Link to={`/${s.id}/ghid/${next.id}`}>{next.title} →</Link>}
      </nav>
    </article>
    <nav className="toc wide" aria-label="Cuprins"><b>Cuprins</b>{contents}</nav>
  </div>
}
