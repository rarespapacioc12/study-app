import { z } from 'zod'

export const Difficulty = z.enum(['usor', 'mediu', 'greu'])
export const Kind = z.enum(['concept', 'aplicare', 'calcul', 'cod', 'greseala', 'comparatie', 'scenariu'])
export const Ref = z.strictObject({ source: z.string(), page: z.number().int().positive() })

export const Subject = z.strictObject({
  id: z.string().regex(/^[a-z]+$/),
  title: z.string(),
  short: z.string(),
  language: z.string(),
  runner: z.string(),
  order: z.number(),
  accent: z.string().regex(/^#[0-9a-f]{6}$/),
  sources: z.record(z.string(), z.strictObject({
    label: z.string(), unit: z.enum(['slide', 'pag.', 'fișier']), pages: z.number().int().positive(), title: z.string(),
    files: z.array(z.string()).optional(), // pentru programe: „pagina” n este al n-lea fișier
  })),
  chapters: z.array(z.strictObject({
    id: z.string().regex(/^\d\d$/),
    title: z.string(),
    courses: z.array(z.string()),
    labs: z.array(z.string()),
    prereq: z.array(z.string()),
    topics: z.array(z.strictObject({ id: z.string(), title: z.string() })).min(1),
  })),
})

export const Question = z.strictObject({
  id: z.string().regex(/^[a-z]+-c\d\d-\d{4}$/),
  subject: z.string(),
  chapter: z.string(),
  topic: z.string(),
  difficulty: Difficulty,
  kind: Kind,
  answerType: z.enum(['single', 'multiple']),
  prompt: z.string().min(8),
  options: z.array(z.strictObject({
    id: z.enum(['a', 'b', 'c', 'd']), text: z.string().min(1), correct: z.boolean(), explanation: z.string().min(12),
  })).length(4),
  refs: z.array(Ref).min(1),
  verification: z.strictObject({ blind: z.boolean(), executed: z.boolean() }),
})

/** Un fragment din code/; la aplicațiile cu mai multe fișiere, o listă. */
export const CodeRef = z.strictObject({ file: z.string(), region: z.string() })
export const codeRefs = (c?: z.infer<typeof CodeRef> | z.infer<typeof CodeRef>[]) => c ? [c].flat() : []

export const Exercise = z.strictObject({
  id: z.string().regex(/^[a-z]+-[a-z0-9]+-[a-z0-9]+$/),
  group: z.string(),
  chapter: z.string(),
  title: z.string(),
  extra: z.boolean().optional(),
  source: Ref,
  statement: z.string().min(8),
  concepts: z.array(z.string()).min(1),
  hints: z.array(z.string()).min(1),
  approach: z.string().min(8),
  steps: z.array(z.strictObject({ text: z.string(), why: z.string() })).min(1),
  code: z.union([CodeRef, z.array(CodeRef).min(1)]).optional(),
  result: z.string(),
  check: z.string(),
  status: z.enum(['verificat', 'neverificat']),
  reason: z.string().optional(),
})

export const MapEntry = z.strictObject({
  concept: z.string(), chapter: z.string(), course: Ref.optional(), lab: Ref, task: z.string(),
  exercises: z.array(z.string()), labOnly: z.boolean().optional(),
})
export const GlossaryEntry = z.strictObject({ term: z.string(), def: z.string(), chapter: z.string(), ref: Ref.optional(), code: z.string().optional() })
export const Issue = z.strictObject({
  ref: Ref, chapter: z.string(), problem: z.string(), fix: z.string(), confirmed: z.enum(['rulat', 'raționament']),
})

/** Verificare automată a unei întrebări: expresia (GHCi, Python, instrucțiuni C/C++/C# sau comenzi SQL*Plus) trebuie să dea exact rezultatul sau să fie respinsă. */
export const Check = z.strictObject({
  lang: z.enum(['python', 'cpp', 'c', 'sql']).optional(),
  decl: z.string().optional(), expr: z.string(), expect: z.string().optional(), error: z.string().optional(),
}).refine(c => (c.expect === undefined) !== (c.error === undefined), 'expect sau error')

export type Subject = z.infer<typeof Subject>
export type Chapter = Subject['chapters'][number]
export type Question = z.infer<typeof Question>
export type Exercise = z.infer<typeof Exercise>
export type MapEntry = z.infer<typeof MapEntry>
export type GlossaryEntry = z.infer<typeof GlossaryEntry>
export type Issue = z.infer<typeof Issue>
export type Ref = z.infer<typeof Ref>
export type Difficulty = z.infer<typeof Difficulty>
