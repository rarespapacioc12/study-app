// Verifică un lot nou de întrebări și, cu --scrie, îl adaugă în capitol.
//   npx tsx scripts/lot.ts pf 06 lot.json [--scrie]
// Format lot: [{ topic, difficulty, kind, prompt, options: [[text, corect, explicație] x4], refs: ["C04:17"], checks: [{ decl?, expr, expect | error }] }]
import { existsSync, readFileSync, writeFileSync } from 'node:fs'
import { z } from 'zod'
import { Check, Question, type Subject } from '../src/schema'
import { checkSubject, similar } from './content'
import { runChecks as gcc } from './gcc'
import { runChecks as ghc, type C } from './ghc'
import { runChecks as net } from './dotnet'
import { runChecks as python } from './python'
import { runChecks as oracle } from './oracle'

const [subject, chapter, file, flag] = process.argv.slice(2)
const Lot = z.array(z.strictObject({
  topic: z.string(), difficulty: z.string(), kind: z.string(), prompt: z.string(),
  options: z.array(z.tuple([z.string(), z.boolean(), z.string()])).length(4),
  refs: z.array(z.string().regex(/^[A-Z]+\d+:\d+$/)).min(1), checks: z.array(Check).optional(),
}))
const lot = Lot.parse(JSON.parse(readFileSync(file, 'utf8')))
const s: Subject = JSON.parse(readFileSync(`content/${subject}/subject.json`, 'utf8')), ch = s.chapters.find(c => c.id === chapter)!
const old = checkSubject(subject).questions
let next = Math.max(0, ...old.filter(q => q.chapter === chapter).map(q => +q.id.slice(-4)))
const problems: string[] = [], warn: string[] = [], checks: Record<string, C[]> = {}
const added = lot.flatMap((l, i) => {
  const id = `${subject}-c${chapter}-${String(++next).padStart(4, '0')}`, at = `#${i + 1} (${id})`, right = l.options.filter(o => o[1]).length
  const r = Question.safeParse({
    id, subject, chapter, topic: l.topic, difficulty: l.difficulty, kind: l.kind, answerType: right > 1 ? 'multiple' : 'single', prompt: l.prompt,
    options: l.options.map(([text, correct, explanation], k) => ({ id: 'abcd'[k], text, correct, explanation })),
    refs: l.refs.map(x => ({ source: x.split(':')[0], page: +x.split(':')[1] })), verification: { blind: false, executed: !!l.checks?.length },
  })
  if (!r.success) { r.error.issues.forEach(e => problems.push(`${at}: ${e.path.join('.')} ${e.message}`)); return [] }
  const q = r.data, all = [q.prompt, ...q.options.flatMap(o => [o.text, o.explanation])].join('\n')
  if (right < 1 || right > 3) problems.push(`${at}: ${right} răspunsuri corecte`)
  if (right > 1 && !/(select|alege|care).*(toate|mai multe)|toate .*(corecte|adevărate)/is.test(q.prompt)) warn.push(`${at}: are mai multe răspunsuri corecte; enunțul ar trebui să o spună`)
  if (!ch.topics.some(t => t.id === q.topic)) problems.push(`${at}: subiect necunoscut ${q.topic}`)
  if (new Set(q.options.map(o => o.text)).size !== 4) problems.push(`${at}: variante identice`)
  if (/\b(varianta|opțiunea|răspunsul)\s+[a-d1-4]\b/i.test(all)) problems.push(`${at}: trimite la literă, dar variantele se amestecă`)
  if (/[şţŞŢ]/.test(all)) problems.push(`${at}: diacritice cu sedilă`)
  if (q.options.some(o => /^(toate|niciuna|nici una)\b/i.test(o.text) && /mai sus|variante/i.test(o.text))) problems.push(`${at}: „toate/niciuna de mai sus”`)
  for (const x of q.refs) if (!s.sources[x.source] || x.page > s.sources[x.source].pages) problems.push(`${at}: referință inexistentă ${x.source}:${x.page}`)
  if (['cod', 'calcul'].includes(q.kind) && !q.verification.executed) problems.push(`${at}: ${q.kind} fără checks`)
  if (right === 1) {
    const len = q.options.find(o => o.correct)!.text.length, other = Math.max(...q.options.filter(o => !o.correct).map(o => o.text.length))
    if (len > other * 1.5 && len - other > 14) problems.push(`${at}: răspunsul corect e vizibil mai lung (${len} față de ${other})`)
  }
  if (l.checks) checks[id] = l.checks
  return [q]
})
const single = added.filter(q => q.answerType === 'single')
const longest = single.filter(q => { const c = q.options.find(o => o.correct)!; return q.options.every(o => o === c || o.text.length < c.text.length) }).length
if (longest > single.length * 0.35) problems.push(`răspunsul corect e cel mai lung la ${longest} din ${single.length} (maxim 35%)`)
const mine = new Set(added.map(q => q.id))
for (const x of similar([...old, ...added], 0.4)) if (mine.has(x.a) || mine.has(x.b)) warn.push(`asemănătoare: ${x.a} și ${x.b} (${x.score.toFixed(2)})`)
const run = s.language === 'haskell' ? ghc(checks, 2) : s.language === 'sql' ? oracle(checks) : s.language === 'csharp' ? net(checks) : s.language === 'python' ? python(checks, subject) : gcc(checks, subject)
problems.push(...run.problems)
const count = (d: string) => added.filter(q => q.difficulty === d).length
console.log(`${added.length} întrebări (${count('usor')} ușor, ${count('mediu')} mediu, ${count('greu')} greu), ${run.count} verificări rulate`)
warn.forEach(x => console.log('atenție ' + x)); problems.forEach(x => console.log('PROBLEMĂ ' + x))
if (flag === '--scrie' && !problems.length) {
  const f = `content/${subject}/questions/${chapter}.json`, k = `content/${subject}/checks/questions.json`
  const read = (p: string, d: unknown) => existsSync(p) ? JSON.parse(readFileSync(p, 'utf8')) : d
  writeFileSync(f, JSON.stringify([...read(f, []), ...added], null, 1) + '\n')
  writeFileSync(k, JSON.stringify({ ...read(k, {}), ...checks }, null, 1) + '\n')
  console.log(`adăugate în ${f}`)
}
console.log(problems.length ? `${problems.length} probleme` : 'lot în regulă')
process.exit(problems.length ? 1 : 0)
