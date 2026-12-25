export default async ({ w, ok, egal, sql }) => {
  egal('mesaj la adăugarea categoriei', [(await w.post('/Categories/New', { CategoryName: 'Concert' }, '/Categories/New')).la, (await w.get('/Categories')).text.includes('Categoria a fost adăugată')], ['/Categories', true])
  await w.post('/Categories/New', { CategoryName: 'Atelier' }, '/Categories/New')

  // New (GET): formularul scris cu Tag Helpers
  const f = await w.get('/Events/New')
  ok('formularul: acțiune, token, câmpuri', /<form method="post" action="\/Events\/New">/.test(f.html) && f.html.includes('__RequestVerificationToken'), f.html)
  ok('data are tipul datetime-local și pornește goală', /<input class="form-control" value="" type="datetime-local"[^>]*name="Date"/.test(f.html), f.html)
  ok('categoriile, în ordine alfabetică, după opțiunea goală', /<option value="">Selectați categoria<\/option>\s*<option value="2">Atelier<\/option>\s*<option value="1">Concert<\/option>/.test(f.html), f.html)

  // New (POST) și TempData
  const ev = { Title: 'Hackathon FMI', Description: 'Concurs', Date: '2030-11-14T10:00', Location: 'FMI', CategoryId: '2' }
  egal('adăugare', (await w.post('/Events/New', ev, '/Events/New')).la, '/Events')
  ok('mesajul apare o singură dată', (await w.get('/Events')).text.includes('Evenimentul a fost adăugat') && !(await w.get('/Events')).text.includes('Evenimentul a fost adăugat'))
  const l = await w.get('/Events/Index')
  ok('linkul generat cu Tag Helpers', l.html.includes('<a class="btn btn-success" href="/Events/Show/1">Afișare eveniment</a>'), l.html)

  // ramura catch: fără categorie, cheia externă 0 nu există
  const gresit = await w.post('/Events/New', { ...ev, Title: 'Fără categorie', CategoryId: '' }, '/Events/New')
  ok('la eroare formularul se afișează din nou, cu datele și categoriile', gresit.status === 200 && gresit.html.includes('value="Fără categorie"') | gresit.html.includes('value="F&#x103;r&#x103; categorie"') && gresit.html.includes('>Atelier</option>'), gresit.html)
  egal('evenimentul greșit nu s-a salvat', sql('SELECT COUNT(*) FROM Events'), ['1'])

  // Edit
  const e = await w.get('/Events/Edit/1')
  ok('câmpurile și categoria curentă sunt completate', e.html.includes('action="/Events/Edit/1"') && e.html.includes('value="2030-11-14T10:00') && /<option selected="selected" value="2">Atelier/.test(e.html), e.html)
  egal('editare', (await w.post('/Events/Edit/1', { ...ev, Title: 'Hackathon', CategoryId: '1' }, '/Events/Edit/1')).la, '/Events')
  ok('mesajul de la editare', (await w.get('/Events')).text.includes('Evenimentul a fost modificat'))
  egal('în bază', sql('SELECT Title, CategoryId FROM Events'), ['Hackathon|1'])

  // recenzii
  egal('recenzie', (await w.post('/Reviews/New', { Content: 'Bun' }, '/Events/Show/1')).la, '/Events/Show/1')
  ok('recenzia apare', (await w.get('/Events/Show/1')).text.includes('Bun'))
  egal('editare recenzie', (await w.post('/Reviews/Edit/1', { Content: 'Foarte bun' }, '/Reviews/Edit/1')).la, '/Events/Show/1')
  egal('în bază', sql('SELECT Content, EventId FROM Reviews'), ['Foarte bun|1'])

  egal('eveniment inexistent', (await w.get('/Events/Show/99')).status, 404)
  egal('GetAllCategories nu e acțiune', (await w.get('/Events/GetAllCategories')).status, 404)
  egal('Delete nu răspunde la GET', (await w.get('/Events/Delete/1')).status, 404)
  egal('ștergere', (await w.post('/Events/Delete/1', {}, '/Events/Show/1')).la, '/Events')
  ok('mesajul de la ștergere', (await w.get('/Events')).text.includes('Evenimentul a fost șters'))
  egal('recenziile s-au șters în cascadă', sql('SELECT COUNT(*) FROM Reviews'), ['0'])

  // recenzia fără câmpul ascuns EventId nu se salvează (cheia externă 0)
  await w.post('/Events/New', ev, '/Events/New')
  const id = sql('SELECT MAX(Id) FROM Events')[0]
  egal('recenzie fără EventId', [(await w.post('/Reviews/New', { Content: 'x' })).la, sql('SELECT COUNT(*) FROM Reviews')], ['/Events/Show/0', ['0']])
  await w.post('/Reviews/New', { Content: 'Bun' }, `/Events/Show/${id}`)
  const rid = sql('SELECT MAX(Id) FROM Reviews')[0]
  egal('data recenziei este pusă pe server', sql('SELECT CASE WHEN ABS(DATEDIFF(day, Date, GETDATE())) <= 1 THEN 1 ELSE 0 END FROM Reviews'), ['1'])
  const er = await w.post(`/Reviews/Edit/${rid}`, { Content: '' }, `/Reviews/Edit/${rid}`)
  ok('recenzie golită: din nou formularul, cu linkul către eveniment', er.status === 200 && er.html.includes(`href="/Events/Show/${id}">Înapoi`), er.html)
  egal('ștergere recenzie', [(await w.post(`/Reviews/Delete/${rid}`, {}, `/Events/Show/${id}`)).la, sql('SELECT COUNT(*) FROM Reviews')], [`/Events/Show/${id}`, ['0']])

  // eroare la New: textul scris rămâne, dar value="" golește data
  const er2 = await w.post('/Events/New', { ...ev, CategoryId: '' }, '/Events/New')
  ok('la New, data se pierde la reafișare', er2.html.includes('value="Hackathon FMI"') && /value="" type="datetime-local"/.test(er2.html), er2.html)
  const er3 = await w.post(`/Events/Edit/${id}`, { ...ev, Title: '' }, `/Events/Edit/${id}`)
  ok('la Edit, data rămâne', er3.status === 200 && er3.html.includes('value="2030-11-14T10:00"'), er3.html)

  // categorii
  const ce = await w.get('/Categories/Edit/2')
  ok('Edit categorie: numele actual', ce.html.includes('value="Atelier"') && ce.html.includes('action="/Categories/Edit/2"'), ce.html)
  egal('editare categorie', [(await w.post('/Categories/Edit/2', { CategoryName: 'Workshop' }, '/Categories/Edit/2')).la, (await w.get('/Categories')).text.includes('Categoria a fost modificată'), sql('SELECT CategoryName FROM Categories WHERE Id = 2')], ['/Categories', true, ['Workshop']])
  const cg = await w.post('/Categories/New', { CategoryName: '' }, '/Categories/New')
  ok('nume gol: din nou formularul', cg.status === 200 && cg.text.includes('Adăugare categorie') && sql('SELECT COUNT(*) FROM Categories')[0] === '2', cg.text)
  egal('ștergere categorie', [(await w.post('/Categories/Delete/2', {}, '/Categories/Show/2')).la, (await w.get('/Categories')).text.includes('Categoria a fost ștearsă')], ['/Categories', true])
  egal('evenimentele categoriei s-au șters', sql('SELECT COUNT(*) FROM Events'), ['0'])
}
