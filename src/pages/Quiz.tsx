import { useCallback, useEffect, useRef, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { ArrowRight } from 'lucide-react'
import { DIFF, Loading, Page, pct, Ring, useProgress, useSubject } from '../components/ui'
import { Md } from '../components/Md'
import { loadQuestions, refText, useLoad } from '../lib/content'
import { saveAnswer } from '../lib/db'
import { isCorrect, select, shuffle, type Pool } from '../lib/quiz'
import { plural } from '../lib/text'
import type { Question, Subject } from '../schema'

type Item = { q: Question; chosen: string[]; checked: boolean }
type Run = { exam: boolean; items: Item[]; end?: number }
const POOLS: [Pool, string][] = [['toate', 'Toate'], ['recapitulare', 'Recapitulare inteligentă'], ['nevazute', 'Întrebări nevăzute'], ['greseli', 'Doar greșelile mele']]

function Options({ item, onChoose, reveal }: { item: Item; onChoose: (id: string) => void; reveal: boolean }) {
  const many = item.q.answerType === 'multiple'
  return <div className="options" role={many ? 'group' : 'radiogroup'} aria-label="Variante de răspuns">{item.q.options.map((o, i) => {
    const on = item.chosen.includes(o.id)
    return <button key={o.id} type="button" className={'option' + (reveal ? o.correct ? ' ok' : on ? ' no' : '' : '')} role={many ? 'checkbox' : 'radio'} aria-checked={on} disabled={reveal} onClick={() => onChoose(o.id)}>
      <span className="key">{i + 1}</span>
      <span><Md inline>{o.text}</Md>{reveal && <>
        {(o.correct || on) && <span className="verdict">{o.correct ? '✓ Corect' : '✗ Greșit'}{on && ', ales de tine'}</span>}
        <span className="why"><Md inline>{o.explanation.replace(/^Corect\. /, '')}</Md></span></>}</span>
    </button>
  })}</div>
}
const Prompt = ({ q, s }: { q: Question; s: Subject }) => <>
  <p className="row muted small"><span>{s.chapters.find(c => c.id === q.chapter)?.title}</span><span className="tag">{DIFF[q.difficulty]}</span></p>
  <Md>{q.prompt}</Md>
</>
const Source = ({ q, s }: { q: Question; s: Subject }) => <p className="small">
  {q.refs.map((r, i) => <span key={i}><span className="ref">{refText(s, r)}</span> </span>)} <Link to={`/${s.id}/ghid/${q.chapter}`}>Deschide capitolul</Link></p>

export default function Quiz() {
  const s = useSubject(), p = useProgress(s.id), [params, setParams] = useSearchParams()
  const { data: all, error } = useLoad(() => loadQuestions(s.id), [s.id])
  const [chapters, setChapters] = useState<string[]>(() => params.get('cap') ? [params.get('cap')!] : [])
  const [topic, setTopic] = useState(params.get('subiect') ?? '')
  const [difficulty, setDifficulty] = useState<string[]>([])
  const [pool, setPool] = useState<Pool>(POOLS.some(x => x[0] === params.get('mod')) ? params.get('mod') as Pool : 'toate')
  const [count, setCount] = useState(10), [exam, setExam] = useState(false), [minutes, setMinutes] = useState<number>()
  const [run, setRun] = useState<Run>(), [at, setAt] = useState(0), [finished, setFinished] = useState(false), [failure, setFailure] = useState('')
  const [now, setNow] = useState(Date.now())
  const finishing = useRef(false)

  const found = all && p.answers ? select(all, { chapters, topic: topic || undefined, difficulty, pool, count }, p.answers, p.cards!, Date.now()) : []
  const size = Math.max(0, Math.min(count || 0, found.length)), time = minutes ?? Math.max(1, size * 2)
  const start = useCallback((qs: Question[], ex: boolean, mins: number) => {
    finishing.current = false
    setRun({ exam: ex, items: qs.map(q => ({ q: { ...q, options: shuffle(q.options) }, chosen: [], checked: false })), end: ex ? Date.now() + mins * 60_000 : undefined })
    setAt(0); setFinished(false); setFailure(''); setNow(Date.now()); window.scrollTo({ top: 0, behavior: 'instant' })
  }, [])

  // „Test din capitol” pornește direct
  const auto = params.get('start') === '1'
  useEffect(() => {
    if (!auto || !all || !p.answers) return
    const cap = params.get('cap'), mod = params.get('mod') as Pool | null
    const qs = select(all, { chapters: cap ? [cap] : [], topic: params.get('subiect') ?? undefined, difficulty: [], pool: mod ?? 'recapitulare', count: 10 }, p.answers, p.cards!, Date.now()).slice(0, 10)
    setParams({}, { replace: true })
    if (qs.length) start(qs, false, 0)
  }, [auto, all, p.answers, p.cards, params, setParams, start])

  const store = (i: Item) => saveAnswer({ qid: i.q.id, subject: s.id, chapter: i.q.chapter, topic: i.q.topic, difficulty: i.q.difficulty, correct: isCorrect(i.q, i.chosen), ts: Date.now() })
    .catch(e => setFailure(`Răspunsul nu a putut fi salvat: ${e.message}`))
  const finish = useCallback(async () => {
    if (!run || finishing.current) return
    finishing.current = true
    if (run.exam) for (const i of run.items) if (i.chosen.length) await store(i)
    setFinished(true); window.scrollTo({ top: 0, behavior: 'instant' }); await p.reload()
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [run])

  const active = !!run && !finished, item = run?.items[at]
  const choose = (id: string) => {
    if (!run || !item || item.checked) return
    const many = item.q.answerType === 'multiple'
    const chosen = many ? item.chosen.includes(id) ? item.chosen.filter(x => x !== id) : [...item.chosen, id] : [id]
    setRun({ ...run, items: run.items.map((x, i) => i === at ? { ...x, chosen } : x) })
  }
  const move = (to: number) => { setAt(to); window.scrollTo({ top: 0, behavior: 'instant' }) }
  const confirm = () => {
    if (!run || !item) return
    if (!run.exam && !item.checked) {
      if (!item.chosen.length) return
      setRun({ ...run, items: run.items.map((x, i) => i === at ? { ...x, checked: true } : x) })
      void store(item)
    } else if (at + 1 < run.items.length) move(at + 1)
    else if (!run.exam) void finish()
  }
  const keys = useRef<(e: KeyboardEvent) => void>(() => {})
  useEffect(() => { keys.current = e => {
    if (!active || !item || e.ctrlKey || e.altKey || e.metaKey || e.repeat) return
    const el = e.target as HTMLElement
    if (document.querySelector('dialog[open]') || el.closest('input, select')) return
    if (/^[1-4]$/.test(e.key)) { choose(item.q.options[+e.key - 1].id); e.preventDefault() }
    // Enter pe alt buton sau pe un link își păstrează rolul obișnuit
    else if (e.key === 'Enter' && (!el.closest('a, button, input, select') || el.closest('.option'))) { confirm(); e.preventDefault() }
    else if (run!.exam && e.key === 'ArrowRight' && at + 1 < run!.items.length) move(at + 1)
    else if (run!.exam && e.key === 'ArrowLeft' && at > 0) move(at - 1)
  } })
  useEffect(() => { const h = (e: KeyboardEvent) => keys.current(e); window.addEventListener('keydown', h); return () => window.removeEventListener('keydown', h) }, [])
  useEffect(() => { if (!active || !run?.exam) return
    const t = setInterval(() => setNow(Date.now()), 500), warn = (e: BeforeUnloadEvent) => e.preventDefault()
    window.addEventListener('beforeunload', warn)
    return () => { clearInterval(t); window.removeEventListener('beforeunload', warn) }
  }, [active, run?.exam])
  const left = run?.end ? Math.max(0, Math.ceil((run.end - now) / 1000)) : 0
  useEffect(() => { if (active && run?.exam && run.end! <= now) void finish() }, [active, run, now, finish])

  if (!all || !p.answers || auto) return <Loading error={error ?? p.error} />

  if (run && finished) {
    const done = run.exam ? run.items : run.items.filter(i => i.checked), good = done.filter(i => isCorrect(i.q, i.chosen)), wrong = done.filter(i => !good.includes(i)), blank = done.filter(i => !i.chosen.length).length
    return <Page title="Rezultat">
      <div className="score"><Ring value={done.length ? good.length / done.length : 0} label={`Scor ${done.length ? pct(good.length / done.length) : '–'}`}><b>{done.length ? pct(good.length / done.length) : '–'}</b></Ring><p className="big">{good.length} din {done.length} răspunsuri corecte</p></div>
      {failure && <p role="alert" className="note err">{failure}</p>}
      {blank > 0 && <p>{plural(blank, 'întrebare a rămas', 'întrebări au rămas')} fără răspuns. În scorul simulării contează ca greșite, dar nu intră în progres.</p>}
      <div className="row">{wrong.length > 0 && <button className="btn main" onClick={() => start(wrong.map(i => i.q), false, 0)}>Repetă greșelile</button>}
        <button className="btn" onClick={() => setRun(undefined)}>Test nou</button><Link className="btn" to={`/${s.id}/progres`}>Vezi progresul</Link></div>
      {(run.exam ? done : wrong).map(i => <section key={i.q.id} className="panel"><Prompt q={i.q} s={s} /><Options item={i} onChoose={() => {}} reveal />{!i.chosen.length && <p>Fără răspuns.</p>}<Source q={i.q} s={s} /></section>)}
    </Page>
  }

  if (run && item) {
    const answered = run.items.filter(i => i.chosen.length).length, last = at + 1 === run.items.length
    return <div className="wrap quiz">
      <div className="row between"><h1>Întrebarea {at + 1} din {run.items.length}</h1>
        {run.exam ? <span className="timer" role="timer">{Math.floor(left / 60)}:{String(left % 60).padStart(2, '0')}</span> : <button className="link" onClick={() => void finish()}>Încheie testul</button>}</div>
      <div className="bar" style={{ margin: '12px 0 20px' }}><i style={{ width: `${(run.exam ? answered : at + (item.checked ? 1 : 0)) / run.items.length * 100}%` }} /></div>
      {failure && <p role="alert" className="note err">{failure}</p>}
      <div className="ask" key={item.q.id}><Prompt q={item.q} s={s} />
      {item.q.answerType === 'multiple' && <p className="muted">Alege toate variantele corecte.</p>}
      <Options item={item} onChoose={choose} reveal={item.checked} /></div>
      <div role="status">{item.checked && <p className={'verdictline ' + (isCorrect(item.q, item.chosen) ? 'bine' : 'slab')}>{isCorrect(item.q, item.chosen) ? 'Răspuns corect.' : 'Răspuns greșit.'}</p>}</div>
      {item.checked && <Source q={item.q} s={s} />}
      <div className="row actions">
        {run.exam ? <>
          <button className="btn" disabled={!at} onClick={() => move(at - 1)}>Înapoi</button>
          {!last && <button className="btn main" onClick={() => move(at + 1)}>Înainte</button>}
          <button className={'btn' + (last ? ' main' : '')} onClick={() => void finish()}>Încheie și corectează</button>
        </> : <button className="btn main" disabled={!item.chosen.length} onClick={confirm}>{!item.checked ? 'Confirmă' : last ? 'Vezi rezultatul' : 'Următoarea'}</button>}
      </div>
      {run.exam && <div className="dots" role="group" aria-label="Întrebări">{run.items.map((x, i) => <button key={x.q.id} aria-current={i === at} aria-label={`Întrebarea ${i + 1}${x.chosen.length ? ', cu răspuns' : ''}`} className={x.chosen.length ? 'done' : ''} onClick={() => move(i)}>{i + 1}</button>)}</div>}
      <p className="muted small keys">Taste: 1–4 alege, Enter {run.exam ? 'trece mai departe, ← → schimbă întrebarea' : 'confirmă'}.</p>
    </div>
  }

  const flip = (xs: string[], x: string) => xs.includes(x) ? xs.filter(y => y !== x) : [...xs, x]
  const topics = chapters.length === 1 ? s.chapters.find(c => c.id === chapters[0])!.topics : []
  return <Page title="Teste">
    <div className="setup"><div>
    <fieldset><legend>Mod</legend><div className="seg">
      <button className="btn" aria-pressed={!exam} onClick={() => setExam(false)}>Antrenament</button><button className="btn" aria-pressed={exam} onClick={() => setExam(true)}>Simulare de examen</button></div>
      <p className="muted small">{exam ? 'Cu timp limitat; corectarea apare la final.' : 'Vezi explicația după fiecare răspuns.'}</p></fieldset>
    <fieldset><legend>Întrebări</legend><div className="chips">{POOLS.map(([k, t]) => <button key={k} className="btn" aria-pressed={pool === k} onClick={() => setPool(k)}>{t}</button>)}</div>
      {pool === 'recapitulare' && <p className="muted small">Întâi întrebările care trebuie repetate azi, apoi cele din subiectele la care greșești mai des.</p>}</fieldset>
    <fieldset><legend>Capitole</legend><div className="chips"><button className="btn" aria-pressed={!chapters.length} onClick={() => { setChapters([]); setTopic('') }}>Toate</button>
      {s.chapters.map(c => <button key={c.id} className="btn" aria-pressed={chapters.includes(c.id)} onClick={() => { setChapters(flip(chapters, c.id)); setTopic('') }}>{+c.id}. {c.title}</button>)}</div></fieldset>
    {topics.length > 1 && <fieldset><legend>Subiect</legend><div className="chips"><button className="btn" aria-pressed={!topic} onClick={() => setTopic('')}>Toate</button>{topics.map(t => <button key={t.id} className="btn" aria-pressed={topic === t.id} onClick={() => setTopic(t.id)}>{t.title}</button>)}</div></fieldset>}
    <fieldset><legend>Dificultate</legend><div className="chips"><button className="btn" aria-pressed={!difficulty.length} onClick={() => setDifficulty([])}>Toate</button>
      {Object.entries(DIFF).map(([k, t]) => <button key={k} className="btn" aria-pressed={difficulty.includes(k)} onClick={() => setDifficulty(flip(difficulty, k))}>{t}</button>)}</div></fieldset>
    </div><aside className="panel">
    <div className="fields">
      <label>Număr de întrebări<input type="number" min={1} max={200} value={count || ''} onChange={e => setCount(Math.min(200, Math.max(0, Math.floor(+e.target.value))))} /></label>
      {exam && <label>Minute<input type="number" min={1} max={300} value={minutes ?? time} onChange={e => setMinutes(Math.min(300, Math.max(0, Math.floor(+e.target.value))) || undefined)} /></label>}
    </div>
    <p role="status">{found.length ? `${plural(found.length, 'întrebare corespunde', 'întrebări corespund')} filtrelor.` : pool === 'greseli' ? 'Nu ai greșeli necorectate pentru aceste filtre.' : 'Nicio întrebare nu corespunde. Schimbă filtrele.'}</p>
    <button className="btn main" disabled={!size} onClick={() => start(found.slice(0, size), exam, time)}>Începe{size ? ` (${plural(size, 'întrebare', 'întrebări')})` : ''}<ArrowRight size={18} aria-hidden /></button>
    </aside></div>
  </Page>
}
