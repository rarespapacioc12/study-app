import { Link, useSearchParams } from 'react-router-dom'
import { Loading, Page } from '../components/ui'
import { useLoad } from '../lib/content'
import { searchIndex } from '../lib/searchIndex'
import { plural, search } from '../lib/text'

export default function Search() {
  const [p, set] = useSearchParams(), q = p.get('q') ?? ''
  const { data, error } = useLoad(searchIndex, [])
  const found = data ? search(data, q) : []
  return <Page title="Caută">
    <input type="search" autoFocus value={q} onChange={e => set(e.target.value ? { q: e.target.value } : {}, { replace: true })} placeholder="De exemplu: foldr, monoid, permutări" aria-label="Caută în ghid, exerciții și glosar" />
    {!data ? <Loading error={error} /> : q && <p className="muted" role="status">{found.length ? plural(found.length, 'rezultat', 'rezultate') : 'Niciun rezultat. Încearcă un cuvânt mai scurt.'}</p>}
    <ul className="list">{found.slice(0, 50).map((d, i) => <li key={i}><div className="grow"><Link className="title" to={d.to}>{d.title}</Link> <span className="muted small">{d.where}</span><div className="muted small">{d.snippet}</div></div></li>)}</ul>
  </Page>
}
