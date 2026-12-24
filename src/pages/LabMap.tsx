import { Link, useSearchParams } from 'react-router-dom'
import { Loading, Page, useSubject } from '../components/ui'
import { Md } from '../components/Md'
import { loadExercises, loadMap, refText, useLoad } from '../lib/content'

export default function LabMap() {
  const s = useSubject(), [q, setQ] = useSearchParams(), byLab = q.get('dupa') === 'lab'
  const { data, error } = useLoad(() => Promise.all([loadMap(s.id), loadExercises(s.id)]), [s.id])
  if (!data) return <Loading error={error} />
  const [map, ex] = data, title = (id: string) => ex.find(e => e.id === id)?.title ?? id
  const groups = byLab
    ? [...Map.groupBy(map, m => m.lab.source)].sort((a, b) => +a[0].slice(1) - +b[0].slice(1)).map(([k, xs]) => ({ k, name: `${s.sources[k].label}: ${s.sources[k].title}`, xs }))
    : s.chapters.map(c => ({ k: c.id, name: `${+c.id}. ${c.title}`, xs: map.filter(m => m.chapter === c.id) }))
  return <Page title="Curs ↔ laborator">
    <p className="muted">Unde apare fiecare noțiune din curs în laborator și invers.</p>
    <div className="chips"><button className="btn" aria-pressed={!byLab} onClick={() => setQ({})}>După capitol</button><button className="btn" aria-pressed={byLab} onClick={() => setQ({ dupa: 'lab' })}>După laborator</button></div>
    {groups.map(g => <section key={g.k}><h2>{g.name}</h2>
      {!g.xs.length && <p className="muted">Niciun laborator din materiale nu exersează direct acest capitol.</p>}
      {g.xs.length > 0 && <ul className="list">{g.xs.map(m => <li key={m.concept}><div className="grow">
        <Link className="title" to={`/${s.id}/ghid/${m.chapter}`}><Md inline>{m.concept}</Md></Link> {m.labOnly && <span className="tag">doar în laborator</span>}
        <div><Md inline>{m.task}</Md></div>
        <div className="small"><span className="ref">{m.course && refText(s, m.course) + ' → '}{refText(s, m.lab)}</span> {m.exercises.map((x, i) => <span key={x}>{i > 0 && ', '}<Link to={`/${s.id}/exercitii/${x}`}>{title(x)}</Link></span>)}</div>
      </div></li>)}</ul>}</section>)}
  </Page>
}
