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
