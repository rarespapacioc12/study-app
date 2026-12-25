export default async ({ w, ok, egal, sql }) => {
  egal('pagina principală fără evenimente', [(await w.get('/')).status, (await w.get('/')).text.includes('Momentan nu există evenimente programate.')], [200, true])
  ok('vizitatorul vede doar logo-ul în meniu', !/Agende|Afișare|Adăugare/.test((await w.get('/')).text))
  const admin = await w.nou().login('admin@test.com', 'Admin1!'), org = await w.nou().login('organizer@test.com', 'Organizer1!'), user = await w.nou().login('user@test.com', 'User1!')
  const toate = ['Afișare evenimente', 'Adăugare eveniment', 'Afișare categorii', 'Afișare utilizatori', 'Agende']
  for (const [n, c, m] of [['User', user, [0, 4]], ['Organizer', org, [0, 1, 4]], ['Admin', admin, [0, 1, 2, 3, 4]]]) {
    const h = (await c.get('/Events')).html
    egal('meniul pentru ' + n, toate.filter(x => h.includes(`>${x}</a>`)), m.map(i => toate[i]))
  }
  egal('autentificat: pagina principală trimite la evenimente', (await user.get('/')).la, '/Events')

  // evenimente: editor și sanitizare
  await admin.post('/Categories/New', { CategoryName: 'Concert' }, '/Categories/New')
  const png = new File([new Uint8Array(100)], 'a.png', { type: 'image/png' })
  const ev = (i, d = {}) => ({ Title: `Eveniment ${i}`, Description: `<p>Descriere <b>${i}</b></p>`, Date: `2030-01-0${i}T10:00`, Location: 'Parc', CategoryId: '1', Image: png, ...d })
  for (let i = 1; i <= 7; i++) egal('adăugare ' + i, (await org.post('/Events/New', ev(i), '/Events/New')).la, '/Events')
  egal('descriere cu cod periculos', (await org.post('/Events/Edit/7', ev(7, { Description: `<p>Text <b>permis</b></p><script>alert('Atac XSS!');</script><img src=x onerror="alert('XSS img')"><a href="javascript:alert(1)">link</a>`, Image: '' }), '/Events/Edit/7')).la, '/Events')
  egal('ce s-a salvat', sql('SELECT Description FROM Events WHERE Id = 7'), ['<p>Text <b>permis</b></p><img src="x"><a>link</a>'])
  ok('Html.Raw păstrează formatarea', (await user.get('/Events/Show/7')).html.includes('<p>Text <b>permis</b></p>'))
  for (const [n, d] of [['doar script', '<script>alert(1)</script>'], ['goală', '']]) {
    const r = await org.post('/Events/New', ev(8, { Description: d }), '/Events/New')
    ok(`descriere ${n}`, r.status === 200 && r.text.includes('Descrierea evenimentului este obligatorie'), r.text)
  }

  const fn = (await org.get('/Events/New')).html, fe = (await org.get('/Events/Edit/1')).html, poz = ['jquery.min.js', 'summernote-lite.min.js', '/js/Summernote.js'].map(x => fn.search(new RegExp(x.replaceAll('.', '[.a-z0-9]*[.]'))))
  ok('editorul: clasa, CSS-ul și scripturile în ordine', [fn, fe].every(x => /<textarea class="form-control summernote"[^>]*name="Description"/.test(x)) && fn.includes('summernote-lite.min.css') && poz[0] > 0 && poz[0] < poz[1] && poz[1] < poz[2], poz)
  ok('logo și footer', /<a [^>]*class="navbar-brand font-logo"[^>]*href="\/"[^>]*>EventHub/.test(fn) && /<footer [^>]*class="border-top footer text-muted footer-position"/.test(fn) && new RegExp(`${new Date().getFullYear()} - <span [^>]*class="font-logo"[^>]*>EventHub`).test(fn), fn.slice(fn.indexOf('<footer'), fn.indexOf('</footer>')))
  const css = (await w.get('/css/site.css')).html
  ok('fontul se importă înaintea oricărei reguli', css.indexOf('@import') > 0 && css.indexOf('@import') < css.indexOf('{'))

  // paginare
  const titluri = async u => [...(await user.get(u)).html.matchAll(/card-title">Eveniment (\d)/g)].map(m => m[1]).join('')
  egal('paginile', [await titluri('/Events/Index'), await titluri('/Events/Index?page=2'), await titluri('/Events/Index?page=3'), await titluri('/Events/Index?page=99'), await titluri('/Events/Index?page=abc'), await titluri('/Events/Index?page=-1')], ['123', '456', '7', '7', '123', '123'])
  const p2 = await user.get('/Events/Index?page=2')
  ok('linkurile de paginare, pagina curentă activă', p2.html.includes('href="/Events/Index/?page=3"') && /<li class="page-item active">\s*<a class="page-link" href="\/Events\/Index\/\?page=2">2/.test(p2.html), p2.html)

  // căutare
  await user.post('/Events/Show/5', { Content: 'Muzică Rock & Roll' }, '/Events/Show/5')
  egal('căutare', [await titluri('/Events/Index?search=eveniment+3'), await titluri('/Events/Index?search=permis'), await titluri('/Events/Index?search=' + encodeURIComponent('Rock & Roll')), await titluri('/Events/Index?search=inexistent')], ['3', '7', '5', ''])
  egal('căutarea nu ține cont de majuscule, dar vede și tagurile din descriere', [await titluri('/Events/Index?search=EVENIMENT+3'), await titluri('/Events/Index?search=' + encodeURIComponent('</b>'))], ['3', '123'])
  ok('paginarea păstrează textul căutat', (await user.get('/Events/Index?search=even+iment')).html.includes('/Events/Index/?search=even%20iment&amp;page=1'))

  // agende
  egal('agendă nouă', (await user.post('/Agendas/New', { Name: 'Octombrie', UserId: 'altcineva' }, '/Agendas/New')).la, '/Agendas')
  await org.post('/Agendas/New', { Name: 'A organizatorului' }, '/Agendas/New')
  ok('agendă fără nume', (await user.post('/Agendas/New', { Name: '' }, '/Agendas/New')).text.includes('Numele agendei este obligatoriu'))
  const ag = async c => [...(await c.get('/Agendas')).html.matchAll(/Agendas\/Show\/(\d)/g)].map(m => m[1]).join('')
  egal('fiecare își vede agendele, Admin pe toate', [await ag(user), await ag(org), await ag(admin)], ['1', '2', '21'])
  egal('agenda altuia', [(await org.get('/Agendas/Show/1')).la, (await org.get('/Agendas')).text.includes('Agenda nu există sau nu aveți drepturi')], ['/Agendas', true])
  const adauga = async (c, a) => { await c.post('/Events/AddAgenda', { eventId: '3', agendaId: a }, '/Events/Show/3'); return (await c.get('/Events/Show/3')).text }
  ok('adăugare în agendă', (await adauga(user, '1')).includes('Evenimentul a fost adăugat în agendă'))
  ok('a doua oară', (await adauga(user, '1')).includes('Evenimentul este deja în agendă'))
  ok('în agenda altuia', (await adauga(user, '2')).includes('nu a putut fi adăugat'))
  egal('legătura din bază', sql('SELECT EventId, AgendaId FROM EventAgendas'), ['3|1'])
  ok('agenda arată evenimentul', (await user.get('/Agendas/Show/1')).text.includes('Eveniment 3'))
  egal('editare agendă', (await user.post('/Agendas/Edit/1', { Name: 'Noiembrie' }, '/Agendas/Edit/1')).la, '/Agendas')
  egal('cheia primară compusă', sql("SELECT COL_NAME(ic.object_id, ic.column_id) FROM sys.index_columns ic JOIN sys.indexes i ON i.object_id = ic.object_id AND i.index_id = ic.index_id WHERE i.name = 'PK_EventAgendas' ORDER BY ic.key_ordinal"), ['EventId', 'AgendaId'])

  // câmpuri în plus, trimise direct: proprietățile de navigare nu se completează din cerere
  const nr = () => sql('SELECT (SELECT COUNT(*) FROM Events), (SELECT COUNT(*) FROM Categories), (SELECT COUNT(*) FROM AspNetUsers), (SELECT COUNT(*) FROM EventAgendas)')[0]
  const fals = p => ({ [p + 'Title']: 'Eveniment fals', [p + 'Description']: 'Furat', [p + 'Date']: '2031-01-01T10:00', [p + 'Location']: 'Parc', [p + 'CategoryId']: '1', [p + 'Image']: '/images/x.png' })
  const n0 = nr()
  await user.post('/Agendas/New', { Name: 'Atac', ...fals('EventAgendas[0].Event.') }, '/Agendas/New')
  egal('agenda nu poate aduce un eveniment nou', nr(), n0)
  await user.post('/Events/Show/3', { Content: 'Atac', ...fals('Event.') }, '/Events/Show/3')
  egal('recenzia nu poate aduce un eveniment nou', nr(), n0)
  await org.post('/Events/New', ev(9, { Title: 'Atac cu categorie', 'Category.CategoryName': 'Furat', 'User.UserName': 'fals' }), '/Events/New')
  egal('evenimentul nu aduce categorii sau conturi și rămâne al organizatorului', [nr(), sql("SELECT u.UserName FROM Events e JOIN AspNetUsers u ON u.Id = e.UserId WHERE e.Title = 'Atac cu categorie'")], [n0.replace(/^\d+/, x => +x + 1), ['organizer@test.com']])
  egal('un text în câmpul Image nu ține loc de fișier', [(await org.post('/Events/New', ev(9, { Title: 'Atac cu imagine', Image: '/images/x.png' }), '/Events/New')).status, sql("SELECT COUNT(*) FROM Events WHERE Title = 'Atac cu imagine'")], [200, ['0']])
  const exe = await org.post('/Events/New', ev(9, { Image: new File([new Uint8Array(9)], 'a.exe') }), '/Events/New')
  egal('fișier refuzat: un singur mesaj', [exe.text.includes('Fișierul trebuie să fie'), exe.text.includes('Imaginea este obligatorie')], [true, false])
  sql("DELETE FROM Agendas WHERE Name = 'Atac'; DELETE FROM Reviews WHERE Content = 'Atac'; DELETE FROM Events WHERE Title LIKE 'Atac%'")

  // pagina principală, pentru vizitatori
  const h = await w.get('/')
  egal('primele trei evenimente', [...h.text.matchAll(/Eveniment (\d) Descriere/g)].map(m => m[1]).join(''), '123')
  ok('primul eveniment, cu pictograma', /col-md-8[\s\S]*Eveniment 1[\s\S]*bi-calendar-event/.test(h.html), h.html)
  egal('vizitatorul care deschide un eveniment ajunge la Login', (await w.get('/Events/Show/1')).la, '/Identity/Account/Login?ReturnUrl=%2FEvents%2FShow%2F1')

  // utilizatori
  egal('doar Admin', (await org.get('/Users')).la, '/Identity/Account/AccessDenied?ReturnUrl=%2FUsers')
  const idU = '8e445865-a24d-4543-a6c6-9443d048cdb2', rolO = '2c5e174e-3b0e-446f-86af-483d56fd7211', url = '/Users/Edit/' + idU
  const date = { UserName: 'nou@test.com', Email: 'nou@test.com', FirstName: 'Ana', LastName: 'Pop' }
  ok('rolul curent e selectat', /<option value="[^"]*7212" selected="selected">User/.test((await admin.get(url)).html), (await admin.get(url)).html)
  ok('fără rol ales nu se salvează', (await admin.post(url, { ...date, newRole: '' }, url)).text.includes('Selectați un rol'))
  egal('modificare', (await admin.post(url, { ...date, newRole: rolO }, url)).la, '/Users')
  egal('și câmpurile normalizate', sql(`SELECT u.UserName, u.NormalizedUserName, u.NormalizedEmail, u.FirstName, r.Name FROM AspNetUsers u JOIN AspNetUserRoles ur ON ur.UserId = u.Id JOIN AspNetRoles r ON r.Id = ur.RoleId WHERE u.Id = '${idU}'`), ['nou@test.com|NOU@TEST.COM|NOU@TEST.COM|Ana|Organizer'])
  const nou = await w.nou().login('nou@test.com', 'User1!')
  egal('se autentifică și are drepturile noi', (await nou.get('/Events/New')).status, 200)
  egal('sesiunea veche păstrează rolul vechi până la o nouă autentificare', (await user.get('/Events/New')).la, '/Identity/Account/AccessDenied?ReturnUrl=%2FEvents%2FNew')
  sql(`DELETE FROM AspNetUserRoles WHERE UserId = '${idU}'`)
  egal('pagina merge și pentru un utilizator fără rol', (await admin.get(url)).status, 200)
  egal('ștergerea organizatorului', (await admin.post('/Users/Delete/8e445865-a24d-4543-a6c6-9443d048cdb1', {}, '/Users')).la, '/Users')
  egal('și a datelor lui', [sql('SELECT COUNT(*) FROM Events'), sql('SELECT COUNT(*) FROM EventAgendas'), sql('SELECT Name FROM Agendas')], [['0'], ['0'], ['Noiembrie']])
}
