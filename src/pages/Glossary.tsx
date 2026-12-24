import { useState } from 'react'
import { Link } from 'react-router-dom'
import { Loading, Page, useSubject } from '../components/ui'
import { Md } from '../components/Md'
import { loadGlossary, refText, useLoad } from '../lib/content'
import { fold } from '../lib/text'

export default function Glossary() {
  const s = useSubject(), [q, setQ] = useState('')
  const { data, error } = useLoad(() => loadGlossary(s.id), [s.id])
  if (!data) return <Loading error={error} />
  const name = (t: string) => fold(t).replace(/[^\p{L}\p{N}]/gu, '')
  const shown = data.filter(g => fold(g.term + g.def).includes(fold(q))).sort((a, b) => name(a.term).localeCompare(name(b.term), 'ro'))
  return <Page title="Glosar">
    <input type="search" value={q} onChange={e => setQ(e.target.value)} placeholder="Filtrează termenii" aria-label="Filtrează termenii" />
    <ul className="list">{shown.map(g => <li key={g.term}><div className="grow">
      <b><Md inline>{g.term}</Md></b>
      <div><Md inline>{g.def}</Md></div>
      {g.code && <Md>{'```' + s.language + '\n' + g.code + '\n```'}</Md>}
      <div className="small"><Link to={`/${s.id}/ghid/${g.chapter}`}>{s.chapters.find(c => c.id === g.chapter)?.title}</Link> {g.ref && <span className="ref">{refText(s, g.ref)}</span>}</div>
    </div></li>)}</ul>
    {!shown.length && <p>Niciun termen găsit.</p>}
  </Page>
}
