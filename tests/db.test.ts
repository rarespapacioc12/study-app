import 'fake-indexeddb/auto'
import { beforeEach, expect, it } from 'vitest'
import { exportAll, getAnswers, getCards, getMarks, importAll, parseBackup, resetAll, saveAnswer, toggleMark } from '../src/lib/db'

const a = (qid: string, correct: boolean, ts = 1) => ({ qid, subject: 'pf', chapter: '01', topic: 't', difficulty: 'usor' as const, correct, ts })
beforeEach(resetAll)

it('salvează răspunsuri și programează greșelile', async () => {
  await saveAnswer(a('q1', false)); await saveAnswer(a('q2', true))
  expect((await getAnswers('pf')).map(x => x.qid)).toEqual(['q1', 'q2'])
  expect((await getCards('pf')).map(x => x.qid)).toEqual(['q1'])
  expect(await getAnswers('so')).toEqual([])
})
it('exportul și importul refac exact progresul', async () => {
  await saveAnswer(a('q1', false)); await toggleMark('learned:pf/01', true)
  const text = JSON.stringify(await exportAll())
  await resetAll()
  expect(await getAnswers('pf')).toEqual([]); expect((await getMarks()).size).toBe(0)
  await importAll(parseBackup(text)); await importAll(parseBackup(text))
  expect((await getAnswers('pf')).length).toBe(1)
  expect((await getCards('pf')).length).toBe(1)
  expect(await getMarks()).toEqual(new Set(['learned:pf/01']))
})
it('un backup greșit este respins', () => {
  expect(() => parseBackup('nu e json')).toThrow('JSON')
  expect(() => parseBackup('{}')).toThrow('nu este un backup')
  expect(() => parseBackup('null')).toThrow('nu este un backup')
  expect(() => parseBackup(JSON.stringify({ app: 'study-app', version: 1, answers: [{ qid: 1 }], cards: [], marks: [] }))).toThrow('lipsă')
})
it('marcajele se pot pune și scoate', async () => {
  await toggleMark('x', true); await toggleMark('x', true); expect((await getMarks()).size).toBe(1)
  await toggleMark('x', false); expect((await getMarks()).size).toBe(0)
})
