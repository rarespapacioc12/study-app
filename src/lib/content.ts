import { useEffect, useState } from 'react'
import type { Exercise, GlossaryEntry, Issue, MapEntry, Question, Ref, Subject } from '../schema'

const subjectFiles = import.meta.glob<Subject>('../../content/*/subject.json', { eager: true, import: 'default' })
const guides = import.meta.glob<string>('../../content/*/guide/*.md', { query: '?raw', import: 'default' })
const questions = import.meta.glob<Question[]>('../../content/*/questions/*.json', { import: 'default' })
const exercises = import.meta.glob<Exercise[]>('../../content/*/exercises/*.json', { import: 'default' })
const code = import.meta.glob<string>('../../content/*/code/*', { query: '?raw', import: 'default' })
const extra = import.meta.glob<unknown>('../../content/*/{map,glossary,issues}.json', { import: 'default' })

export const subjects = Object.values(subjectFiles).sort((a, b) => a.order - b.order)
export const getSubject = (id?: string) => subjects.find(s => s.id === id)

const p = (s: string, rest: string) => `../../content/${s}/${rest}`
const under = <T,>(files: Record<string, () => Promise<T>>, prefix: string) =>
  Promise.all(Object.keys(files).filter(k => k.startsWith(prefix)).sort().map(k => files[k]()))

export const loadGuide = (s: string, ch: string) => guides[p(s, `guide/${ch}.md`)]?.() ?? Promise.reject(new Error('Capitolul nu există.'))
export const loadQuestions = async (s: string, chapters: string[] = []) => {
  const wanted = chapters.length ? chapters.map(c => questions[p(s, `questions/${c}.json`)]).filter(Boolean) : undefined
  return (wanted ? await Promise.all(wanted.map(f => f())) : await under(questions, p(s, 'questions/'))).flat()
}
export const loadExercises = async (s: string) => (await under(exercises, p(s, 'exercises/'))).flat()
export const loadCode = async (s: string, file: string, region: string) => extractRegion(await code[p(s, `code/${file}`)](), region)
export const loadMap = (s: string) => extra[p(s, 'map.json')]() as Promise<MapEntry[]>
export const loadGlossary = (s: string) => extra[p(s, 'glossary.json')]() as Promise<GlossaryEntry[]>
export const loadIssues = (s: string) => extra[p(s, 'issues.json')]() as Promise<Issue[]>

export function extractRegion(src: string, region: string) {
  const lines = src.split(/\r?\n/)
  const a = lines.findIndex(l => /^(--|\/\/|#) #region /.test(l.trim()) && l.trim().split(' #region ')[1] === region)
  const b = lines.findIndex((l, i) => i > a && /^(--|\/\/|#) #endregion$/.test(l.trim()))
  if (a < 0 || b < 0) throw new Error(`Lipsește regiunea ${region}`)
  return lines.slice(a + 1, b).join('\n').trim()
}

export const refLabel = (src: Subject['sources'][string], page: number) => `${src.label}, ${src.files?.[page - 1] ?? `${src.unit} ${page}`}`
export const refText = (s: Subject, r: Ref) => `[${refLabel(s.sources[r.source], r.page)}]`

export function useLoad<T>(load: () => Promise<T>, deps: unknown[]): { data?: T; error?: string } {
  const [state, set] = useState<{ data?: T; error?: string; key?: string }>({})
  const key = JSON.stringify(deps)
  useEffect(() => {
    let live = true
    load().then(data => live && set({ data, key }), e => live && set({ error: String(e.message ?? e), key }))
    return () => { live = false }
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key])
  return state.key === key ? state : {}
}
