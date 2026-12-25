// Observațiile cerute în Laboratorul 8, exercițiile 1–4, înainte de modelele cu tipuri nullable
export default async ({ w, ok, egal, sql }) => {
  await w.post('/Categories/New', { CategoryName: 'Concert' }, '/Categories/New')
  const gol = { Title: '', Description: '', Date: '', Location: '', CategoryId: '' }
  const ev = { Title: 'Hackathon', Description: 'Concurs', Date: '2030-11-14T10:00', Location: 'FMI', CategoryId: '1' }
  const mesaje = ['Titlul este obligatoriu', 'Descrierea evenimentului este obligatorie', 'Locația este obligatorie']
  const deLaModel = ['Data evenimentului este obligatorie', 'Categoria este obligatorie']
  const numar = () => sql('SELECT COUNT(*) FROM Events')[0]
  const span = (html, camp) => (html.match(new RegExp(`<span[^>]*data-valmsg-for="${camp}"[^>]*>([^<]*)<`)) ?? [])[1]?.replace(/&#x27;/g, "'")

  // exercițiul 1
  egal('AddValidations schimbă doar titlul', sql("SELECT COLUMN_NAME, DATA_TYPE, CHARACTER_MAXIMUM_LENGTH FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME='Events' AND DATA_TYPE='nvarchar' ORDER BY COLUMN_NAME"),
    ['Description|nvarchar|-1', 'Location|nvarchar|-1', 'Title|nvarchar|100'])
  const p1 = await w.post('/Events/New', gol, '/Events/New')
  ok('1d: formularul gol revine fără niciun mesaj', p1.status === 200 && ![...mesaje, ...deLaModel, 'invalid'].some(m => p1.text.includes(m)), p1.text)
  egal('1d: nu s-a salvat', numar(), '0')
  egal('1d: „Test”, cu data din trecut, se salvează', (await w.post('/Events/New', { ...ev, Title: 'Test', Date: '2020-01-01T10:00' }, '/Events/New')).la, '/Events')
  ok('1d: apare în pagină', (await w.get('/Events')).text.includes('Test'))
  egal('1d: în bază', numar(), '1')

  let eroare = ''
  try { sql("CREATE TABLE Proba (Title nvarchar(max) NOT NULL); INSERT INTO Proba VALUES (REPLICATE('x', 101)); ALTER TABLE Proba ALTER COLUMN Title nvarchar(100) NOT NULL") } catch (e) { eroare = String(e) }
  ok('1c: coloana nu se poate micșora peste un titlu mai lung', eroare.includes('would be truncated'), eroare)

  // exercițiul 2
  const p2 = await w.post('/Pasi/Mesaje', gol, '/Pasi/Mesaje')
  ok('2b: mesajele din Model la titlu, descriere, locație', mesaje.every(m => p2.text.includes(m)), p2.text)
  egal('2b: data și categoria au mesajul implicit', ['Date', 'CategoryId'].map(c => span(p2.html, c)), ["The value '' is invalid.", "The value '' is invalid."])
  const g = (await w.get('/Pasi/Mesaje')).html
  ok('2d: în HTML sunt mesajele din Model, pentru browser', ['Date', 'CategoryId'].every(c => new RegExp(`<(input|select)[^>]*data-val-required="[^"]*obligatorie"[^>]*name="${c}"|<(input|select)[^>]*name="${c}"[^>]*data-val-required="[^"]*obligatorie"`).test(g)), g)

  // exercițiul 3
  egal('3a: data din trecut se salvează', (await w.post('/Pasi/Mesaje', { ...ev, Date: '2020-01-01T10:00' }, '/Pasi/Mesaje')).la, '/Events')
  egal('3a: în bază', numar(), '2')
  ok('3c: data din trecut are acum mesaj', (await w.post('/Pasi/Verificare', { ...ev, Date: '2020-01-01T10:00' }, '/Pasi/Verificare')).text.includes('Data evenimentului trebuie să fie în viitor'))
  const p3 = await w.post('/Pasi/Verificare', ev, '/Pasi/Verificare')
  ok('3c: totul corect, dar The Category field is required.', p3.status === 200 && p3.text.includes('The Category field is required.'), p3.text)
  egal('3c: nu s-a salvat', numar(), '2')

  // exercițiul 4b
  const p4 = await w.post('/Pasi/Verificare', gol, '/Pasi/Verificare')
  egal('4b: mesajul implicit la dată și categorie', ['Date', 'CategoryId'].map(c => span(p4.html, c)), ["The value '' is invalid.", "The value '' is invalid."])
}
