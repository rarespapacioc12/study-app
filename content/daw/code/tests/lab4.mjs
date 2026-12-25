export default async ({ w, ok, egal }) => {
  const l = await w.get('/')
  ok('ruta default deschide lista', l.status === 200 && l.text.includes('Lista evenimentelor'), l.text)
  egal('cinci evenimente, cu linkuri de afișare și editare', [l.html.match(/href="\/Events\/Show\/\d"/g)?.length, l.html.match(/href="\/Events\/Edit\/\d"/g)?.length], [5, 5])
  ok('data este formatată', l.text.includes('14.11.2026 10:00, Facultatea'), l.text)
  ok('linkul de adăugare', l.html.includes('href="/Events/New"'))
  ok('pagina Home rămâne la /Home', (await w.get('/Home')).text.includes('Welcome'))
  egal('GetEvents nu este acțiune', (await w.get('/Events/GetEvents')).status, 404)

  for (const u of ['/Events/Show/3', '/evenimente/show/3']) { const r = await w.get(u); ok(u, r.status === 200 && r.text.includes('Concert de toamnă') && r.text.includes('Locația: Arenele Romane') && r.html.includes('action="/Events/Delete/3"'), r.text) }
  const n = await w.get('/evenimente/show/99')
  egal('eveniment inexistent', [n.status, n.text.includes('Mesaj de eroare: Evenimentul căutat nu poate fi găsit! Id căutat: 99.')], [404, true])
  const f = await w.get('/Events/Show')
  egal('fără id', [f.status, f.text.includes('Nu a fost specificat id-ul evenimentului.')], [200, true])
  egal('id care nu este număr', [(await w.get('/Events/Show/abc')).text.includes('Nu a fost specificat id-ul')], [true])

  ok('formularul New', (await w.get('/Events/New')).html.includes('<form method="post" action="/Events/New">'))
  const p = await w.post('/Events/New', { Title: 'Târg de carte', Date: '2026-12-01T10:00', Location: 'Romexpo' })
  egal('New prin POST', [p.status, p.text.includes('Evenimentul a fost adăugat cu succes! Titlul primit: Târg de carte')], [200, true])
  ok('evenimentul nou nu s-a păstrat', !(await w.get('/')).text.includes('Târg de carte'))

  const e = await w.get('/Events/Edit/1')
  ok('formularul Edit este completat', e.html.includes('action="/Events/Edit/1"') && e.html.includes('value="Romexpo"') && e.html.includes('value="2026-10-21T09:00"'), e.html)
  egal('Edit inexistent', (await w.get('/Events/Edit/99')).status, 404)
  const q = await w.post('/Events/Edit/1', { Title: 'Tech Week' })
  ok('Edit prin POST primește id-ul din rută', q.text.includes('Id primit: 1, titlul nou: Tech Week'), q.text)

  const d = await w.post('/Events/Delete/2')
  egal('Delete redirecționează la listă', [d.status, d.la], [302, '/'])
  egal('Delete cu GET', (await w.get('/Events/Delete/2')).status, 404)
}
