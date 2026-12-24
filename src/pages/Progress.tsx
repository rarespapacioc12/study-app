import { useState } from 'react'
import { Link } from 'react-router-dom'
import { Bar, Loading, Page, pct, Status, useProgress, useSubject } from '../components/ui'
import { chapterScore, daily, level, topicScore } from '../lib/score'
import { plural } from '../lib/text'
import { Next } from './Subject'

const day = (d: number) => new Date(d).toLocaleDateString('ro', { day: 'numeric', month: 'short' })
function Evolution({ rows }: { rows: ReturnType<typeof daily> }) {
  const [on, setOn] = useState<number>(), [table, setTable] = useState(false)
  const W = window.innerWidth < 760 ? 360 : 720, H = 220, L = 44, R = 16, T = 12, B = 30
  const t0 = rows[0].day, span = rows[rows.length - 1].day - t0
  const x = (d: number) => span ? L + (d - t0) / span * (W - L - R) : (L + W - R) / 2, y = (v: number) => T + (1 - v) * (H - T - B)
  const pts = rows.map(r => ({ ...r, v: r.correct / r.total, px: x(r.day), py: y(r.correct / r.total) }))
  const near = (e: React.PointerEvent<SVGSVGElement>) => {
    const b = e.currentTarget.getBoundingClientRect(), px = (e.clientX - b.left) / b.width * W
    setOn(pts.reduce((m, q, i) => Math.abs(q.px - px) < Math.abs(pts[m].px - px) ? i : m, 0))
  }
  const h = on === undefined ? undefined : pts[on]
  return <><div className="row between"><h2>Evoluție</h2><button className="link small" onClick={() => setTable(!table)}>{table ? 'Vezi graficul' : 'Vezi tabelul'}</button></div>
    <p className="muted small">Procentul de răspunsuri corecte, pe zile.</p>
    {table ? <div className="md"><div className="scroll"><table><thead><tr><th>Zi</th><th>Răspunsuri</th><th>Corecte</th><th>Procent</th></tr></thead><tbody>{pts.map(r => <tr key={r.day}><td>{day(r.day)}</td><td>{r.total}</td><td>{r.correct}</td><td>{pct(r.v)}</td></tr>)}</tbody></table></div></div>
      : <div className="chart"><svg viewBox={`0 0 ${W} ${H}`} role="img" tabIndex={0} aria-label={`Evoluție: ${pts.map(r => `${day(r.day)} ${pct(r.v)}`).join(', ')}`} onPointerMove={near} onPointerDown={near} onPointerLeave={() => setOn(undefined)} onBlur={() => setOn(undefined)}
        onKeyDown={e => { const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { setOn(Math.min(pts.length - 1, Math.max(0, (on ?? -1) + d))); e.preventDefault() } }}>
        {[0, .5, 1].map(v => <g key={v}><line x1={L} x2={W - R} y1={y(v)} y2={y(v)} stroke={v ? 'var(--grid)' : '#474747'} /><text x={L - 8} y={y(v) + 4} textAnchor="end">{v * 100}%</text></g>)}
        <text x={pts[0].px} y={H - 8} textAnchor={span ? 'start' : 'middle'}>{day(pts[0].day)}</text>{span > 0 && <text x={W - R} y={H - 8} textAnchor="end">{day(pts[pts.length - 1].day)}</text>}
        {h && <line x1={h.px} x2={h.px} y1={T} y2={H - B} stroke="#666" />}
        <polyline points={pts.map(q => `${q.px},${q.py}`).join(' ')} fill="none" stroke="var(--mark)" strokeWidth={2} strokeLinejoin="round" />
        {(pts.length <= 30 ? pts : h ? [h] : []).map(q => <circle key={q.day} cx={q.px} cy={q.py} r={q === h ? 6 : 4} fill="var(--mark)" stroke="var(--page)" strokeWidth={2} />)}
      </svg>{h && <div className="tip" style={{ left: `clamp(80px, ${h.px / W * 100}%, calc(100% - 80px))`, top: `${h.py / H * 100}%` }}><b>{pct(h.v)}</b> · {day(h.day)}, {h.correct} din {h.total}</div>}</div>}
  </>
}
export default function Progress() {
  const s = useSubject(), p = useProgress(s.id)
  if (!p.answers) return <Loading error={p.error} />
  const answers = p.answers, due = p.cards!.filter(c => c.due <= Date.now()).length
  const chapters = s.chapters.map(c => { const own = answers.filter(a => a.chapter === c.id)
    return { c, score: chapterScore(own), topics: c.topics.map(t => ({ t, c, score: topicScore(own.filter(a => a.topic === t.id)) })) } })
  const topics = chapters.flatMap(x => x.topics).filter(x => x.score.value !== null).sort((a, b) => a.score.value! - b.score.value!)
  const weak = topics.filter(x => level(x.score) === 'slab').slice(0, 5), strong = topics.filter(x => level(x.score) === 'bine').reverse().slice(0, 5)
  const test = (c: string, t?: string) => `/${s.id}/test?cap=${c}${t ? `&subiect=${t}` : ''}&start=1`
  return <Page title="Progres" wide>
    <div className="stats"><div><b>{answers.length}</b><span>{answers.length === 1 ? 'răspuns dat' : 'răspunsuri date'}</span></div><div><b>{answers.length ? pct(answers.filter(a => a.correct).length / answers.length) : '–'}</b><span>corecte în total</span></div><div><b>{due}</b><span>de repetat azi</span></div></div>
    {due > 0 && <p><Link className="btn" to={`/${s.id}/test?mod=recapitulare&start=1`}>Repetă acum</Link></p>}
    <Next s={s} p={p} />
    <div className="duo"><section><h2>Puncte slabe</h2>
    {weak.length ? <ul className="list">{weak.map(x => <li key={x.c.id + x.t.id}><div className="grow"><b>{x.t.title}</b><div className="muted small">{x.c.title}, {pct(x.score.value)}</div></div><Link to={`/${s.id}/ghid/${x.c.id}`}>Ghid</Link><Link to={test(x.c.id, x.t.id)}>Test țintit</Link></li>)}</ul>
      : <p className="muted">{topics.length ? 'Niciun subiect sub 60%.' : 'Răspunde la cel puțin 5 întrebări dintr-un subiect ca să apară aici.'}</p>}
    </section><section><h2>Puncte forte</h2>
    {strong.length ? <ul className="list">{strong.map(x => <li key={x.c.id + x.t.id}><div className="grow"><b>{x.t.title}</b><div className="muted small">{x.c.title}</div></div>{pct(x.score.value)}</li>)}</ul> : <p className="muted">Niciun subiect peste 80% încă.</p>}</section></div>
    {answers.length > 0 && <Evolution rows={daily(answers)} />}
    <h2>Pe capitole</h2>
    <p className="muted small">Răspunsurile recente și întrebările grele cântăresc mai mult. Un capitol are scor după 10 răspunsuri, un subiect după 5.</p>
    <ul className="list">{chapters.map(({ c, score, topics }) => <li key={c.id}><details className="grow"><summary><span className="hbar" style={{ display: 'inline-grid', width: 'calc(100% - 24px)', verticalAlign: 'middle' }}>
      <span>{+c.id}. {c.title}</span><Bar value={score.value ?? 0} /><span>{pct(score.value)}</span><Status score={score} /></span></summary>
      <ul>{topics.map(({ t, score }) => <li key={t.id}>{t.title}: {score.value === null ? <span className="muted">date insuficiente ({score.count}/{score.needed})</span> : pct(score.value)} · <Link to={test(c.id, t.id)}>test țintit</Link></li>)}</ul>
      <p className="row"><Link to={`/${s.id}/ghid/${c.id}`}>Ghid</Link><Link to={test(c.id)}>Test din capitol</Link></p></details></li>)}</ul>
    <p className="muted small">{plural(answers.length, 'răspuns păstrat', 'răspunsuri păstrate')} în acest browser. <Link to="/setari">Fă un backup</Link>.</p>
  </Page>
}
