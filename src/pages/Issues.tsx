import { Link } from 'react-router-dom'
import { Loading, Page, useSubject } from '../components/ui'
import { Md } from '../components/Md'
import { loadIssues, refText, useLoad } from '../lib/content'

export default function Issues() {
  const s = useSubject(), { data, error } = useLoad(() => loadIssues(s.id), [s.id])
  if (!data) return <Loading error={error} />
  return <Page title="Greșeli în materiale">
    <p className="muted">Locuri unde slide-ul sau fișa de laborator conține o greșeală. Aplicația folosește varianta corectă.</p>
    <ul className="list">{data.map(i => <li key={i.ref.source + i.ref.page}><div className="grow">
      <b>{refText(s, i.ref)}</b> <Link className="small" to={`/${s.id}/ghid/${i.chapter}`}>{s.chapters.find(c => c.id === i.chapter)?.title}</Link>
      <div><Md inline>{i.problem}</Md></div><div><Md inline>{i.fix}</Md></div>
      <div className="muted small">{i.confirmed === 'rulat' ? 'Confirmat prin rulare cu GHC.' : 'Confirmat prin raționament, nu prin rulare.'}</div>
    </div></li>)}</ul>
  </Page>
}
