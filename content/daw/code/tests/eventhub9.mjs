export default async ({ w, ok, egal, sql }) => {
  egal('roluri și conturi inițiale', sql('SELECT u.UserName, r.Name FROM AspNetUserRoles ur JOIN AspNetUsers u ON u.Id = ur.UserId JOIN AspNetRoles r ON r.Id = ur.RoleId ORDER BY r.Name'), ['admin@test.com|Admin', 'organizer@test.com|Organizer', 'user@test.com|User'])
  egal('parola e salvată ca hash', sql("SELECT COUNT(*) FROM AspNetUsers WHERE PasswordHash LIKE '%1!%' OR PasswordHash IS NULL"), ['0'])
  // vizitator
  egal('vizitatorul ajunge la Login', (await w.get('/Events/Index')).la, '/Identity/Account/Login?ReturnUrl=%2FEvents%2FIndex')
  ok('vizitatorul nu vede linkuri în meniu', !/Afișare evenimente|Adăugare eveniment|Afișare categorii/.test((await w.get('/')).text))
  // cont nou: primește rolul User
  await w.post('/Identity/Account/Register', { 'Input.Email': 'ana@test.com', 'Input.Password': 'Parola1!', 'Input.ConfirmPassword': 'Parola1!' }, '/Identity/Account/Register')
  egal('contul nou are rolul User', sql("SELECT r.Name FROM AspNetUserRoles ur JOIN AspNetUsers u ON u.Id = ur.UserId JOIN AspNetRoles r ON r.Id = ur.RoleId WHERE u.UserName='ana@test.com'"), ['User'])

  egal('contul neconfirmat nu se poate autentifica', await w.nou().login('ana@test.com', 'Parola1!').then(() => 'intră', () => 'refuzat'), 'refuzat')
  const conf = await w.get('/Identity/Account/RegisterConfirmation?email=ana%40test.com')
  const link = /id="confirm-link" href="([^"]+)"/.exec(conf.html)?.[1].replaceAll('&amp;', '&')
  ok('linkul de confirmare este în pagină', link, conf.text)
  await w.get(link)
  egal('după confirmare, contul nou vede lista, dar nu poate adăuga', await w.nou().login('ana@test.com', 'Parola1!').then(async c => [(await c.get('/Events/Index')).status, (await c.get('/Events/New')).la]), [200, '/Identity/Account/AccessDenied?ReturnUrl=%2FEvents%2FNew'])

  const admin = await w.nou().login('admin@test.com', 'Admin1!'), org = await w.nou().login('organizer@test.com', 'Organizer1!'), user = await w.nou().login('user@test.com', 'User1!')
  for (const [n, c, m] of [['User', user, ['Afișare evenimente']], ['Organizer', org, ['Afișare evenimente', 'Adăugare eveniment']], ['Admin', admin, ['Afișare evenimente', 'Adăugare eveniment', 'Afișare categorii']]]) {
    const h = (await c.get('/')).html
    egal('meniul pentru ' + n, ['Afișare evenimente', 'Adăugare eveniment', 'Afișare categorii'].filter(x => h.includes(`>${x}</a>`)), m)
  }
  const interzis = '/Identity/Account/AccessDenied?ReturnUrl=%2FEvents%2FNew'
  egal('User nu poate adăuga evenimente', (await user.get('/Events/New')).la, interzis)
  egal('Organizer nu are acces la categorii', (await org.get('/Categories/Index')).la, '/Identity/Account/AccessDenied?ReturnUrl=%2FCategories%2FIndex')
  egal('Admin adaugă o categorie', (await admin.post('/Categories/New', { CategoryName: 'Concert' }, '/Categories/New')).la, '/Categories')

  // evenimente, cu imagine
  const png = (nume, bytes = 100) => new File([new Uint8Array(bytes)], nume, { type: 'image/png' })
  const ev = { Title: 'Concert mare', Description: 'În aer liber', Date: '2030-11-14T10:00', Location: 'Parc', CategoryId: '1' }
  const fara = await admin.post('/Events/New', ev, '/Events/New')
  ok('imaginea este obligatorie', fara.text.includes('Imaginea este obligatorie'), fara.text)
  const exe = await admin.post('/Events/New', { ...ev, Image: png('virus.exe') }, '/Events/New')
  ok('extensie nepermisă', exe.text.includes('Fișierul trebuie să fie o imagine') && !exe.text.includes('Imaginea este obligatorie') && exe.html.includes('>Concert</option>'), exe.text)
  const mare = await admin.post('/Events/New', { ...ev, Image: png('mare.png', 10 * 1024 * 1024 + 1) }, '/Events/New')
  ok('fișier prea mare', mare.text.includes('Fișierul nu poate depăși 10 MB.'), mare.text)
  egal('evenimentul administratorului', (await admin.post('/Events/New', { ...ev, Image: png('a.PNG') }, '/Events/New')).la, '/Events')
  egal('UserId trimis din formular este ignorat', (await org.post('/Events/New', { ...ev, Title: 'Concert mic', UserId: '8e445865-a24d-4543-a6c6-9443d048cdb0', Image: png('../../b.png') }, '/Events/New')).la, '/Events')
  egal('organizatorii din bază', sql('SELECT e.Title, u.UserName FROM Events e JOIN AspNetUsers u ON u.Id = e.UserId ORDER BY e.Id'), ['Concert mare|admin@test.com', 'Concert mic|organizer@test.com'])
  const cale = sql('SELECT Image FROM Events WHERE Id = 1')[0]
  ok('numele fișierului este un Guid', /^\/images\/[0-9a-f-]{36}\.png$/.test(cale), cale)
  egal('imaginea poate fi descărcată, chiar și de un vizitator', [(await user.get(cale)).status, (await w.nou().get(cale)).status], [200, 200])
  const l = await user.get('/Events/Index')
  ok('lista arată organizatorii și imaginea', l.text.includes('organizer@test.com') && l.html.includes(`<img src="${cale}"`), l.text)

  // edit și delete
  const nuEdit = 'Nu aveți dreptul să faceți modificări asupra unui eveniment care nu vă aparține', nuDel = 'Nu aveți dreptul să ștergeți un eveniment care nu vă aparține'
  egal('Edit GET străin', (await org.get('/Events/Edit/1')).la, '/Events')
  const m = await org.get('/Events')
  ok('mesajul, cu alertă roșie', m.text.includes(nuEdit) && m.html.includes('alert alert-danger'), m.text)
  egal('Edit POST străin', (await org.post('/Events/Edit/1', { ...ev, Title: 'Furat' }, '/Events/Edit/2')).la, '/Events')
  egal('titlul a rămas', sql('SELECT Title FROM Events WHERE Id = 1'), ['Concert mare'])
  await org.get('/Events')
  await org.post('/Events/Delete/1', {}, '/Events/Edit/2')
  ok('Delete străin', (await org.get('/Events')).text.includes(nuDel) && sql('SELECT COUNT(*) FROM Events')[0] === '2')
  egal('Admin editează evenimentul organizatorului', (await admin.post('/Events/Edit/2', { ...ev, Title: 'Concert mediu' }, '/Events/Edit/2')).la, '/Events')
  egal('titlul nou', sql('SELECT Title FROM Events WHERE Id = 2'), ['Concert mediu'])
  const but = async (c, id) => (await c.get('/Events/Show/' + id)).html.includes('/Events/Edit/' + id)
  egal('butoanele pe evenimentul 1 și 2', [await but(user, 1), await but(user, 2), await but(org, 1), await but(org, 2), await but(admin, 1), await but(admin, 2)], [false, false, false, true, true, true])

  // recenzii
  for (const c of [user, org]) await c.post('/Events/Show/1', { Content: 'Recenzie', UserId: 'altcineva' }, '/Events/Show/1')
  egal('autorii recenziilor', sql('SELECT r.Id, u.UserName FROM Reviews r JOIN AspNetUsers u ON u.Id = r.UserId ORDER BY r.Id'), ['1|user@test.com', '2|organizer@test.com'])
  const rec = async c => [...(await c.get('/Events/Show/1')).html.matchAll(/href="\/Reviews\/Edit\/(\d)"/g)].map(x => x[1]).join('')
  egal('butoanele de la recenzii', [await rec(user), await rec(org), await rec(admin)], ['1', '2', '12'])
  egal('editarea recenziei altuia', (await org.get('/Reviews/Edit/1')).la, '/Events/Show/1')
  ok('mesajul în pagina evenimentului', (await org.get('/Events/Show/1')).text.includes('Nu aveți dreptul să modificați o recenzie care nu vă aparține'))
  egal('Admin șterge recenzia', [(await admin.post('/Reviews/Delete/1', {}, '/Events/Show/1')).la, sql('SELECT Id FROM Reviews')], ['/Events/Show/1', ['2']])

  // cereri POST trimise direct, cu token antiforgery valid, dar fără formularul acțiunii
  await user.post('/Events/Show/1', { Content: 'A userului' }, '/Events/Show/1') // recenzia 3
  const denied = p => '/Identity/Account/AccessDenied?ReturnUrl=' + encodeURIComponent(p), login = p => '/Identity/Account/Login?ReturnUrl=' + encodeURIComponent(p)
  const token = async (c, pagina) => /__RequestVerificationToken"[^>]*value="([^"]+)"/.exec((await c.get(pagina)).html)[1]
  const direct = async (c, url, date = {}) => c.post(url, { ...date, __RequestVerificationToken: await token(c, c === w ? '/Identity/Account/Login' : '/Events/Show/1') })
  const stare = () => JSON.stringify([sql('SELECT Id, Title, UserId, CategoryId FROM Events'), sql('SELECT * FROM Categories'), sql('SELECT Id, Content, UserId FROM Reviews'), sql('SELECT COUNT(*) FROM AspNetUsers')])
  const inainte = stare(), modifica = ['/Events/New', '/Events/Edit/1', '/Events/Delete/1', '/Categories/New', '/Categories/Edit/1', '/Categories/Delete/1']
  for (const u of [...modifica, '/Events/Show', '/Reviews/Edit/2', '/Reviews/Delete/2']) egal('vizitator, POST ' + u, (await direct(w, u, { ...ev, CategoryName: 'Furat', Content: 'Furat', EventId: '1' })).la, login(u))
  for (const u of modifica) egal('User, POST ' + u, (await direct(user, u, { ...ev, CategoryName: 'Furat' })).la, denied(u))
  for (const u of modifica.slice(3)) egal('Organizer, POST ' + u, (await direct(org, u, { CategoryName: 'Furat' })).la, denied(u))
  for (const [n, c, id] of [['User', user, 2], ['Organizer', org, 3]]) for (const [a, m] of [['Edit', 'modificați'], ['Delete', 'ștergeți']]) {
    egal(`${n}, POST ${a} pe recenzia altuia`, (await direct(c, `/Reviews/${a}/${id}`, { Content: 'Furat' })).la, '/Events/Show/1')
    ok('mesajul de refuz', (await c.get('/Events/Show/1')).text.includes(`Nu aveți dreptul să ${m} o recenzie care nu vă aparține`))
  }
  egal('nimic nu s-a schimbat în bază', stare(), inainte)
  egal('fără token: 400', (await user.post('/Reviews/Delete/3')).status, 400)
  egal('GET pe Delete nu șterge', [(await admin.get('/Events/Delete/1')).status, stare() === inainte], [404, true])

  // proprietățile de navigare nu se completează din cerere
  const nr = () => [sql('SELECT COUNT(*) FROM Events')[0], sql('SELECT COUNT(*) FROM Categories')[0], sql('SELECT COUNT(*) FROM AspNetUsers')[0], sql('SELECT COUNT(*) FROM Reviews')[0]].map(Number)
  const n0 = nr()
  await direct(user, '/Events/Show', { Content: 'Cu eveniment', EventId: '1', 'Event.Title': 'Publicat de user', 'Event.Description': 'x', 'Event.Location': 'x', 'Event.Date': '2030-01-01', 'Event.CategoryId': '1', 'Event.Image': '/x.png', 'User.UserName': 'fals' })
  egal('User nu publică un eveniment prin recenzie', nr(), [n0[0], n0[1], n0[2], n0[3] + 1])
  const ascuns = await direct(org, '/Events/New', { ...ev, Title: 'Cu categorie', Image: png('c.png'), 'Category.CategoryName': 'Furat', 'User.UserName': 'fals', 'Reviews[0].Content': 'Furat' })
  egal('Organizer nu creează categorii sau conturi prin eveniment', [ascuns.la, ...nr()], ['/Events', n0[0] + 1, n0[1], n0[2], n0[3] + 1])
  egal('proprietarii sunt conturile curente', [sql('SELECT TOP 1 u.UserName FROM Reviews r JOIN AspNetUsers u ON u.Id = r.UserId ORDER BY r.Id DESC'), sql('SELECT TOP 1 u.UserName FROM Events e JOIN AspNetUsers u ON u.Id = e.UserId ORDER BY e.Id DESC')], [['user@test.com'], ['organizer@test.com']])

  const text = await direct(org, '/Events/New', { ...ev, Title: 'Imagine ca text', Image: '/images/alta.png' })
  egal('un text în câmpul Image nu ține loc de fișier', [text.status, text.text.includes('Imaginea este obligatorie'), nr()[0]], [200, true, n0[0] + 1])

  // drepturile permise
  egal('User își editează recenzia', [(await user.post('/Reviews/Edit/3', { Content: 'Corectată' }, '/Reviews/Edit/3')).la, sql('SELECT Content FROM Reviews WHERE Id = 3')], ['/Events/Show/1', ['Corectată']])
  const rg = await user.post('/Reviews/Edit/3', { Content: '' }, '/Reviews/Edit/3')
  ok('recenzie golită: din nou formularul, cu linkul către eveniment', rg.status === 200 && rg.html.includes('href="/Events/Show/1">Înapoi'), rg.html)
  egal('Admin editează recenzia altuia', [(await admin.post('/Reviews/Edit/3', { Content: 'Moderată' }, '/Reviews/Edit/3')).la, sql('SELECT r.Content, u.UserName FROM Reviews r JOIN AspNetUsers u ON u.Id = r.UserId WHERE r.Id = 3')], ['/Events/Show/1', ['Moderată|user@test.com']])
  egal('User își șterge recenzia', [(await user.post('/Reviews/Delete/3', {}, '/Events/Show/1')).la, sql('SELECT COUNT(*) FROM Reviews WHERE Id = 3')], ['/Events/Show/1', ['0']])
  egal('Organizer își șterge evenimentul', [(await org.post('/Events/Delete/2', {}, '/Events/Show/2')).la, sql('SELECT COUNT(*) FROM Events WHERE Id = 2')], ['/Events', ['0']])
  egal('Admin editează o categorie', [(await admin.post('/Categories/Edit/1', { CategoryName: 'Concerte' }, '/Categories/Edit/1')).la, sql('SELECT CategoryName FROM Categories')], ['/Categories', ['Concerte']])
  egal('Admin șterge evenimentul', [(await admin.post('/Events/Delete/1', {}, '/Events/Show/1')).la, sql('SELECT COUNT(*) FROM Events WHERE Id = 1')], ['/Events', ['0']])
}
