import type { ReactNode } from 'react'
import { useCallback, useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'
import { getSubject, subjects } from '../lib/content'
import { getAnswers, getCards, getMarks, toggleMark } from '../lib/db'
import { level, type Answer, type Score } from '../lib/score'
import type { Card } from '../lib/srs'

export function useSubject() {
  return getSubject(useParams().s) ?? subjects[0]
}

export function useProgress(subject: string) {
  const [p, set] = useState<{ answers: Answer[]; cards: Card[]; marks: Set<string> }>()
  const [error, setError] = useState<string>()
  const reload = useCallback(async () => {
    try {
      const [answers, cards, marks] = await Promise.all([getAnswers(subject), getCards(subject), getMarks()])
      set({ answers, cards, marks })
    } catch (e) { setError(`Progresul nu poate fi citit: ${(e as Error).message}`) }
  }, [subject])
  useEffect(() => { void reload() }, [reload])
  const mark = async (key: string, on: boolean) => { await toggleMark(key, on); await reload() }
  return { ...p, error, reload, mark }
}

const LEVEL = { bine: ['✓', 'Stăpânit'], mediu: ['●', 'De consolidat'], slab: ['!', 'De repetat'], insuficient: ['', 'Date insuficiente'] } as const
export function Status({ score }: { score: Score }) {
  const l = level(score), [icon, text] = LEVEL[l]
  return <span className={'status ' + l}>{icon && <i aria-hidden>{icon}</i>}{text}{l === 'insuficient' && ` (${score.count}/${score.needed})`}</span>
}
export const Bar = ({ value }: { value: number }) => <div className="bar" aria-hidden><i style={{ width: `${Math.round(value * 100)}%` }} /></div>
export const pct = (x: number | null) => x === null ? '–' : `${Math.round(x * 100)}%`
export const Loading = ({ error }: { error?: string }) => <p role="status" className="muted">{error ?? 'Se încarcă…'}</p>
export function Ring({ value, label, children }: { value: number; label: string; children: ReactNode }) {
  const C = 2 * Math.PI * 44
  return <div className="ring" role="img" aria-label={label}><svg viewBox="0 0 100 100" aria-hidden><circle cx="50" cy="50" r="44" />{value > 0 && <circle className="on" cx="50" cy="50" r="44" strokeDasharray={`${C * Math.min(1, value)} ${C}`} />}</svg><div aria-hidden>{children}</div></div>
}
export const Page = ({ title, children, wide }: { title: string; children: ReactNode; wide?: boolean }) => {
  useEffect(() => { document.title = `${title} · Învățare FMI` }, [title])
  return <div className={wide ? 'wrap wide' : 'wrap'}><h1>{title}</h1>{children}</div>
}
export const DIFF = { usor: 'ușor', mediu: 'mediu', greu: 'greu' } as const
