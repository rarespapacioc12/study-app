// Citirea și verificarea conținutului; folosit de validate.ts și de teste.
import { existsSync, readFileSync, readdirSync } from 'node:fs'
import path from 'node:path'
import { z } from 'zod'
import { parseGantt, parseGraph, parsePlot, regionName } from '../src/lib/text'
import { Check, codeRefs, Exercise, GlossaryEntry, Issue, MapEntry, Question, Subject, type Ref } from '../src/schema'

const json = (f: string) => JSON.parse(readFileSync(f, 'utf8'))
export const subjectIds = () => readdirSync('content').filter(d => existsSync(path.join('content', d, 'subject.json')))

// Perechi de termeni vecini, cu tot cu cifre și operatori: „Ce valoare are” nu ajunge ca două întrebări să pară la fel.
const terms = (q: Question) => {
  const t = (q.prompt + ' ' + q.options.filter(o => o.correct).map(o => o.text).join(' '))
    .toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').match(/[\p{L}\p{N}_']+|[^\s\p{L}\p{N}_'`]+/gu) ?? []
  return new Set(t.slice(1).map((x, i) => t[i] + ' ' + x))
}
/** Perechi de întrebări prea asemănătoare (indice Jaccard pe enunț și răspuns). */
export function similar(qs: Question[], limit = 0.5) {
  const w = qs.map(terms), out: { a: string; b: string; score: number }[] = []
  for (let i = 0; i < qs.length; i++) for (let j = i + 1; j < qs.length; j++) {
    let common = 0
    for (const x of w[i]) if (w[j].has(x)) common++
    const score = common / (w[i].size + w[j].size - common)
    if (score >= limit) out.push({ a: qs[i].id, b: qs[j].id, score })
  }
  return out
}

export function checkSubject(id: string) {
  const dir = path.join('content', id), errors: string[] = [], warnings: string[] = []
  const read = <T,>(schema: z.ZodType<T>, file: string): T | undefined => {
    try {
      const r = schema.safeParse(json(path.join(dir, file)))
      if (r.success) return r.data
      r.error.issues.slice(0, 5).forEach(i => errors.push(`${file}: ${i.path.join('.')} ${i.message}`))
    } catch (e) { errors.push(`${file}: ${(e as Error).message}`) }
  }
  const list = (sub: string, ext: string) => existsSync(path.join(dir, sub)) ? readdirSync(path.join(dir, sub)).filter(f => f.endsWith(ext)).map(f => `${sub}/${f}`) : []

  const s = read(Subject, 'subject.json')
  if (!s) return { errors, warnings, questions: [] as Question[], exercises: [] as Exercise[] }
  const chapters = new Map(s.chapters.map(c => [c.id, c]))
  const ref = (where: string, r: Ref) => {
    const src = s.sources[r.source]
    if (!src) errors.push(`${where}: sursă necunoscută ${r.source}`)
    else if (r.page > src.pages) errors.push(`${where}: ${r.source} are ${src.pages} pagini, nu ${r.page}`)
  }
  const chapter = (where: string, c: string) => { if (!chapters.has(c)) errors.push(`${where}: capitol necunoscut ${c}`) }
  const graphs = (where: string, text: string) => { for (const m of text.matchAll(/```(graf|gantt|grafic)\n([\s\S]*?)```/g)) try { ({ graf: parseGraph, gantt: parseGantt, grafic: parsePlot })[m[1]]!(m[2]) } catch (e) { errors.push(`${where}: ${(e as Error).message}`) } }
  for (const [k, x] of Object.entries(s.sources)) if (x.files && x.files.length !== x.pages) errors.push(`subject.json ${k}: ${x.files.length} fișiere, dar ${x.pages} pagini`)
  const unique = (what: string, ids: string[]) => ids.filter((x, i) => ids.indexOf(x) !== i).forEach(x => errors.push(`${what}: ${x} apare de două ori`))

  for (const c of s.chapters) {
    c.prereq.forEach(p => chapter(`subject.json ${c.id}`, p))
    ;[...c.courses, ...c.labs].forEach(x => { if (!s.sources[x]) errors.push(`subject.json ${c.id}: sursă necunoscută ${x}`) })
  }

  const exercises = list('exercises', '.json').flatMap(f => read(z.array(Exercise), f) ?? [])
  unique('exerciții', exercises.map(e => e.id))
  for (const e of exercises) {
    if (!e.id.startsWith(`${id}-${e.group}-`)) errors.push(`${e.id}: grupul ${e.group} nu corespunde`)
    graphs(e.id, JSON.stringify(e).replaceAll('\\n', '\n')); ref(e.id, e.source); chapter(e.id, e.chapter); e.concepts.forEach(c => chapter(e.id, c))
    if (e.status === 'neverificat' && !e.reason) errors.push(`${e.id}: lipsește motivul pentru „neverificat”`)
    if (e.status === 'verificat' && !e.code) errors.push(`${e.id}: verificat, dar fără cod`)
    for (const c of codeRefs(e.code)) {
      // aceleași extensii ca în import.meta.glob din src/lib/content.ts
      if (c.file.includes('/') && !/\.(cs|cshtml|css|js|json|sql)$/.test(c.file)) errors.push(`${e.id}: aplicația nu încarcă ${c.file}`)
      const f = path.join(dir, 'code', c.file)
      if (!existsSync(f) || !readFileSync(f, 'utf8').split(/\r?\n/).some(l => regionName(l) === c.region)) errors.push(`${e.id}: lipsește ${c.file}#${c.region}`)
    }
  }
  const exIds = new Set(exercises.map(e => e.id))

  const questions = list('questions', '.json').flatMap(f => {
    const qs = read(z.array(Question), f) ?? []
    qs.forEach(q => { if (f !== `questions/${q.chapter}.json`) errors.push(`${q.id}: este în ${f}`) })
    return qs
  })
  unique('întrebări', questions.map(q => q.id))
  unique('enunțuri', questions.map(q => q.prompt))
  for (const q of questions) {
    if (q.id.slice(0, -5) !== `${id}-c${q.chapter}` || q.subject !== id) errors.push(`${q.id}: id, materie și capitol diferite`)
    if (!chapters.get(q.chapter)?.topics.some(t => t.id === q.topic)) errors.push(`${q.id}: subiect necunoscut ${q.chapter}/${q.topic}`)
    graphs(q.id, [q.prompt, ...q.options.flatMap(o => [o.text, o.explanation])].join('\n')); q.refs.forEach(r => ref(q.id, r))
    const right = q.options.filter(o => o.correct).length
    if (q.answerType === 'single' ? right !== 1 : right < 2 || right > 3) errors.push(`${q.id}: ${right} răspunsuri corecte la tipul ${q.answerType}`)
    if (new Set(q.options.map(o => o.text)).size !== 4) errors.push(`${q.id}: variante identice`)
    if (q.options.some(o => /^(toate|niciuna|nici una)\b/i.test(o.text) && /mai sus|variante/i.test(o.text))) errors.push(`${q.id}: „toate/niciuna de mai sus”`)
    if (!q.verification.blind) warnings.push(`${q.id}: fără a doua rezolvare`)
    if (q.answerType === 'single') {
      const len = q.options.find(o => o.correct)!.text.length, next = Math.max(...q.options.filter(o => !o.correct).map(o => o.text.length))
      if (len > next * 1.5 && len - next > 14) warnings.push(`${q.id}: răspunsul corect iese în evidență prin lungime (${len} față de ${next})`)
    }
  }
  const single = questions.filter(q => q.answerType === 'single')
  if (single.length >= 50) {
    const longest = single.filter(q => { const c = q.options.find(o => o.correct)!; return q.options.every(o => o === c || o.text.length < c.text.length) }).length / single.length
    if (longest > 0.4) warnings.push(`răspunsul corect este cel mai lung la ${Math.round(longest * 100)}% din întrebări (țintă: cel mult 40%)`)
    const goal = { usor: 0.3, mediu: 0.5, greu: 0.2 } as const
    for (const [d, g] of Object.entries(goal)) {
      const part = questions.filter(q => q.difficulty === d).length / questions.length
      if (Math.abs(part - g) > 0.05) warnings.push(`dificultatea ${d}: ${Math.round(part * 100)}% (țintă ${g * 100}%)`)
    }
  }
  similar(questions).forEach(x => warnings.push(`asemănătoare: ${x.a} și ${x.b} (${x.score.toFixed(2)})`))

  for (const c of s.chapters) {
    const f = path.join(dir, 'guide', `${c.id}.md`)
    if (!existsSync(f)) { errors.push(`lipsește guide/${c.id}.md`); continue }
    const text = readFileSync(f, 'utf8')
    graphs(`guide/${c.id}.md`, text)
    for (const m of text.matchAll(/\[([A-Z]+\d+):(\d+)\]/g)) ref(`guide/${c.id}.md`, { source: m[1], page: +m[2] })
    for (const m of text.matchAll(/\]\(#\/([a-z]+)\/(ghid|exercitii)\/([a-z0-9-]+)\)/g))
      if (m[1] !== id || (m[2] === 'ghid' ? !chapters.has(m[3]) : !exIds.has(m[3]))) errors.push(`guide/${c.id}.md: link greșit ${m[0]}`)
    for (const h of ['## Ce vei ști', '## Capcane', '## Legătura cu laboratorul', '## Rezumat', '## Autoverificare'])
      if (!text.includes(h)) errors.push(`guide/${c.id}.md: lipsește „${h}”`)
    const n = (text.match(/^Q: /gm) ?? []).length
    if (n < 3 || n > 5) errors.push(`guide/${c.id}.md: ${n} întrebări de autoverificare`)
  }

  for (const m of read(z.array(MapEntry), 'map.json') ?? []) {
    const w = `map.json „${m.concept}”`
    chapter(w, m.chapter); ref(w, m.lab); if (m.course) ref(w, m.course)
    if (!m.course && !m.labOnly) errors.push(`${w}: fără curs și nemarcat „doar în laborator”`)
    m.exercises.forEach(x => { if (!exIds.has(x)) errors.push(`${w}: exercițiu necunoscut ${x}`) })
  }
  for (const g of read(z.array(GlossaryEntry), 'glossary.json') ?? []) { chapter(`glosar ${g.term}`, g.chapter); if (g.ref) ref(`glosar ${g.term}`, g.ref) }
  for (const i of read(z.array(Issue), 'issues.json') ?? []) { chapter('issues.json', i.chapter); ref('issues.json', i.ref) }

  const qIds = new Set(questions.map(q => q.id)), checked = new Set<string>()
  for (const f of list('checks', '.json')) for (const k of Object.keys(read(z.record(z.string(), z.array(Check).min(1)), f) ?? {})) {
    checked.add(k)
    if (f === 'checks/questions.json' && !qIds.has(k)) errors.push(`${f}: întrebare necunoscută ${k}`)
  }
  questions.filter(q => q.verification.executed && !checked.has(q.id)).forEach(q => errors.push(`${q.id}: marcată „executed”, dar fără verificare`))
  questions.filter(q => ['cod', 'calcul'].includes(q.kind) && !q.verification.executed).forEach(q => errors.push(`${q.id}: întrebare de cod sau calcul neverificată prin rulare`))
  return { errors, warnings, questions, exercises }
}
