import { Link, useSearchParams } from 'react-router-dom'
import { Loading, Page } from '../components/ui'
import { loadExercises, loadGlossary, loadGuide, subjects, useLoad } from '../lib/content'
import { plural, search, slug, type Doc } from '../lib/text'

const plain = (s: string) => s.replace(/```\w*|[`*#>|]|\[[A-Z]+\d+:\d+\]|\]\(#[^)]*\)|^[QA]: /gm, '').replace(/\[/g, '').replace(/\s+/g, ' ')
async function index(): Promise<Doc[]> {
  const all = await Promise.all(subjects.map(async s => {
    const [ex, gl, guide] = await Promise.all([loadExercises(s.id), loadGlossary(s.id), Promise.all(s.chapters.map(c => loadGuide(s.id, c.id)))])
    return [
      ...guide.flatMap((g, i) => g.split(/^## /m).slice(1).map(sec => {
        const [t, ...rest] = sec.split('\n'), c = s.chapters[i], title = t.replace(/`/g, '')
        return { title: `${c.title}: ${title}`, where: `${s.short} · ghid`, to: `/${s.id}/ghid/${c.id}?s=${slug(title)}`, text: plain(rest.join('\n')) }
      })),
      ...ex.map(e => ({ title: e.title, where: `${s.short} · exercițiu, ${s.sources[e.source.source].label}`, to: `/${s.id}/exercitii/${e.id}`, text: plain(e.statement) })),
      ...gl.map(g => ({ title: plain(g.term), where: `${s.short} · glosar`, to: `/${s.id}/ghid/${g.chapter}`, text: plain(g.def + ' ' + (g.code ?? '')) })),
    ]
  }))
  return all.flat()
}
export default function Search() {
  const [p, set] = useSearchParams(), q = p.get('q') ?? ''
  const { data, error } = useLoad(index, [])
  const found = data ? search(data, q) : []
  return <Page title="Caută">
    <input type="search" autoFocus value={q} onChange={e => set(e.target.value ? { q: e.target.value } : {}, { replace: true })} placeholder="De exemplu: foldr, monoid, permutări" aria-label="Caută în ghid, exerciții și glosar" />
    {!data ? <Loading error={error} /> : q && <p className="muted" role="status">{found.length ? plural(found.length, 'rezultat', 'rezultate') : 'Niciun rezultat. Încearcă un cuvânt mai scurt.'}</p>}
    <ul className="list">{found.slice(0, 50).map((d, i) => <li key={i}><div className="grow"><Link className="title" to={d.to}>{d.title}</Link> <span className="muted small">{d.where}</span><div className="muted small">{d.snippet}</div></div></li>)}</ul>
  </Page>
}
