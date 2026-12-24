import type { Question } from '../schema'
import type { Answer } from './score'
import { topicScore } from './score'
import type { Card } from './srs'

export type Pool = 'toate' | 'greseli' | 'nevazute' | 'recapitulare'
export interface Filters { chapters: string[]; topic?: string; difficulty: string[]; pool: Pool; count: number }

export function shuffle<T>(xs: readonly T[], rng: () => number = Math.random): T[] {
  const a = [...xs]
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rng() * (i + 1)); [a[i], a[j]] = [a[j], a[i]] }
  return a
}

export function lastAnswers(history: Answer[]) {
  const last = new Map<string, Answer>()
  for (const a of history) { const p = last.get(a.qid); if (!p || a.ts >= p.ts) last.set(a.qid, a) }
  return last
}

/** Întrebările care respectă filtrele, în ordinea în care merită puse. */
export function select(qs: Question[], f: Filters, history: Answer[], cards: Card[], now: number, rng?: () => number): Question[] {
  const last = lastAnswers(history)
  const base = shuffle(qs.filter(q =>
    (!f.chapters.length || f.chapters.includes(q.chapter)) &&
    (!f.topic || q.topic === f.topic) &&
    (!f.difficulty.length || f.difficulty.includes(q.difficulty))), rng)
  if (f.pool === 'greseli') return base.filter(q => last.get(q.id)?.correct === false)
  if (f.pool === 'nevazute') return base.filter(q => !last.has(q.id))
  if (f.pool === 'recapitulare') {
    const due = new Set(cards.filter(c => c.due <= now).map(c => c.qid))
    const byTopic = Map.groupBy(history, a => `${a.chapter}/${a.topic}`)
    const rank = (q: Question) => {
      if (due.has(q.id)) return -1 // scadente primele
      const s = topicScore(byTopic.get(`${q.chapter}/${q.topic}`) ?? []).value
      return (s ?? 0.5) + (last.has(q.id) ? 0.25 : 0) // apoi subiectele slabe, cu prioritate la întrebările nevăzute
    }
    return base.map(q => ({ q, r: rank(q) })).sort((a, b) => a.r - b.r).map(x => x.q)
  }
  return base
}

export function isCorrect(q: Question, chosen: Iterable<string>) {
  const c = new Set(chosen)
  return q.options.every(o => o.correct === c.has(o.id))
}
