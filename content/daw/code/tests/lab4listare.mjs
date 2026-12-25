export default async ({ w, ok, egal }) => {
  for (const u of ['/', '/Events', '/Events/listare']) ok(u + ' afișează lista', (await w.get(u)).text.includes('Lista evenimentelor'))
  egal('vechiul URL', (await w.get('/Events/Index')).status, 404)
  ok('linkul din Show duce la noul URL', (await w.get('/Events/Show/3')).html.includes('href="/Events/listare"'))
  const d = await w.post('/Events/Delete/2')
  egal('redirecționarea după ștergere', [d.status, d.la], [302, '/'])
  egal('/Home are nevoie de acțiune', [(await w.get('/Home')).status, (await w.get('/Home/Index')).status], [404, 200])
}
