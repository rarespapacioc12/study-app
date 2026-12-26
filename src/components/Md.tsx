import { isValidElement, useId, useState, type ReactNode } from 'react'
import { Check, Copy, FlaskConical, Info, TriangleAlert } from 'lucide-react'
import Markdown, { defaultUrlTransform } from 'react-markdown'
import bash from 'highlight.js/lib/languages/bash'
import c from 'highlight.js/lib/languages/c'
import cpp from 'highlight.js/lib/languages/cpp'
import csharp from 'highlight.js/lib/languages/csharp'
import css from 'highlight.js/lib/languages/css'
import javascript from 'highlight.js/lib/languages/javascript'
import json from 'highlight.js/lib/languages/json'
import xml from 'highlight.js/lib/languages/xml'
import haskell from 'highlight.js/lib/languages/haskell'
import java from 'highlight.js/lib/languages/java'
import python from 'highlight.js/lib/languages/python'
import sqlBase from 'highlight.js/lib/languages/sql'
import type { HLJSApi, Language } from 'highlight.js'
import rehypeHighlight from 'rehype-highlight'
import rehypeKatex from 'rehype-katex'
import remarkGfm from 'remark-gfm'
import remarkMath from 'remark-math'
import 'katex/dist/katex.min.css'
import { getSubject, refLabel } from '../lib/content'
import { displayMath, parseGantt, parseGraph, parsePlot, parseTree, slug, type Node } from '../lib/text'

// SQL și cuvintele PL/SQL care lipsesc din definiția generală.
const sql = (h: HLJSApi): Language => {
  const l = sqlBase(h), k = l.keywords as { keyword: string[] }
  return { ...l, keywords: { ...k, keyword: [...k.keyword, ...'if elsif loop while exit continue goto exception raise pragma package body constant bulk collect forall record varray ref cursor rowtype type is replace procedure immediate minus returning pipe pipelined savepoint trigger before after instead dbms_output'.split(' ')] } }
}

const textOf = (n: ReactNode): string =>
  typeof n === 'string' || typeof n === 'number' ? String(n) : Array.isArray(n) ? n.map(textOf).join('') : isValidElement<{ children?: ReactNode }>(n) ? textOf(n.props.children) : ''

/** [C04:17] → „Curs 4, slide 17”, în afara codului. */
function refs(src: string, subject: string) {
  const s = getSubject(subject)
  return src.split(/(```[\s\S]*?```|`[^`\n]*`)/).map((part, i) => i % 2 ? part : part.replace(/\[([A-Z]+\d+):(\d+)\]/g, (all, k, p) => {
    const x = s?.sources[k]
    return x ? `[\\[${refLabel(x, +p)}\\]](ref:${k})` : all
  })).join('')
}

function Tree({ src }: { src: string }) {
  const W = Math.max(54, ...src.split(/[\s()]+/).map(l => l.length * 10 + 14)), H = 58
  let next = 0, depth = 0
  const nodes: { x: number; y: number; label: string }[] = [], edges: [number, number, number, number][] = []
  const place = (n: Node, d: number): number => {
    depth = Math.max(depth, d)
    const xs = n.kids.map(k => place(k, d + 1))
    const x = xs.length ? (xs[0] + xs[xs.length - 1]) / 2 : next++ * W + W / 2
    xs.forEach(k => edges.push([x, d * H + 20, k, (d + 1) * H + 20]))
    nodes.push({ x, y: d * H + 20, label: n.label })
    return x
  }
  place(parseTree(src), 0)
  const w = next * W, h = depth * H + 40
  return <svg className="tree" viewBox={`0 0 ${w} ${h}`} width={w} height={h} role="img" aria-label={`Arbore: ${src.trim()}`}>
    {edges.map((e, i) => <line key={i} x1={e[0]} y1={e[1]} x2={e[2]} y2={e[3]} />)}
    {nodes.map((n, i) => { const b = Math.max(24, n.label.length * 10 + 8); return <g key={i}><rect x={n.x - b / 2} y={n.y - 13} width={b} height={26} rx={6} /><text x={n.x} y={n.y}>{n.label}</text></g> })}
  </svg>
}

function Graf({ src }: { src: string }) {
  const g = parseGraph(src), S = 88, R = 17, P = 34, id = useId().replace(/:/g, '')
  const pos = new Map(g.nodes.map(n => [n.id, { x: n.x * S, y: n.y * S }]))
  // bucla stă în partea cea mai liberă a vârfului; la egalitate, sus
  const loop = new Map(g.edges.filter(e => e.a === e.b).map(({ a }) => {
    const p = pos.get(a)!, near = g.edges.filter(e => e.a !== e.b && (e.a === a || e.b === a)).map(e => { const q = pos.get(e.a === a ? e.b : e.a)!; return Math.atan2(q.y - p.y, q.x - p.x) })
    const room = (t: number) => Math.min(1, ...near.map(x => Math.acos(Math.cos(x - t))))
    return [a, [-90, 0, 90, 180].map(t => t * Math.PI / 180).reduce((m, t) => room(t) > room(m) + 1e-6 ? t : m)] as const
  }))
  const all = [...pos.values(), ...[...loop].map(([v, t]) => ({ x: pos.get(v)!.x + 16 * Math.cos(t), y: pos.get(v)!.y + 16 * Math.sin(t) }))]
  const x0 = Math.min(...all.map(p => p.x)) - P, y0 = Math.min(...all.map(p => p.y)) - P, w = Math.max(...all.map(p => p.x)) + P - x0, h = Math.max(...all.map(p => p.y)) + P - y0
  const labels: { x: number; y: number; w: number; text: string }[] = []
  const key = (e: { a: string; b: string }) => [e.a, e.b].sort().join(' '), total = new Map<string, number>(), seen = new Map<string, number>()
  g.edges.forEach(e => total.set(key(e), (total.get(key(e)) ?? 0) + 1))
  const text = `${g.edges.some(e => e.arc) ? 'Graf orientat' : 'Graf neorientat'}. Noduri: ${g.nodes.map(n => n.id).join(', ')}. ${g.edges.map(e => `${e.a}${e.arc ? ' spre ' : '–'}${e.b}${e.label ? `, ${e.label}` : ''}`).join('; ')}`
  return <svg className="graf" viewBox={`${x0} ${y0} ${w} ${h}`} width={w} height={h} role="img" aria-label={text}>
    <defs>{['', 'h'].map(k => <marker key={k} id={id + k} className={k && 'hot'} viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth={k ? 15 : 12} markerHeight={k ? 15 : 12} orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" /></marker>)}</defs>
    {g.edges.map((e, i) => {
      const k = key(e), n = seen.get(k) ?? 0, a = pos.get(e.a)!, b = pos.get(e.b)!; seen.set(k, n + 1)
      const end = e.arc ? `url(#${id}${e.hot ? 'h' : ''})` : undefined
      if (e.a === e.b) return <g key={i} className={e.hot ? 'hot' : ''}><path transform={`translate(${a.x} ${a.y}) rotate(${loop.get(e.a)! * 180 / Math.PI + 90})`} d={`M-9 ${2 - R}C-24 -46 24 -46 9 ${2 - R}`} markerEnd={end} /></g>
      // muchiile multiple și arcele opuse se curbează, ca să nu se suprapună
      const m = total.get(k)!, flip = e.a < e.b ? 1 : -1, bend = (n - (m - 1) / 2) * 38 * flip, d = Math.hypot(b.x - a.x, b.y - a.y) || 1
      const nx = -(b.y - a.y) / d, ny = (b.x - a.x) / d, c = { x: (a.x + b.x) / 2 + nx * bend, y: (a.y + b.y) / 2 + ny * bend }
      const edge = (p: { x: number; y: number }) => { const l = Math.hypot(c.x - p.x, c.y - p.y) || 1; return `${p.x + (c.x - p.x) / l * R} ${p.y + (c.y - p.y) / l * R}` }
      if (e.label) {
        // eticheta alunecă pe muchie până nu mai acoperă altă etichetă sau un vârf
        const lw = e.label.length * 8 + 6, at = (t: number) => ({ x: (1 - t) ** 2 * a.x + 2 * t * (1 - t) * c.x + t * t * b.x, y: (1 - t) ** 2 * a.y + 2 * t * (1 - t) * c.y + t * t * b.y })
        const hit = (p: { x: number; y: number }) => labels.filter(l => Math.abs(l.x - p.x) < (l.w + lw) / 2 && Math.abs(l.y - p.y) < 20).length * 2 + [...pos.values()].filter(q => Math.abs(q.x - p.x) < lw / 2 + R && Math.abs(q.y - p.y) < 10 + R).length
        labels.push({ ...[.5, .4, .6, .32, .68, .25, .75].map(at).reduce((m, p) => hit(p) < hit(m) ? p : m), w: lw, text: e.label })
      }
      return <g key={i} className={e.hot ? 'hot' : ''}><path d={`M${edge(a)}Q${c.x} ${c.y} ${edge(b)}`} markerEnd={end} /></g>
    })}
    {labels.map((l, i) => <g key={'e' + i}><rect x={l.x - l.w / 2} y={l.y - 10} width={l.w} height={20} rx={5} /><text x={l.x} y={l.y}>{l.text}</text></g>)}
    {g.nodes.map(n => { const p = pos.get(n.id)!; return <g key={n.id} className={n.hot ? 'node hot' : 'node'}><circle cx={p.x} cy={p.y} r={R} /><text x={p.x} y={p.y}>{n.id}</text></g> })}
  </svg>
}

function Gantt({ src }: { src: string }) {
  const rows = parseGantt(src), ids = [...new Set(rows.flatMap(r => r.bars.map(b => b.id)).filter(x => x !== '-'))]
  const left = rows.some(r => r.name) ? Math.max(...rows.map(r => r.name.length)) * 9 + 14 : 14, H = 38, G = 30
  const t0 = Math.min(...rows.map(r => r.bars[0].from)), t1 = Math.max(...rows.map(r => r.bars[r.bars.length - 1].to))
  // fiecare segment trebuie să încapă cu numele și cu cele două momente de la capete
  const k = Math.min(60, Math.max(620 / (t1 - t0), ...rows.flatMap(r => r.bars.map(b => Math.min(26, Math.max(b.id.length, String(b.to).length) * 9 + 6) / (b.to - b.from)))))
  const w = left + (t1 - t0) * k + 18, h = rows.length * (H + G), x = (t: number) => left + (t - t0) * k
  const text = rows.map(r => (r.name ? r.name + ': ' : '') + r.bars.map(b => `${b.id === '-' ? 'liber' : b.id} de la ${b.from} la ${b.to}`).join(', ')).join('; ')
  return <div className="scroll" tabIndex={0}><svg className="gantt" viewBox={`0 0 ${w} ${h}`} width={w} height={h} role="img" aria-label={`Diagramă Gantt. ${text}`}>
    {rows.map((r, i) => { const y = i * (H + G) + 2; return <g key={r.name}>
      {r.name && <text className="row" x={0} y={y + H / 2}>{r.name}</text>}
      {r.bars.map((b, j) => <g key={j} className={b.id === '-' ? 'idle' : ids.indexOf(b.id) % 2 ? 'odd' : ''}><rect x={x(b.from)} y={y} width={(b.to - b.from) * k} height={H} />{b.id !== '-' && <text x={x((b.from + b.to) / 2)} y={y + H / 2}>{b.id}</text>}</g>)}
      {[...new Set(r.bars.flatMap(b => [b.from, b.to]))].map(t => <text key={t} className="t" x={x(t)} y={y + H + 13}>{t}</text>)}
    </g> })}
  </svg></div>
}

const short = (v: number) => String(+v.toFixed(3)).replace('.', ',')
/** Pas „rotund” pentru gradații: 1, 2 sau 5 ori o putere a lui 10. */
const ticks = (a: number, b: number, n: number) => {
  const raw = (b - a) / n, p = 10 ** Math.floor(Math.log10(raw)), k = [1, 2, 5, 10].find(m => m * p >= raw)! * p
  return Array.from({ length: Math.floor(b / k + 1e-9) - Math.ceil(a / k - 1e-9) + 1 }, (_, i) => (Math.ceil(a / k - 1e-9) + i) * k)
}

function Grafic({ src }: { src: string }) {
  const p = parsePlot(src), W = 560, H = 240, L = 46, B = 30, T = 14, discrete = [...p.bars, ...p.steps], smooth = [...p.curves, ...p.areas].flat()
  const xs = [...discrete, ...smooth].map(q => q[0]), pad = discrete.length ? Math.max(0.6, (Math.max(...xs) - Math.min(...xs)) * 0.08) : 0
  const x0 = Math.min(...xs) - pad, x1 = Math.max(...xs) + pad, top = Math.max(...[...discrete, ...smooth].map(q => q[1])) * 1.06
  const X = (x: number) => L + (x - x0) / (x1 - x0) * (W - L - 12), Y = (y: number) => H - B - y / top * (H - B - T)
  const path = (c: [number, number][]) => c.map(([x, y], i) => `${i ? 'L' : 'M'}${X(x).toFixed(1)} ${Y(y).toFixed(1)}`).join('')
  const jumps = [...p.steps].sort((a, b) => a[0] - b[0]), marks = p.bars.length && p.bars.length <= 14 ? p.bars.map(b => b[0]) : p.steps.length ? p.steps.map(b => b[0]) : ticks(x0, x1, 8)
  const width = p.bars.length > 1 ? Math.min(30, Math.min(...p.bars.map((b, i) => i ? Math.abs(X(b[0]) - X(p.bars[i - 1][0])) : 99)) * 0.7) : 26
  const list = (n: string, v: [number, number][]) => v.length ? `${n}: ${v.map(([a, b]) => `${short(a)}: ${short(b)}`).join('; ')}. ` : ''
  return <div className="scroll" tabIndex={0}><svg className="grafic" viewBox={`0 0 ${W} ${H}`} width={W} height={H} role="img" aria-label={`Grafic. ${list('Probabilități', p.bars)}${list('Funcția de repartiție, valori la salturi', p.steps)}${src.split('\n').filter(l => /^(curba|arie)/.test(l.trim())).join('; ')}`}>
    {ticks(0, top, 4).map(v => <g key={v}><line className="grid" x1={L} x2={W - 12} y1={Y(v)} y2={Y(v)} /><text className="y" x={L - 7} y={Y(v)}>{short(v)}</text></g>)}
    {marks.map(v => <text key={v} x={X(v)} y={H - B + 15}>{short(v)}</text>)}
    {p.areas.map((c, i) => <path key={i} className="area" d={`${path(c)}L${X(c[c.length - 1][0])} ${Y(0)}L${X(c[0][0])} ${Y(0)}Z`} />)}
    {p.bars.map(([x, y]) => <rect key={x} x={X(x) - width / 2} y={Y(y)} width={width} height={Y(0) - Y(y)} rx={2}><title>{`${short(x)}: ${short(y)}`}</title></rect>)}
    {p.curves.map((c, i) => <path key={i} className={i ? 'curve second' : 'curve'} d={path(c)} />)}
    {jumps.length > 0 && [[x0, 0] as [number, number], ...jumps].map(([x, y], i) => { const end = jumps[i]?.[0] ?? x1; return <g key={i}><line className="step" x1={X(x)} x2={X(end)} y1={Y(y)} y2={Y(y)} />{i > 0 && <circle className="on" cx={X(x)} cy={Y(y)} r={4} />}{i < jumps.length && <circle className="off" cx={X(end)} cy={Y(y)} r={4} />}</g> })}
    <line className="axis" x1={L} x2={W - 12} y1={Y(0)} y2={Y(0)} />
  </svg></div>
}

function Code({ src, children }: { src: string; children: ReactNode }) {
  const [done, setDone] = useState(false)
  return <div className="code"><pre tabIndex={0}>{children}</pre>
    {navigator.clipboard && src.trim().includes('\n') && <button type="button" aria-label={done ? 'Copiat' : 'Copiază codul'} title="Copiază codul" onClick={() => navigator.clipboard.writeText(src.trimEnd()).then(() => { setDone(true); setTimeout(() => setDone(false), 1500) }, () => {})}>{done ? <Check size={16} /> : <Copy size={16} />}</button>}</div>
}

export function Md({ children, subject = '', inline }: { children: string; subject?: string; inline?: boolean }) {
  const Box = inline ? 'span' : 'div'
  return <Box className={inline ? 'md inline' : 'md'}><Markdown
    remarkPlugins={[remarkGfm, remarkMath]}
    rehypePlugins={[rehypeKatex, [rehypeHighlight, { languages: { haskell, cpp, c, java, python, bash, sql, csharp, css, javascript, json, xml, cshtml: xml }, plainText: ['quiz', 'tree', 'graf', 'gantt', 'grafic', 'text'] }]]}
    urlTransform={u => u.startsWith('ref:') ? u : defaultUrlTransform(u)}
    components={{
      a: ({ href, children }) => href?.startsWith('ref:') ? <span className="ref">{children}</span> : <a href={href} {...(href?.startsWith('http') ? { target: '_blank', rel: 'noreferrer' } : {})}>{children}</a>,
      // în interiorul unui buton, un paragraf ar fi HTML invalid
      ...(inline ? { p: ({ children }) => <>{children}</> } : {}),
      h2: ({ children }) => <h2 id={slug(textOf(children))}>{children}</h2>,
      table: ({ children }) => <div className="scroll" tabIndex={0}><table>{children}</table></div>,
      blockquote: ({ children }) => {
        const t = textOf(children).trim()
        const [cls, Icon] = t.startsWith('Greșeală') ? ['err', TriangleAlert] as const : t.startsWith('Doar în') ? ['lab', FlaskConical] as const : ['add', Info] as const
        return <div className={'note ' + cls}><Icon size={19} aria-hidden /><div>{children}</div></div>
      },
      pre: ({ children }) => {
        const cls = isValidElement<{ className?: string }>(children) ? children.props.className ?? '' : ''
        const src = textOf(children)
        if (cls.includes('language-tree')) return <Tree src={src} />
        if (cls.includes('language-graf')) return <Graf src={src} />
        if (cls.includes('language-gantt')) return <Gantt src={src} />
        if (cls.includes('language-grafic')) return <Grafic src={src} />
        if (cls.includes('language-quiz')) return <>{src.split(/^Q: /m).slice(1).map(x => {
          const [q, a] = x.split(/^A: /m)
          return <details className="qa" key={q}><summary><Md inline subject={subject}>{q.trim()}</Md></summary><div><Md subject={subject}>{a.trim()}</Md></div></details>
        })}</>
        return <Code src={src}>{children}</Code>
      },
    }}>{refs(displayMath(children), subject)}</Markdown></Box>
}
