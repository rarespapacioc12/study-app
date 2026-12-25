export default async ({ w, ok, egal, sql }) => {
  for (const c of ['Concert', 'Atelier']) await w.post('/Categories/New', { CategoryName: c }, '/Categories/New')
  const ev = { Title: 'Hackathon FMI 2026', Description: 'Concurs de programare', Date: '2030-11-14T10:00', Location: 'Facultatea de Matematică', CategoryId: '2' }
  await w.post('/Events/New', ev, '/Events/New')
  await w.post('/Events/New', { ...ev, Title: 'Tech Week', CategoryId: '1', Date: '2030-10-14T10:00' }, '/Events/New')
  const p = async u => (await w.get('/Curs7/' + u)).html.replace(/^[\s\S]*<main[^>]*>/, '').replace(/<\/main>[\s\S]*$/, '').replace(/\s+/g, ' ').trim()
  const are = async (nume, u, ...bucati) => { const h = await p(u); for (const b of bucati) ok(`${nume}: ${b.slice(0, 60)}`, h.includes(b), h) }

  // sintaxa Razor
  await are('razor', 'Razor', '<h3>Hackathon FMI 2026</h3>', '<p>Hackathon FMI 2026</p> <p>Tech Week</p>', 'este adevărat', '<div> 0123456789</div>', '<option value="2">Atelier</option> <option value="1">Concert</option> </select>')
  ok('ramura falsă nu apare', !(await p('Razor')).includes('este fals'))
  ok('titlul ajunge în layout', (await w.get('/Curs7/Razor')).html.includes('<title>Index - EventHub</title>'))
  await are('lista ca Model, după dată', 'IndexTyped', '<p>Tech Week – Concert</p> <p>Hackathon FMI 2026 – Atelier</p>')
  egal('ViewBag și ViewData', await p('Titluri'), '<p>Titlu 2</p> <p>Titlu 2</p> <p>6</p> <p>6</p>')

  // cele trei formulare de adăugare
  const manual = await p('NewManual'), html = await p('NewHtml'), tag = await p('NewTag')
  ok('manual: fără id, fără token', manual.includes('<input type="text" name="Title" />') && !manual.includes('Token'), manual)
  ok('HTML Helpers: label și input', html.includes('<label for="Title">Titlul evenimentului</label> <input class="form-control" id="Title" name="Title" type="text" value="" />') && !/Token|data-val/.test(html), html)
  ok('Tag Helpers: validare și token', tag.startsWith('<form method="post" action="/Events/New">') && tag.includes('<input class="form-control" type="text" data-val="true" data-val-required="Titlul este obligatoriu" id="Title" name="Title" value="" />') && tag.includes('__RequestVerificationToken'), tag)
  const f = await w.post('/Events/New', { Title: 'T', Description: 'D', Location: 'L' }, '/Curs7/NewHtml')
  egal('fără categorie, evenimentul nu se salvează', [f.status, sql('SELECT COUNT(*) FROM Events')], [200, ['2']])

  // editarea cu Html.Editor
  await are('Html.Editor', 'EditHtml/1', 'action="/Events/Edit/1"', '<input class="text-box single-line" data-val="true" data-val-required="Titlul este obligatoriu" id="Title" name="Title" type="text" value="Hackathon FMI 2026" />', 'value="Facultatea de Matematic&#x103;"')
  egal('câmpurile lipsă din formular nu păstrează valorile vechi', [(await w.post('/Events/Edit/1', { Title: 'T2', Description: 'D', Location: 'L' }, '/Curs7/EditHtml/1')).status, sql('SELECT Title FROM Events WHERE Id = 1')], [200, ['Hackathon FMI 2026']])

  // galeria de helpere
  const g = (await p('Helpere')).split('<section id="tag">')
  const elemente = [
    ['<a href="/Events">Lista</a>', '<a href="/Events">Lista</a>'],
    ['id="Titlu" name="Titlu" type="text" value="Hackathon" />', '<input class="form-control" type="text" id="Titlu" name="Titlu" value="Hackathon" />'],
    ['name="Descriere"> Concurs</textarea>', '<textarea class="form-control" id="Descriere" name="Descriere"> Concurs</textarea>'],
    ['name="EstePublic" type="checkbox" value="true" /><input name="EstePublic" type="hidden" value="false" />', 'name="EstePublic" value="true" /><input name="EstePublic" type="hidden" value="false" />'],
    ['<input id="Tip" name="Tip" type="radio" value="sala" />', '<input type="radio" value="online" class="form-check-input" checked="checked" id="Tip" name="Tip" />'],
    ['name="CategoryId"><option value="">Select</option> <option value="2">Atelier</option> <option selected="selected" value="1">Concert</option>', '<option value="">Select</option> <option value="2">Atelier</option> <option selected="selected" value="1">Concert</option>'],
    ['id="CategoryIds" multiple="multiple" name="CategoryIds">', '<select class="form-select" id="CategoryIds" multiple="multiple" name="CategoryIds">'],
    ['name="Id" type="hidden" value="7" />', '<input type="hidden" id="Id" name="Id" value="7" />'],
    ['id="Parola" name="Parola" type="password" />', '<input type="password" class="form-control" id="Parola" name="Parola" />'],
    ['/> Hackathon <label', '<span>Hackathon</span>'],
    ['<label for="Titlu">Titlul evenimentului</label>', '<label class="form-label" for="Titlu">Titlul evenimentului</label>'],
    ['name="Locuri" type="number" value="30" />', 'type="number" id="Locuri" name="Locuri" value="30" />'],
    ['name="Pret" type="text" value="9.50" />', 'type="text" id="Pret" name="Pret" value="9.50" />'],
    ['name="Data" type="datetime-local" value="2030-11-14T10:00:00.000" />', 'type="datetime-local" id="Data" name="Data" value="2030-11-14T10:00:00.000" />'],
  ]
  for (const [a, b] of elemente) { ok('Html: ' + a.slice(0, 60), g[0].includes(a), g[0]); ok('Tag: ' + b.slice(0, 60), g[1].includes(b), g[1]) }

  // variantele cu sufixul For
  const [v1, v2] = (await p('Alternative')).split('<section id="varianta2">')
  ok('LabelFor, TextBoxFor, DropDownListFor', v1.includes('<label for="Title">Titlul evenimentului</label>') && v1.includes('type="text" value="Hackathon" />') && v1.includes('<option selected="selected" value="1">Concert</option>'), v1)
  ok('eticheta goală afișează numele proprietății', v2.includes('<label for="Title">Title</label>'), v2)
  ok('opțiunea dezactivată', v2.includes('<option disabled selected value="">Selectați categoria</option>'), v2)

  // TempData: două cereri
  const d = await w.post('/Curs7/Delete/2', {}, '/Curs7/Show/2')
  egal('cererea 1: redirect', [d.status, d.la], [302, '/Curs7'])
  ok('mesajul este într-un cookie', d.antete.getSetCookie().some(c => c.startsWith('.AspNetCore.Mvc.CookieTempDataProvider=')))
  const mesaj = 'Evenimentul Tech Week a fost șters din baza de date'
  egal('cererea 2, apoi reîncărcare', [(await w.get('/Curs7')).text.includes(mesaj), (await w.get('/Curs7')).text.includes(mesaj)], [true, false])
}
