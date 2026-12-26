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

/** Grafic, câte un element pe rând: `bare 1:1/6 2:1/6` (funcție de masă), `trepte 0:0.7 1:1` (salturile funcției de repartiție),
 *  `curba normal(0,1) -3 3`, `arie normal(0,1) 1 3` (zona de sub curbă), `linie 0,0 1,1` (puncte unite). Prefixul F dă funcția de repartiție: `Fexp(2)`. */
export type Plot = { bars: [number, number][]; steps: [number, number][]; curves: [number, number][][]; areas: [number, number][][] }
const erf = (x: number) => { const t = 1 / (1 + 0.3275911 * Math.abs(x)), y = 1 - ((((1.061405429 * t - 1.453152027) * t + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return x < 0 ? -y : y }
const densities: Record<string, (x: number, a: number, b: number) => number> = {
  normal: (x, m, v) => Math.exp(-((x - m) ** 2) / (2 * v)) / Math.sqrt(2 * Math.PI * v), Fnormal: (x, m, v) => (1 + erf((x - m) / Math.sqrt(2 * v))) / 2,
  exp: (x, l) => x < 0 ? 0 : l * Math.exp(-l * x), Fexp: (x, l) => x < 0 ? 0 : 1 - Math.exp(-l * x),
  unif: (x, a, b) => x < a || x > b ? 0 : 1 / (b - a), Funif: (x, a, b) => Math.min(1, Math.max(0, (x - a) / (b - a))),
  cauchy: (x, a, g) => g / Math.PI / (g * g + (x - a) ** 2), Fcauchy: (x, a, g) => Math.atan((x - a) / g) / Math.PI + 0.5,
}
export function parsePlot(src: string): Plot {
  const p: Plot = { bars: [], steps: [], curves: [], areas: [] }
  const num = (s: string, all: string) => { const m = /^(-?\d+(?:\.\d+)?)(?:\/(\d+))?$/.exec(s ?? ''); if (!m || +m[2] === 0) throw new Error(`grafic: nu înțeleg „${all}”`); return +m[1] / (m[2] ? +m[2] : 1) }
  for (const line of src.split('\n').map(l => l.trim()).filter(Boolean)) {
    const [kind, ...t] = line.split(/\s+/), pairs = (sep: string) => t.map(x => { const [a, b] = x.split(sep); return [num(a, x), num(b, x)] as [number, number] })
    if (!t.length) throw new Error(`grafic: rând gol „${line}”`)
    if (kind === 'bare') p.bars.push(...pairs(':'))
    else if (kind === 'trepte') p.steps.push(...pairs(':'))
    else if (kind === 'linie') p.curves.push(pairs(','))
    else if (kind === 'curba' || kind === 'arie') {
      const m = /^(\w+)\(([^)]*)\)$/.exec(t[0]), f = m && densities[m[1]]
      if (!f || t.length !== 3) throw new Error(`grafic: nu înțeleg „${line}”`)
      const [a, b] = m[2].split(',').map(x => num(x, line)), from = num(t[1], line), to = num(t[2], line), n = 160
      if (to <= from) throw new Error(`grafic: interval gol în „${line}”`)
      // capetele uniformei și originea exponențialei sunt salturi: le desenăm drepte
      const jumps = m[1] === 'unif' ? [a, b] : m[1] === 'exp' ? [0] : [], xs = [...Array(n + 1).keys()].map(i => from + (to - from) * i / n)
      const all = [...xs, ...jumps.filter(j => j > from && j < to).flatMap(j => [j - 1e-9, j + 1e-9])].sort((x, y) => x - y)
      p[kind === 'arie' ? 'areas' : 'curves'].push(all.map(x => [x, f(x, a, b)]))
    } else throw new Error(`grafic: nu înțeleg „${line}”`)
  }
  if (!p.bars.length && !p.steps.length && !p.curves.length && !p.areas.length) throw new Error('grafic: gol')
  return p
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
