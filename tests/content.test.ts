import { expect, it } from 'vitest'
import { checkSubject, similar, subjectIds } from '../scripts/content'

it.each(subjectIds())('conținutul materiei %s este valid', id => {
  const r = checkSubject(id)
  expect(r.errors).toEqual([])
  expect(r.questions.length + r.exercises.length).toBeGreaterThan(0)
})
it('detectează întrebările aproape identice', () => {
  const [q, r] = checkSubject('pf').questions
  expect(similar([q, { ...q, id: 'copie', prompt: q.prompt + ' Alege.' }, r]).map(x => x.b)).toEqual(['copie'])
})
