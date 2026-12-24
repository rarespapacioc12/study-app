import { useEffect, useMemo, useRef, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Search } from 'lucide-react'
import { useLoad } from '../lib/content'
import { searchIndex } from '../lib/searchIndex'
import { search } from '../lib/text'
import type { Subject } from '../schema'

/** Căutare rapidă, deschisă cu Ctrl+K sau „/”. */
export default function Palette({ s, onClose }: { s: Subject; onClose: () => void }) {
  const dialog = useRef<HTMLDialogElement>(null), go = useNavigate()
  const [q, setQ] = useState(''), [at, setAt] = useState(0)
  const { data, error } = useLoad(searchIndex, [])
  useEffect(() => { dialog.current?.showModal() }, [])
  const rows = useMemo(() => q.trim()
    ? search(data ?? [], q).slice(0, 8).map(d => ({ title: d.title, sub: d.where, to: d.to }))
    : [['Începe un test', 'test'], ['Progres', 'progres'], ['Exerciții', 'exercitii'], ['Curs ↔ laborator', 'harta'], ['Glosar', 'glosar']].map(([title, p]) => ({ title, sub: s.title, to: `/${s.id}/${p}` })), [q, data, s])
  const open = (i: number) => { if (rows[i]) { go(rows[i].to); onClose() } }
  useEffect(() => { document.getElementById(`pal-${at}`)?.scrollIntoView({ block: 'nearest' }) }, [at])
  return <dialog ref={dialog} className="palette" aria-label="Căutare rapidă" onClose={onClose} onClick={e => { if (e.target === dialog.current) onClose() }}>
    <div className="pal-in"><Search size={18} aria-hidden />
      <input autoFocus value={q} placeholder="Caută în ghid, exerciții și glosar" role="combobox" aria-expanded aria-controls="pal-list" aria-activedescendant={rows.length ? `pal-${at}` : undefined} aria-label="Caută"
        onChange={e => { setQ(e.target.value); setAt(0) }}
        onKeyDown={e => {
          if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); setAt(x => rows.length ? (x + (e.key === 'ArrowDown' ? 1 : -1) + rows.length) % rows.length : 0) }
          if (e.key === 'Enter') { e.preventDefault(); open(at) }
        }} /><kbd>Esc</kbd></div>
    <ul id="pal-list" role="listbox" aria-label="Rezultate">{rows.map((r, i) => <li key={r.to + i} id={`pal-${i}`} role="option" aria-selected={i === at} onPointerMove={() => setAt(i)} onClick={() => open(i)}><span>{r.title}</span><small>{r.sub}</small></li>)}</ul>
    {q.trim() && !rows.length && <p className="muted">{error ?? (data ? 'Niciun rezultat. Încearcă un cuvânt mai scurt.' : 'Se încarcă…')}</p>}
  </dialog>
}
