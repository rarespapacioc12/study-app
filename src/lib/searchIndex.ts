import { loadExercises, loadGlossary, loadGuide, subjects } from './content'
import { slug, type Doc } from './text'

const plain = (s: string) => s.replace(/```\w*|[`*#>|]|\[[A-Z]+\d+:\d+\]|\]\(#[^)]*\)|^[QA]: /gm, '').replace(/\[/g, '').replace(/\s+/g, ' ')
let cache: Promise<Doc[]> | undefined
export const searchIndex = () => cache ??= build().catch(e => { cache = undefined; throw e })
async function build(): Promise<Doc[]> {
  const all = await Promise.all(subjects.map(async s => {
    const [ex, gl, guide] = await Promise.all([loadExercises(s.id), loadGlossary(s.id), Promise.all(s.chapters.map(c => loadGuide(s.id, c.id)))])
    return [
      ...guide.flatMap((g, i) => g.split(/^## /m).slice(1).map(sec => {
        const [t, ...rest] = sec.split('\n'), c = s.chapters[i], title = t.replace(/`/g, '')
        return { title: `${c.title}: ${title}`, where: `${s.short} · ghid`, to: `/${s.id}/ghid/${c.id}?s=${slug(title)}`, text: plain(rest.join('\n')) }
      })),
      ...ex.map(e => ({ title: e.title, where: `${s.short} · exercițiu, ${s.sources[e.source.source].label}`, to: `/${s.id}/exercitii/${e.id}`, text: plain(e.statement) })),
      ...gl.map(g => ({ title: plain(g.term), where: `${s.short} · glosar`, to: `/${s.id}/ghid/${g.chapter}`, text: plain(g.def + ' ' + (g.code ?? '')) })),
    ]
  }))
  return all.flat()
}
