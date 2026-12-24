import { openDB, type DBSchema, type IDBPDatabase } from 'idb'
import type { Answer } from './score'
import { review, type Card } from './srs'

interface Schema extends DBSchema {
  answers: { key: number; value: Answer; indexes: { subject: string } }
  cards: { key: string; value: Card; indexes: { subject: string } }
  marks: { key: string; value: { key: string; ts: number } }
}
export interface Backup {
  app: 'study-app'; version: 1; exported: string
  answers: Answer[]; cards: Card[]; marks: { key: string; ts: number }[]
}

let conn: Promise<IDBPDatabase<Schema>> | undefined
const db = () => conn ??= openDB<Schema>('study-app', 1, {
  upgrade(d) {
    d.createObjectStore('answers', { keyPath: 'id', autoIncrement: true }).createIndex('subject', 'subject')
    d.createObjectStore('cards', { keyPath: 'qid' }).createIndex('subject', 'subject')
    d.createObjectStore('marks', { keyPath: 'key' })
  },
})

export async function saveAnswer(a: Omit<Answer, 'id'>) {
  const tx = (await db()).transaction(['answers', 'cards'], 'readwrite')
  const cards = tx.objectStore('cards')
  const old = await cards.get(a.qid)
  const next = review(old, a.qid, a.subject, a.correct, a.ts)
  await tx.objectStore('answers').add(a as Answer)
  if (next) await cards.put(next); else if (old) await cards.delete(a.qid)
  await tx.done
}
export const getAnswers = async (s: string) => (await db()).getAllFromIndex('answers', 'subject', s)
export const getCards = async (s: string) => (await db()).getAllFromIndex('cards', 'subject', s)
export const getMarks = async () => new Set(await (await db()).getAllKeys('marks'))
export async function toggleMark(key: string, on: boolean) {
  const d = await db()
  if (on) await d.put('marks', { key, ts: Date.now() }); else await d.delete('marks', key)
}

export async function exportAll(): Promise<Backup> {
  const d = await db()
  const [answers, cards, marks] = await Promise.all([d.getAll('answers'), d.getAll('cards'), d.getAll('marks')])
  return { app: 'study-app', version: 1, exported: new Date().toISOString(), answers, cards, marks }
}

const str = (x: unknown) => typeof x === 'string' && x !== ''
const num = (x: unknown) => typeof x === 'number' && Number.isFinite(x)
export function parseBackup(text: string): Backup {
  let b: Backup
  try { b = JSON.parse(text) } catch { throw new Error('Fișierul nu este JSON valid.') }
  if (b?.app !== 'study-app' || b.version !== 1) throw new Error('Fișierul nu este un backup al acestei aplicații.')
  const ok = Array.isArray(b.answers) && Array.isArray(b.cards) && Array.isArray(b.marks)
    && b.answers.every(a => str(a.qid) && str(a.subject) && str(a.chapter) && str(a.topic) && ['usor', 'mediu', 'greu'].includes(a.difficulty) && typeof a.correct === 'boolean' && num(a.ts))
    && b.cards.every(c => str(c.qid) && str(c.subject) && num(c.step) && num(c.due))
    && b.marks.every(m => str(m.key) && num(m.ts))
  if (!ok) throw new Error('Backup-ul are date lipsă sau greșite. Nu am schimbat nimic.')
  return b
}

/** Înlocuiește tot progresul, într-o singură tranzacție: ori reușește complet, ori nu schimbă nimic. */
export async function importAll(b: Backup) {
  const tx = (await db()).transaction(['answers', 'cards', 'marks'], 'readwrite')
  const [a, c, m] = [tx.objectStore('answers'), tx.objectStore('cards'), tx.objectStore('marks')]
  await Promise.all([a.clear(), c.clear(), m.clear(),
    ...b.answers.map(({ id: _id, ...x }) => a.add(x as Answer)), ...b.cards.map(x => c.put(x)), ...b.marks.map(x => m.put(x)), tx.done])
}
export const resetAll = () => importAll({ app: 'study-app', version: 1, exported: '', answers: [], cards: [], marks: [] })
