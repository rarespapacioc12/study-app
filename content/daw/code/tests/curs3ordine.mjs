export default async ({ w, ok, egal }) => {
  ok('/ deschide Home', (await w.get('/')).text.includes('Welcome'))
  for (const [u, t] of [['/Students/Index', 'Hello  '], ['/Students/Index/ana', 'Hello  '], ['/Students/Index/ana/3', 'Hello ana id = 3']]) egal(u, (await w.get(u)).html, t)
}
