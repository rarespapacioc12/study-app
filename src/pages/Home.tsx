import { Link } from 'react-router-dom'
import { Page, useProgress } from '../components/ui'
import { subjects } from '../lib/content'
import { plural } from '../lib/text'

function Card({ s }: { s: (typeof subjects)[number] }) {
  const { marks, answers } = useProgress(s.id)
  const learned = s.chapters.filter(c => marks?.has(`learned:${s.id}/${c.id}`)).length
  return <li>
    <div className="grow"><Link className="title" to={`/${s.id}`}>{s.title}</Link>
      <div className="muted small">{learned} din {plural(s.chapters.length, 'capitol învățat', 'capitole învățate')}, {plural(answers?.length ?? 0, 'răspuns dat', 'răspunsuri date')}</div></div>
    <Link className="btn main" to={`/${s.id}`}>Deschide</Link>
  </li>
}
export default function Home() {
  return <Page title="Materii">
    <p className="muted">Anul 2, semestrul 1. Conținutul vine din cursurile și laboratoarele tale; tot ce este adăugat este marcat.</p>
    <ul className="list">{subjects.map(s => <Card key={s.id} s={s} />)}</ul>
    <p><Link to="/setari">Backup și resetare</Link></p>
  </Page>
}
