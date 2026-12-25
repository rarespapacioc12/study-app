export default async ({ w, ok, egal, sql }) => {
  // exercițiul 4: cont nou, confirmat cu linkul din pagină, apoi autentificare
  const r = await w.post('/Identity/Account/Register', { 'Input.Email': 'ana@test.com', 'Input.Password': 'Parola1!', 'Input.ConfirmPassword': 'Parola1!' }, '/Identity/Account/Register')
  egal('înregistrare', r.status, 302)
  const conf = await w.get(r.la)
  const link = /id="confirm-link" href="([^"]+)"/.exec(conf.html)?.[1].replaceAll('&amp;', '&')
  ok('linkul de confirmare e în pagină', !!link, conf.text)
  await w.get(link)
  egal('cont confirmat', sql('SELECT UserName, EmailConfirmed FROM AspNetUsers'), ['ana@test.com|1'])
  await w.login('ana@test.com', 'Parola1!')
  ok('meniul arată contul', (await w.get('/')).text.includes('Hello ana@test.com!'))

  // categorii
  for (const c of ['Concert', 'Workshop']) egal('categorie ' + c, (await w.post('/Categories/New', { CategoryName: c }, '/Categories/New')).la, '/Categories')
  egal('editare categorie', (await w.post('/Categories/Edit/2', { CategoryName: 'Atelier' }, '/Categories/Edit/2')).la, '/Categories')
  egal('categorii în bază', sql('SELECT Id, CategoryName FROM Categories'), ['1|Concert', '2|Atelier'])
  ok('categoria inexistentă dă 404', (await w.get('/Categories/Show/99')).status === 404)

  // evenimente
  const f = await w.get('/Events/New')
  ok('dropdown cu categorii', f.html.includes('<option value="2">Atelier</option>'), f.html)
  const ev = { Title: 'Hackathon FMI', Description: 'Concurs de 24 de ore', Date: '2030-11-14T10:00', Location: 'FMI', CategoryId: '2' }
  egal('adăugare', (await w.post('/Events/New', ev, '/Events/New')).la, '/Events')
  await w.post('/Events/New', { ...ev, Title: 'Concert de toamnă', Date: '2030-10-31T19:00', CategoryId: '1' }, '/Events/New')
  const l = await w.get('/Events/Index')
  ok('lista, ordonată după dată, cu numele categoriei', /Concert de toamnă .* Concert .* 31\.10\.2030 19:00 .*Hackathon FMI .* Atelier FMI 14\.11\.2030 10:00/.test(l.text), l.text)
  const e = await w.get('/Events/Edit/1')
  ok('la editare categoria curentă e selectată', /<option value="2" selected="selected">Atelier/.test(e.html) && e.html.includes('value="2030-11-14T10:00"'), e.html)
  egal('editare', (await w.post('/Events/Edit/1', { ...ev, Title: 'Hackathon' }, '/Events/Edit/1')).la, '/Events')
  egal('eveniment inexistent', (await w.get('/Events/Show/99')).status, 404)

  // recenzii (tema)
  egal('recenzie nouă', (await w.post('/Reviews/New', { Content: 'Foarte bun' }, '/Events/Show/1')).la, '/Events/Show/1')
  await w.post('/Reviews/New', { Content: 'A doua' }, '/Events/Show/1')
  egal('recenzie editată', (await w.post('/Reviews/Edit/1', { Content: 'Excelent' }, '/Reviews/Edit/1')).la, '/Events/Show/1')
  const s = await w.get('/Events/Show/1')
  ok('pagina evenimentului arată recenziile', s.text.includes('Excelent') && s.text.includes('A doua'), s.text)
  await w.post('/Reviews/Delete/2', {}, '/Events/Show/1')
  egal('recenzii în bază', sql('SELECT Id, Content, EventId FROM Reviews'), ['1|Excelent|1'])

  // ștergerea în cascadă
  egal('ștergere categorie', (await w.post('/Categories/Delete/2', {}, '/Categories/Show/2')).la, '/Categories')
  egal('au rămas doar datele celeilalte categorii', [sql('SELECT Title FROM Events'), sql('SELECT Id FROM Reviews')], [['Concert de toamnă'], []])
  egal('ștergere eveniment', (await w.post('/Events/Delete/2', {}, '/Events/Show/2')).la, '/Events')
  egal('cheile externe au ștergere în cascadă', sql("SELECT name, delete_referential_action_desc FROM sys.foreign_keys WHERE name IN ('FK_Events_Categories_CategoryId','FK_Reviews_Events_EventId') ORDER BY name"), ['FK_Events_Categories_CategoryId|CASCADE', 'FK_Reviews_Events_EventId|CASCADE'])
}
