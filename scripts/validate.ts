import { checkSubject, subjectIds } from './content'

let bad = 0
for (const id of subjectIds()) {
  const r = checkSubject(id)
  bad += r.errors.length
  r.errors.forEach(e => console.log(`EROARE ${id}: ${e}`))
  r.warnings.forEach(e => console.log(`atenție ${id}: ${e}`))
  console.log(`${id}: ${r.questions.length} întrebări, ${r.exercises.length} exerciții, ${r.errors.length} erori, ${r.warnings.length} avertismente`)
}
process.exit(bad ? 1 : 0)
