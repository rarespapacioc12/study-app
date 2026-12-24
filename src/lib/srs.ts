export interface Card { qid: string; subject: string; step: number; due: number }

export const INTERVALS = [1, 3, 7, 16, 35]
const DAY = 86_400_000

/** Noua stare a cardului după un răspuns; `null` înseamnă că întrebarea nu (mai) e în repetiție. */
export function review(card: Card | undefined, qid: string, subject: string, correct: boolean, now: number): Card | null {
  if (!correct) return { qid, subject, step: 0, due: now + INTERVALS[0] * DAY }
  if (!card) return null
  if (now < card.due) return card // un răspuns bun înainte de termen nu sare peste intervale
  const step = card.step + 1
  return step >= INTERVALS.length ? null : { ...card, step, due: now + INTERVALS[step] * DAY }
}
