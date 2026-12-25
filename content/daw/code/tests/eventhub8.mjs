export default async ({ w, ok, egal, sql }) => {
  egal('coloanele după AddValidations', sql("SELECT COLUMN_NAME, DATA_TYPE, CHARACTER_MAXIMUM_LENGTH, IS_NULLABLE FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME='Events' ORDER BY COLUMN_NAME"),
    ['CategoryId|int|NULL|NO', 'Date|datetime2|NULL|NO', 'Description|nvarchar|-1|NO', 'Id|int|NULL|NO', 'Location|nvarchar|-1|NO', 'Title|nvarchar|100|NO'])
  await w.post('/Categories/New', { CategoryName: 'Concert' }, '/Categories/New')
  const gol = await w.post('/Categories/New', { CategoryName: '' }, '/Categories/New')
  ok('categorie fără nume', gol.status === 200 && gol.text.includes('Numele categoriei este obligatoriu'), gol.text)

  // formularul gol: mesajele din Model, inclusiv la dată și categorie
  const f = await w.post('/Events/New', { Title: '', Description: '', Date: '', Location: '', CategoryId: '' }, '/Events/New')
  for (const m of ['Titlul este obligatoriu', 'Descrierea evenimentului este obligatorie', 'Data evenimentului este obligatorie', 'Locația este obligatorie', 'Categoria este obligatorie']) ok(m, f.text.split(m).length === 3, f.text)
  ok('dropdown-ul are categoriile și după eroare', f.html.includes('>Concert</option>'))

  const ev = { Title: 'Hackathon', Description: 'Concurs', Date: '2030-11-14T10:00', Location: 'FMI', CategoryId: '1' }
  const post = d => w.post('/Events/New', { ...ev, ...d }, '/Events/New')
  ok('titlu de 4 caractere', (await post({ Title: 'Test' })).text.includes('Titlul trebuie să aibă cel puțin 5 caractere'))
  ok('titlu de 101 caractere', (await post({ Title: 'x'.repeat(101) })).text.includes('Titlul nu poate avea mai mult de 100 de caractere'))
  ok('dată din trecut', (await post({ Date: '2020-01-01T10:00' })).text.includes('Data evenimentului trebuie să fie în viitor'))
  ok('eveniment online fără link', (await post({ Location: ' online ' })).text.includes('descrierea trebuie să conțină linkul'))
  egal('nimic nu s-a salvat', sql('SELECT COUNT(*) FROM Events'), ['0'])
  egal('titlu de exact 5 caractere', (await post({ Title: 'Conce' })).la, '/Events')
  egal('eveniment online cu link', (await post({ Location: 'Online', Description: 'https://fmi.ro' })).la, '/Events')
  egal('varianta cu ViewModel', (await w.post('/Events/NewWithViewModel', { ...ev, Id: '77' }, '/Events/NewWithViewModel')).la, '/Events')
  egal('în bază', sql('SELECT Id, Title FROM Events'), ['1|Conce', '2|Hackathon', '3|Hackathon'])
  const g = await w.post('/Events/Edit/1', { ...ev, Title: 'abc' }, '/Events/Edit/1')
  ok('editare greșită', g.status === 200 && g.text.includes('cel puțin 5 caractere'))
  egal('editare corectă', (await w.post('/Events/Edit/1', ev, '/Events/Edit/1')).la, '/Events')

  // recenzii
  const r = await w.post('/Events/Show/1', { Content: '' }, '/Events/Show/1')
  ok('recenzie goală: pagina evenimentului, cu mesaj', r.status === 200 && r.text.includes('Conținutul recenziei este obligatoriu') && r.text.includes('Hackathon'), r.text)
  egal('recenzie corectă', (await w.post('/Events/Show/1', { Content: 'Bun' }, '/Events/Show/1')).la, '/Events/Show/1')
  egal('recenzia în bază', sql('SELECT Content, EventId FROM Reviews'), ['Bun|1'])
  const rg = await w.post('/Reviews/Edit/1', { Content: '' }, '/Reviews/Edit/1')
  ok('recenzie golită: din nou formularul, cu linkul către eveniment', rg.status === 200 && rg.html.includes('href="/Events/Show/1">Înapoi'), rg.html)

  // antiforgery și layout
  egal('POST fără token', (await w.post('/Events/Delete/1')).status, 400)
  ok('scripturile de validare sunt în pagină', (await w.get('/Events/New')).html.includes('jquery.validate.unobtrusive.min.js'))
  const m = (await w.get('/Events')).html
  ok('meniul din Layout', ['href="/Events">Evenimente<', 'href="/Events/New">Adaugă eveniment<', 'href="/Categories">Categorii<'].every(x => m.replace(/&#x103;/g, 'ă').includes(x)), m)
  const n = await w.get('/Events/IndexNou')
  ok('noul Layout', n.text === 'Index nou Header Pagină afișată cu noul Layout. Footer', n.text)

  // data: regula Required ajunge în HTML, regula personalizată nu
  const camp = (await w.get('/Events/New')).html.match(/<input[^>]*name="Date"[^>]*>/)[0]
  egal('câmpul Date', camp, '<input class="form-control" type="datetime-local" data-val="true" data-val-required="Data evenimentului este obligatorie" id="Date" name="Date" value="" />')
  egal('editare cu data din trecut: respinsă', (await w.post('/Events/Edit/1', { ...ev, Date: '2020-01-01T10:00' }, '/Events/Edit/1')).status, 200)

  // over-posting: aceleași câmpuri în plus, la cele două variante de formular
  const inPlus = { ...ev, Title: 'Over-posting', 'Reviews[0].Content': 'Excelent' }
  await w.post('/Events/NewWithViewModel', inPlus, '/Events/New')
  egal('ViewModel: recenzia în plus este ignorată', sql("SELECT COUNT(*) FROM Reviews WHERE Content='Excelent'"), ['0'])
  await w.post('/Events/New', inPlus, '/Events/New')
  egal('entitate: recenzia în plus s-a salvat', sql("SELECT COUNT(*) FROM Reviews WHERE Content='Excelent'"), ['1'])
  egal('entitate: Id trimis de utilizator', (await w.post('/Events/New', { ...ev, Id: '77' }, '/Events/New')).status, 500)
}
