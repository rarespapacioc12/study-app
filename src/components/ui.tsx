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
export const Page = ({ title, children }: { title: string; children: ReactNode }) => {
  useEffect(() => { document.title = `${title} · Învățare FMI` }, [title])
  return <div className="wrap"><h1>{title}</h1>{children}</div>
}
export const DIFF = { usor: 'ușor', mediu: 'mediu', greu: 'greu' } as const
