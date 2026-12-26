import { describe, expect, it } from 'vitest'
import type { Question, Subject } from '../src/schema'
import { extractRegion } from '../src/lib/content'
import { isCorrect, select, shuffle, type Filters } from '../src/lib/quiz'
import { chapterScore, daily, level, nextChapter, topicScore, type Answer } from '../src/lib/score'
import { INTERVALS, review } from '../src/lib/srs'
import { displayMath, fold, parseGantt, parseGraph, parsePlot, parseTree, plural, search } from '../src/lib/text'

const DAY = 86_400_000
const ans = (o: Partial<Answer> = {}): Answer => ({ qid: 'q', subject: 'pf', chapter: '01', topic: 't', difficulty: 'mediu', correct: true, ts: 0, ...o })
const many = (n: number, o: Partial<Answer>) => Array.from({ length: n }, (_, i) => ans({ ts: i, ...o }))
const question = (id: string, o: Partial<Question> = {}): Question => ({
  id, subject: 'pf', chapter: '01', topic: 't', difficulty: 'usor', kind: 'concept', answerType: 'single', prompt: 'Întrebare?', refs: [{ source: 'C01', page: 1 }], verification: { blind: true, executed: false },
  options: (['a', 'b', 'c', 'd'] as const).map(x => ({ id: x, text: x, correct: x === 'a', explanation: 'explicație lungă' })), ...o })

describe('scor', () => {
  it('nu dă scor sub minimul de răspunsuri', () => {
    expect(topicScore(many(4, {})).value).toBeNull()
    expect(topicScore(many(5, {})).value).toBe(1)
    expect(chapterScore(many(9, {})).value).toBeNull()
    expect(level(topicScore([]))).toBe('insuficient')
  })
  it('răspunsurile recente cântăresc mai mult', () => {
    const better = [...many(5, { correct: false }), ...many(5, {}).map(a => ({ ...a, ts: a.ts + 100 }))]
    const worse = [...many(5, {}), ...many(5, { correct: false }).map(a => ({ ...a, ts: a.ts + 100 }))]
    expect(topicScore(better).value!).toBeGreaterThan(0.5)
    expect(topicScore(worse).value!).toBeLessThan(0.5)
  })
  it('întrebările grele cântăresc mai mult', () => {
    const mix = (hard: boolean) => many(6, {}).map((a, i) => ({ ...a, ts: 0, difficulty: i % 2 ? 'greu' as const : 'usor' as const, correct: (i % 2 === 1) === hard }))
    expect(topicScore(mix(true)).value!).toBeGreaterThan(topicScore(mix(false)).value!)
  })
  it('pragurile nivelurilor', () => {
    const l = (value: number) => level({ value, count: 10, needed: 5 })
    expect([l(.8), l(.79), l(.6), l(.59)]).toEqual(['bine', 'mediu', 'mediu', 'slab'])
  })
  it('recomandă întâi capitolul slab, apoi cel neparcurs, apoi cel netestat', () => {
    const chs = ['01', '02'].map(id => ({ id, title: id, courses: [], labs: [], prereq: [], topics: [] })) as Subject['chapters']
    expect(nextChapter(chs, many(10, { chapter: '02', correct: false }), new Set())).toMatchObject({ chapter: { id: '02' }, reason: 'slab' })
    expect(nextChapter(chs, [], new Set(['01']))).toMatchObject({ chapter: { id: '02' }, reason: 'neparcurs' })
    expect(nextChapter(chs, [], new Set(['01', '02']))).toMatchObject({ chapter: { id: '01' }, reason: 'netestat' })
    expect(nextChapter(chs, [...many(10, {}), ...many(10, { chapter: '02' })], new Set(['01', '02']))).toBeNull()
  })
  it('grupează pe zile, în ordine', () => {
    expect(daily([ans({ ts: 5 * DAY }), ans({ ts: DAY, correct: false }), ans({ ts: 5 * DAY + 1, correct: false })]).map(d => [d.total, d.correct])).toEqual([[1, 0], [2, 1]])
  })
})

describe('repetiție spațiată', () => {
  it('o greșeală intră în repetiție, un răspuns bun la o întrebare nouă nu', () => {
    expect(review(undefined, 'q', 'pf', false, 0)).toEqual({ qid: 'q', subject: 'pf', step: 0, due: DAY })
    expect(review(undefined, 'q', 'pf', true, 0)).toBeNull()
  })
  it('intervalele cresc, apoi întrebarea iese', () => {
    let c = review(undefined, 'q', 'pf', false, 0), seen = 0
    while (c) { const now = c.due; c = review(c, 'q', 'pf', true, now); seen++; if (c) expect(c.due - now).toBe(INTERVALS[seen] * DAY) }
    expect(seen).toBe(INTERVALS.length)
  })
  it('răspunsul bun înainte de termen nu avansează, cel greșit resetează', () => {
    const c = { qid: 'q', subject: 'pf', step: 2, due: 10 * DAY }
    expect(review(c, 'q', 'pf', true, DAY)).toBe(c)
    expect(review(c, 'q', 'pf', false, DAY)).toMatchObject({ step: 0, due: 2 * DAY })
  })
})

describe('selecția întrebărilor', () => {
  const qs = [question('1'), question('2', { chapter: '02' }), question('3', { difficulty: 'greu' }), question('4', { topic: 'u' })]
  const f = (o: Partial<Filters>): Filters => ({ chapters: [], difficulty: [], pool: 'toate', count: 10, ...o })
  const ids = (o: Partial<Filters>, h: Answer[] = [], cards = [] as Parameters<typeof select>[3]) => select(qs, f(o), h, cards, 100).map(q => q.id)
  it('filtrează după capitol, subiect și dificultate', () => {
    expect(ids({ chapters: ['02'] })).toEqual(['2'])
    expect(ids({ topic: 'u' })).toEqual(['4'])
    expect(ids({ difficulty: ['greu'] })).toEqual(['3'])
  })
  it('„greșelile mele” ține cont doar de ultimul răspuns', () => {
    const h = [ans({ qid: '1', correct: false, ts: 1 }), ans({ qid: '1', ts: 2 }), ans({ qid: '3', ts: 1 }), ans({ qid: '3', correct: false, ts: 2 })]
    expect(ids({ pool: 'greseli' }, h)).toEqual(['3'])
    expect(ids({ pool: 'nevazute' }, h).sort()).toEqual(['2', '4'])
  })
  it('recapitularea pune întâi întrebările scadente', () => {
    expect(ids({ pool: 'recapitulare' }, [ans({ qid: '3', correct: false })], [{ qid: '3', subject: 'pf', step: 0, due: 50 }, { qid: '1', subject: 'pf', step: 0, due: 500 }])[0]).toBe('3')
  })
  it('amestecarea păstrează elementele și nu modifică originalul', () => {
    const xs = [1, 2, 3, 4, 5]
    expect([...shuffle(xs)].sort()).toEqual(xs); expect(xs).toEqual([1, 2, 3, 4, 5])
    expect(shuffle(xs, () => 0)).not.toEqual(xs)
  })
  it('răspunsul multiplu trebuie să fie exact', () => {
    const q = question('m', { answerType: 'multiple' }); q.options[1].correct = true
    expect([['a'], ['a', 'b'], ['b', 'a'], ['a', 'b', 'c'], []].map(x => isCorrect(q, x))).toEqual([false, true, true, false, false])
  })
})

describe('text', () => {
  it('caută fără diacritice', () => {
    const docs = [{ title: 'Funcții pure', where: '', to: '/a', text: 'Aceeași intrare' }, { title: 'Alt', where: '', to: '/b', text: 'nimic' }]
    expect(search(docs, 'functii INTRARE').map(d => d.to)).toEqual(['/a'])
    expect(search(docs, '  ')).toEqual([])
    expect(fold('Șțăîâ')).toBe('staia')
  })
  it('pluralul românesc', () => expect([0, 1, 2, 19, 20, 101, 100, 120].map(n => plural(n, 'test', 'teste'))).toEqual(['0 teste', '1 test', '2 teste', '19 teste', '20 de teste', '101 teste', '100 de teste', '120 de teste']))
  it('citește arbori', () => expect(parseTree('(+ 1 (* 2 3))')).toEqual({ label: '+', kids: [{ label: '1', kids: [] }, { label: '*', kids: [{ label: '2', kids: [] }, { label: '3', kids: [] }] }] }))
  it('citește diagrame Gantt', () => {
    expect(parseGantt('P1:0-24 -:24-25 P2:25-27.5')[0].bars[2]).toEqual({ id: 'P2', from: 25, to: 27.5 })
    expect(parseGantt('CPU0/T1:0-4 CPU1/T2:0-2').map(r => r.name)).toEqual(['CPU0', 'CPU1'])
    for (const x of ['', 'P1:3-3', 'P1:0-4 P2:3-5', 'P1 0-4']) expect(() => parseGantt(x)).toThrow()
  })
  it('citește grafice', () => {
    const p = parsePlot('bare 1:1/4 2:0.75\ntrepte 0:0.7 1:1\nlinie 0,0 1,2')
    expect([p.bars, p.steps, p.curves]).toEqual([[[1, 0.25], [2, 0.75]], [[0, 0.7], [1, 1]], [[[0, 0], [1, 2]]]])
    const at = (s: string) => parsePlot(`curba ${s}`).curves[0]
    expect(at('normal(0,1) 0 1')[0][1]).toBeCloseTo(0.39894, 5)
    expect(at('Fnormal(0,1) 1 2')[0][1]).toBeCloseTo(0.8413, 4)
    expect(at('exp(2) 0 1')[0][1]).toBe(2)
    expect(at('unif(1,3) 0 4')[80][1]).toBe(0.5)
    expect(at('Fcauchy(0,1) 0 1')[0][1]).toBe(0.5)
    for (const x of ['', 'bare', 'bare 1', 'bare 1:1/0', 'curba beta(1,2) 0 1', 'curba exp(1) 2 1', 'altceva 1:2']) expect(() => parsePlot(x)).toThrow()
  })
  it('citește grafuri', () => {
    const g = parseGraph('1(0,0) 2(1,0.5)* 1-2:2/5 2>1*')
    expect(g.nodes).toEqual([{ id: '1', x: 0, y: 0, hot: false }, { id: '2', x: 1, y: 0.5, hot: true }])
    expect(g.edges).toEqual([{ a: '1', b: '2', arc: false, label: '2/5', hot: false }, { a: '2', b: '1', arc: true, label: '', hot: true }])
    expect(parseGraph('a-b b-c').nodes).toHaveLength(3)
    for (const x of ['', '1--2', '1(0,0) 1-2']) expect(() => parseGraph(x)).toThrow()
  })
  it('extrage o regiune de cod', () => {
    expect(extractRegion('x\n-- #region a\ncod\n-- #endregion\n', 'a')).toBe('cod')
    expect(extractRegion('// #region ab\nx\n// #endregion\n// #region a\ncod\n// #endregion', 'a')).toBe('cod')
    expect(() => extractRegion('x', 'a')).toThrow()
  })
})

it('formula de pe un rând întreg primește rândul ei', () => {
  expect(displayMath('a\n$$x+1$$\n> $$y$$')).toBe('a\n$$\nx+1\n$$\n> $$\n> y\n> $$')
  expect(displayMath('text $$x$$ text și $y$')).toBe('text $$x$$ text și $y$')
  // o linie cu multe spații la început nu are voie să blocheze pagina
  const wide = ' '.repeat(5000) + 'notify();'
  expect(displayMath(wide)).toBe(wide)
})
