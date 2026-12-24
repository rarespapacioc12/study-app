// A doua rezolvare, fără cheie.
//   npx tsx scripts/blind.ts export pf intrebari.json       întrebările nerezolvate încă, fără răspunsuri și explicații
//   npx tsx scripts/blind.ts check pf intrebari.json raspunsuri.json   compară și marchează ce coincide
// raspunsuri.json: { "<id>": ["A"] }, literele fiind cele din export.
import { readFileSync, writeFileSync } from 'node:fs'
import { shuffle } from '../src/lib/quiz'
import type { Question } from '../src/schema'
import { checkSubject } from './content'

const [mode, subject, file, answersFile] = process.argv.slice(2)
const { questions } = checkSubject(subject)
type Blind = { id: string; prompt: string; multiple: boolean; options: Record<string, string> }
if (mode === 'export') {
  const out: Blind[] = questions.filter(q => !q.verification.blind).map(q => ({
    id: q.id, prompt: q.prompt, multiple: q.answerType === 'multiple',
    options: Object.fromEntries(shuffle(q.options).map((o, i) => ['ABCD'[i], o.text])),
  }))
  writeFileSync(file, JSON.stringify(out, null, 1))
  console.log(`${out.length} întrebări exportate`)
} else {
  const blind: Blind[] = JSON.parse(readFileSync(file, 'utf8')), given: Record<string, string[]> = JSON.parse(readFileSync(answersFile, 'utf8'))
  const good = new Set<string>()
  for (const b of blind) {
    const q = questions.find(x => x.id === b.id)
    if (!q) continue
    const chosen = (given[b.id] ?? []).map(l => b.options[l]).sort(), key = q.options.filter(o => o.correct).map(o => o.text).sort()
    // enunțul sau variantele schimbate după export nu se marchează
    const same = q.prompt === b.prompt && q.options.every(o => Object.values(b.options).includes(o.text))
    if (same && JSON.stringify(chosen) === JSON.stringify(key)) good.add(q.id)
    else console.log(`DIFERENȚĂ ${q.id}${same ? '' : ' (modificată după export)'}\n  ales:  ${chosen.join(' | ')}\n  cheie: ${key.join(' | ')}`)
  }
  for (const ch of new Set(questions.map(q => q.chapter))) {
    const f = `content/${subject}/questions/${ch}.json`, qs: Question[] = JSON.parse(readFileSync(f, 'utf8'))
    qs.forEach(q => { if (good.has(q.id)) q.verification.blind = true })
    writeFileSync(f, JSON.stringify(qs, null, 1) + '\n')
  }
  console.log(`${good.size}/${blind.length} coincid`)
}
