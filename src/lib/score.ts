import type { Chapter, Difficulty } from '../schema'

export interface Answer {
  id?: number; qid: string; subject: string; chapter: string; topic: string
  difficulty: Difficulty; correct: boolean; ts: number
}
export interface Score { value: number | null; count: number; needed: number }

export const MIN_TOPIC = 5
export const MIN_CHAPTER = 10
const HALF_LIFE = 20
const WEIGHT: Record<Difficulty, number> = { usor: 1, mediu: 1.5, greu: 2 }

/** Suma ponderată a unui subiect: dificultate × recență (înjumătățire la 20 de răspunsuri mai noi). */
function weigh(answers: Answer[]) {
  const sorted = [...answers].sort((a, b) => b.ts - a.ts)
  let good = 0, all = 0
  sorted.forEach((a, newer) => {
    const w = WEIGHT[a.difficulty] * 0.5 ** (newer / HALF_LIFE)
    all += w
    if (a.correct) good += w
  })
  return { good, all }
}

export function topicScore(answers: Answer[]): Score {
  const { good, all } = weigh(answers)
  return { value: answers.length >= MIN_TOPIC ? good / all : null, count: answers.length, needed: MIN_TOPIC }
}

export function chapterScore(answers: Answer[]): Score {
  const byTopic = Map.groupBy(answers, a => a.topic)
  let good = 0, all = 0
  for (const group of byTopic.values()) { const w = weigh(group); good += w.good; all += w.all }
  return { value: answers.length >= MIN_CHAPTER ? good / all : null, count: answers.length, needed: MIN_CHAPTER }
}

export type Level = 'bine' | 'mediu' | 'slab' | 'insuficient'
export const level = (s: Score): Level =>
  s.value === null ? 'insuficient' : s.value >= 0.8 ? 'bine' : s.value >= 0.6 ? 'mediu' : 'slab'

/** Ce urmează: întâi cel mai slab capitol cu date, apoi primul capitol fără destule date. */
export function nextChapter(chapters: Chapter[], answers: Answer[], learned: Set<string>) {
  const scored = chapters.map(c => ({ c, s: chapterScore(answers.filter(a => a.chapter === c.id)) }))
  const weak = scored.filter(x => x.s.value !== null && x.s.value < 0.6).sort((a, b) => a.s.value! - b.s.value!)[0]
  if (weak) return { chapter: weak.c, reason: 'slab' as const }
  const unread = chapters.find(c => !learned.has(c.id))
  if (unread) return { chapter: unread, reason: 'neparcurs' as const }
  const thin = scored.find(x => x.s.value === null)
  if (thin) return { chapter: thin.c, reason: 'netestat' as const }
  const mid = scored.filter(x => x.s.value! < 0.8).sort((a, b) => a.s.value! - b.s.value!)[0]
  return mid ? { chapter: mid.c, reason: 'mediu' as const } : null
}

export function daily(answers: Answer[]) {
  const key = (ts: number) => { const d = new Date(ts); return new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime() }
  return [...Map.groupBy(answers, a => key(a.ts))]
    .map(([day, xs]) => ({ day, total: xs.length, correct: xs.filter(x => x.correct).length }))
    .sort((a, b) => a.day - b.day)
}
