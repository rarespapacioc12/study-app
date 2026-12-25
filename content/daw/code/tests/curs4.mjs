export default async ({ w, ok, egal }) => {
  // CRUD
  ok('ViewBag', (await w.get('/Students/Index')).html.includes('<h2>Lista studenților</h2>\r\n<p>Număr de studenți: 25</p>'.replace('\r', '')) || (await w.get('/Students/Index')).text.includes('Lista studenților Număr de studenți: 25'))
  const n = await w.post('/students/new', { Name: 'Ana' }, '/students/new')
  egal('New: Redirect', [n.status, n.la], [302, '/students/show/26'])
  ok('pagina de după redirect', (await w.get(n.la)).text.includes('Studentul 26'))
  egal('Edit: RedirectToRoute', (await w.post('/students/edit/7', { Name: 'Ana' }, '/students/edit/7')).la, '/students/show/7')
  egal('Delete: RedirectToRoute', (await w.post('/students/delete/7')).la, '/students/index')
  egal('Delete cu GET', (await w.get('/students/delete/7')).status, 404)

  // tipuri de răspuns
  const R = '/Raspunsuri/', tip = r => r.antete.get('content-type')
  const t = await w.get(R + 'Text'), c = await w.get(R + 'ContentExample')
  egal('string și Content()', [t.html, tip(t), c.html, tip(c)], ['Răspuns de tip string', 'text/plain; charset=utf-8', 'Răspuns folosind Content()', 'text/plain; charset=utf-8'])
  const j = await w.get(R + 'JsonExample')
  egal('Json()', [j.html, tip(j)], ['{"id":1,"name":"Ana"}', 'application/json; charset=utf-8'])
  const g = await w.get(R + 'Gol')
  egal('EmptyResult', [g.status, g.html], [200, ''])
  egal('PartialView', (await w.get(R + 'Fragment')).html.trim(), '<p>Fragment fără layout</p>')
  const d = await w.get(R + 'Download')
  egal('Download', [d.status, d.html.trim(), tip(d), d.antete.get('content-disposition')], [200, 'Fișier de test', 'application/octet-stream', "attachment; filename=myfile.txt; filename*=UTF-8''myfile.txt"])

  // redirecționări
  for (const [a, s, la] of [['LaUrl', 302, '/Home/Index'], ['LaRuta', 302, '/students/show/5'], ['LaValori', 302, '/Home/Privacy'], ['LaActiune', 302, '/Raspunsuri/Text'], ['LaAltController', 302, '/Students/Edit/5'], ['Permanent', 301, '/Home/Index']]) {
    const r = await w.get(R + a); egal(a, [r.status, r.la], [s, la])
  }
  // coduri de stare
  for (const [a, s] of [['BadRequestExample', 400], ['UnauthorizedExample', 401], ['ForbiddenExample', 403], ['NotFoundExample', 404]]) egal(a, (await w.get(R + a)).status, s)

  // selectori
  egal('ActionName', [(await w.get(R + 'afisare')).html, (await w.get(R + 'Lista')).status], ['raspunsuri/afisare', 404])
  egal('NonAction', (await w.get(R + 'Ajutor')).status, 404)
  egal('AcceptVerbs', [(await w.get(R + 'Verb')).html, (await w.post(R + 'Verb')).html, (await w.cere('PUT', R + 'Verb')).status], ['Verbul cererii: GET', 'Verbul cererii: POST', 405])
  const e = await w.get(R + 'Eroare')
  egal('View("Error") din Shared, fără model', [e.status, e.text.includes('NullReferenceException')], [500, true])
}
