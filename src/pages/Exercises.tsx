import { Link, useSearchParams } from 'react-router-dom'
import { Loading, Page, useProgress, useSubject } from '../components/ui'
import { loadExercises, useLoad } from '../lib/content'
import { plural } from '../lib/text'

export default function Exercises() {
  const s = useSubject(), p = useProgress(s.id), [q, setQ] = useSearchParams(), cap = q.get('cap') ?? ''
  const { data, error } = useLoad(() => loadExercises(s.id), [s.id])
  if (!data || !p.marks) return <Loading error={error ?? p.error} />
  const shown = data.filter(e => !cap || e.chapter === cap || e.concepts.includes(cap))
  const order = (g: string) => g === 'curs' ? 999 : Object.keys(s.sources).indexOf(g.toUpperCase())
  const groups = [...Map.groupBy(shown, e => e.group)].sort((a, b) => order(a[0]) - order(b[0]))
  return <Page title="Exerciții">
    <p className="muted">{plural(shown.filter(e => p.marks!.has(`done:${e.id}`)).length, 'exercițiu rezolvat', 'exerciții rezolvate')} din {shown.length}.</p>
    <label className="fields"><span>Capitol <select value={cap} onChange={e => setQ(e.target.value ? { cap: e.target.value } : {})}>
      <option value="">Toate capitolele</option>{s.chapters.map(c => <option key={c.id} value={c.id}>{+c.id}. {c.title}</option>)}</select></span></label>
    {!shown.length && <p>Niciun exercițiu din materiale nu folosește acest capitol.</p>}
    {groups.map(([g, xs]) => <section key={g}><h2>{g === 'curs' ? 'Probleme din cursuri' : `${s.sources[g.toUpperCase()].label}: ${s.sources[g.toUpperCase()].title}`}</h2>
      <ul className="list">{xs.map(e => <li key={e.id}>
        <span className="num" aria-hidden>{p.marks!.has(`done:${e.id}`) ? '✓' : ''}</span>
        <div className="grow"><Link className="title" to={`/${s.id}/exercitii/${e.id}`}>{e.title}</Link>
          <div className="muted small">{s.chapters.find(c => c.id === e.chapter)?.title}{p.marks!.has(`done:${e.id}`) && ' · rezolvat'}</div></div>
        {e.extra && <span className="tag">suplimentar</span>}{e.status === 'neverificat' && <span className="tag">neverificat</span>}
      </li>)}</ul></section>)}
  </Page>
}
