import { isValidElement, useState, type ReactNode } from 'react'
import { Check, Copy, FlaskConical, Info, TriangleAlert } from 'lucide-react'
import Markdown, { defaultUrlTransform } from 'react-markdown'
import haskell from 'highlight.js/lib/languages/haskell'
import rehypeHighlight from 'rehype-highlight'
import rehypeKatex from 'rehype-katex'
import remarkGfm from 'remark-gfm'
import remarkMath from 'remark-math'
import 'katex/dist/katex.min.css'
import { getSubject } from '../lib/content'
import { parseTree, slug, type Node } from '../lib/text'

const textOf = (n: ReactNode): string =>
  typeof n === 'string' || typeof n === 'number' ? String(n) : Array.isArray(n) ? n.map(textOf).join('') : isValidElement<{ children?: ReactNode }>(n) ? textOf(n.props.children) : ''

/** [C04:17] → „Curs 4, slide 17”, în afara codului. */
function refs(src: string, subject: string) {
  const s = getSubject(subject)
  return src.split(/(```[\s\S]*?```|`[^`\n]*`)/).map((part, i) => i % 2 ? part : part.replace(/\[([A-Z]+\d+):(\d+)\]/g, (all, k, p) => {
    const x = s?.sources[k]
    return x ? `[\\[${x.label}, ${x.unit} ${p}\\]](ref:${k})` : all
  })).join('')
}

function Tree({ src }: { src: string }) {
  const W = 54, H = 58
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

function Code({ src, children }: { src: string; children: ReactNode }) {
  const [done, setDone] = useState(false)
  return <div className="code"><pre tabIndex={0}>{children}</pre>
    {navigator.clipboard && src.trim().includes('\n') && <button type="button" aria-label={done ? 'Copiat' : 'Copiază codul'} title="Copiază codul" onClick={() => navigator.clipboard.writeText(src.trimEnd()).then(() => { setDone(true); setTimeout(() => setDone(false), 1500) }, () => {})}>{done ? <Check size={16} /> : <Copy size={16} />}</button>}</div>
}

export function Md({ children, subject = '', inline }: { children: string; subject?: string; inline?: boolean }) {
  const Box = inline ? 'span' : 'div'
  return <Box className={inline ? 'md inline' : 'md'}><Markdown
    remarkPlugins={[remarkGfm, remarkMath]}
    rehypePlugins={[rehypeKatex, [rehypeHighlight, { languages: { haskell }, plainText: ['quiz', 'tree', 'text'] }]]}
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
        if (cls.includes('language-quiz')) return <>{src.split(/^Q: /m).slice(1).map(x => {
          const [q, a] = x.split(/^A: /m)
          return <details className="qa" key={q}><summary><Md inline subject={subject}>{q.trim()}</Md></summary><div><Md subject={subject}>{a.trim()}</Md></div></details>
        })}</>
        return <Code src={src}>{children}</Code>
      },
    }}>{refs(children, subject)}</Markdown></Box>
}
