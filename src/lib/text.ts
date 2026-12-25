/** Litere mici, fără diacritice, cu aceeași lungime ca originalul (pozițiile rămân valabile). */
export const fold = (s: string) => [...s].map(c => { const f = c.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase(); return f.length === c.length ? f : c }).join('')
export const slug = (s: string) => fold(s).replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '')
export const plural = (n: number, one: string, many: string) => n === 1 ? `1 ${one}` : `${n} ${n % 100 >= 20 || (n > 0 && n % 100 === 0) ? 'de ' : ''}${many}`

export interface Doc { title: string; where: string; to: string; text: string }
export function search(docs: Doc[], query: string) {
  const terms = fold(query).split(/\s+/).filter(Boolean)
  if (!terms.length) return []
  return docs.flatMap(d => {
    const t = fold(d.title), b = fold(d.text)
    if (!terms.every(x => t.includes(x) || b.includes(x))) return []
    const at = Math.max(0, b.indexOf(terms.find(x => b.includes(x)) ?? '') - 50)
    const snippet = d.text.slice(at, at + 160).trim()
    return [{ ...d, snippet: (at ? '…' : '') + snippet + (at + 160 < d.text.length ? '…' : ''), score: terms.filter(x => t.includes(x)).length }]
  }).sort((a, b) => b.score - a.score)
}

/** Desen de graf: `1(0,0) 2(1,0) 1-2:5 2>3* 3*`; `-` muchie, `>` arc, `:` etichetă, `*` evidențiat. Fără coordonate, nodurile stau pe cerc. */
export interface Graph { nodes: { id: string; x: number; y: number; hot: boolean }[]; edges: { a: string; b: string; arc: boolean; label: string; hot: boolean }[] }
export function parseGraph(src: string): Graph {
  const at = new Map<string, { x: number; y: number } | null>(), hot = new Set<string>(), edges: Graph['edges'] = [], N = "[\\p{L}\\p{N}_']+", D = '-?\\d+(?:\\.\\d+)?'
  const node = new RegExp(`^(${N})(?:\\((${D}),(${D})\\))?(\\*)?$`, 'u'), edge = new RegExp(`^(${N})([->])(${N})(?::([^\\s*]+))?(\\*)?$`, 'u')
  for (const t of src.split(/\s+/).filter(Boolean)) {
    const e = edge.exec(t), n = node.exec(t)
    if (e) { for (const v of [e[1], e[3]]) if (!at.has(v)) at.set(v, null); edges.push({ a: e[1], b: e[3], arc: e[2] === '>', label: e[4] ?? '', hot: !!e[5] }) }
    else if (n) { at.set(n[1], n[2] ? { x: +n[2], y: +n[3] } : at.get(n[1]) ?? null); if (n[4]) hot.add(n[1]) }
    else throw new Error(`graf: nu înțeleg „${t}”`)
  }
  const ids = [...at.keys()], free = ids.filter(v => !at.get(v)).length
  if (!ids.length) throw new Error('graf: fără noduri')
  if (free && free < ids.length) throw new Error('graf: coordonate doar la unele noduri')
  const r = Math.max(0.8, ids.length / 5.5)
  return { edges, nodes: ids.map((id, i) => ({ id, hot: hot.has(id), ...(at.get(id) ?? { x: r * Math.sin(2 * Math.PI * i / ids.length), y: -r * Math.cos(2 * Math.PI * i / ids.length) }) })) }
}

/** Diagramă Gantt: `P1:0-24 P2:24-27`; `CPU0/P1:0-4` pune segmentul pe rândul CPU0; `-:3-5` este timp liber. */
export function parseGantt(src: string) {
  const rows: { name: string; bars: { id: string; from: number; to: number }[] }[] = []
  for (const t of src.split(/\s+/).filter(Boolean)) {
    const m = /^(?:([\p{L}\p{N}_]+)\/)?([\p{L}\p{N}_']+|-):(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)$/u.exec(t)
    if (!m || +m[4] <= +m[3]) throw new Error(`gantt: nu înțeleg „${t}”`)
    let r = rows.find(x => x.name === (m[1] ?? ''))
    if (!r) rows.push(r = { name: m[1] ?? '', bars: [] })
    if (r.bars.length && r.bars[r.bars.length - 1].to > +m[3]) throw new Error(`gantt: „${t}” se suprapune cu segmentul dinainte`)
    r.bars.push({ id: m[2], from: +m[3], to: +m[4] })
  }
  if (!rows.length) throw new Error('gantt: fără segmente')
  return rows
}

/** Expresie de forma (op a b) → arbore. */
export interface Node { label: string; kids: Node[] }
export function parseTree(src: string): Node {
  const tokens = src.match(/[()]|[^\s()]+/g) ?? []
  let i = 0
  const read = (): Node => {
    if (tokens[i] !== '(') return { label: tokens[i++], kids: [] }
    i++
    const n: Node = { label: tokens[i++], kids: [] }
    while (i < tokens.length && tokens[i] !== ')') n.kids.push(read())
    i++
    return n
  }
  return read()
}

/** Un rând întreg `$$…$$` devine formulă pe rând propriu; altfel ar fi tratat ca text în rând și nu ar putea fi derulat pe telefon. */
export const displayMath = (s: string) => s.replace(/^([> \t]*)\$\$(.+?)\$\$[ \t]*$/gm, (_, p: string, f: string) => `${p}$$\n${p}${f}\n${p}$$`)

/** Începutul unei regiuni: „// #region x”, „-- #region x”, „@* #region x *@”, „/* #region x *\/”. */
export const regionName = (l: string) => /^(?:--|\/\/|#|@\*|\/\*) #region (\S+)(?: \*[@/])?$/.exec(l.trim())?.[1]
