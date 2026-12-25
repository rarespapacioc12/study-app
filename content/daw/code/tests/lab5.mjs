export default async ({ w, ok, egal, sql }) => {
  // baza creată prin migrații
  egal('migrațiile aplicate', sql("SELECT SUBSTRING(MigrationId, 16, 50) FROM __EFMigrationsHistory ORDER BY MigrationId"), ['InitialCreate', 'Verificare'])
  egal('coloanele tabelelor', sql("SELECT TABLE_NAME, COLUMN_NAME, DATA_TYPE, IS_NULLABLE FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME IN ('Events','Categories') ORDER BY TABLE_NAME, ORDINAL_POSITION"),
    ['Categories|Id|int|NO', 'Categories|CategoryName|nvarchar|NO', 'Events|Id|int|NO', 'Events|Title|nvarchar|NO', 'Events|Description|nvarchar|NO', 'Events|Date|datetime2|NO', 'Events|Location|nvarchar|NO'])
  egal('cele două tabele nu sunt legate', sql("SELECT COUNT(*) FROM sys.foreign_keys"), ['0'])

  // evenimente: adăugare, listă, afișare
  const ev = { Title: 'Hackathon FMI', Description: 'Concurs de 24 de ore', Date: '2030-11-14T10:00', Location: 'București' }
  const n = await w.post('/Events/New', ev, '/Events/New')
  egal('adăugare: redirect la listă', [n.status, n.la], [302, '/Events'])
  await w.post('/Events/New', { ...ev, Title: 'Concert de toamnă', Date: '2030-10-31T19:00' }, '/Events/New')
  egal('rândurile din bază', sql('SELECT Id, Title, CONVERT(varchar(16), Date, 120), Location FROM Events ORDER BY Id'), ['1|Hackathon FMI|2030-11-14 10:00|București', '2|Concert de toamnă|2030-10-31 19:00|București'])
  const l = await w.get('/Events/Index')
  ok('lista, ordonată după dată', /Concert de toamnă .*31\.10\.2030 19:00, București .*Hackathon FMI .*14\.11\.2030 10:00/.test(l.text), l.text)
  const s = await w.get('/Events/Show/1')
  ok('afișare', s.status === 200 && s.text.includes('Hackathon FMI') && s.html.includes('action="/Events/Delete/1"'), s.html)
  egal('id inexistent', [(await w.get('/Events/Show/99')).status, (await w.get('/Events/Edit/99')).status, (await w.post('/Events/Delete/99')).status], [404, 404, 404])

  // adăugare cu date greșite
  const gol = await w.post('/Events/New', { ...ev, Title: '' }, '/Events/New')
  ok('titlu gol: din nou formularul, fără INSERT', gol.status === 200 && gol.text.includes('Adăugare eveniment') && sql('SELECT COUNT(*) FROM Events')[0] === '2', gol.text)
  egal('dată goală: se salvează, cu valoarea implicită', [(await w.post('/Events/New', { ...ev, Date: '' }, '/Events/New')).la, sql('SELECT CONVERT(varchar(16), Date, 120) FROM Events WHERE Id > 2')], ['/Events', ['0001-01-01 00:00']])

  const cuId = await w.post('/Events/New/77', ev)
  egal('id în adresă la New: IDENTITY refuză valoarea', [cuId.status, sql('SELECT COUNT(*) FROM Events')], [200, ['3']])

  // editare
  const e = await w.get('/Events/Edit/1')
  ok('formularul de editare este completat', e.html.includes('name="Title" value="Hackathon FMI"') && e.html.includes('value="2030-11-14T10:00"') && e.html.includes('>Concurs de 24 de ore</textarea>'), e.html)
  egal('editare', (await w.post('/Events/Edit/1', { ...ev, Title: 'Hackathon "24h"', Date: '2030-11-15T09:30' }, '/Events/Edit/1')).la, '/Events')
  egal('după editare', sql('SELECT Title, CONVERT(varchar(16), Date, 120) FROM Events WHERE Id = 1'), ['Hackathon "24h"|2030-11-15 09:30'])
  ok('ghilimelele sunt codificate în atribut', (await w.get('/Events/Edit/1')).html.includes('value="Hackathon &quot;24h&quot;"'))
  egal('editare cu titlu gol: înapoi la formular, cu id', (await w.post('/Events/Edit/1', { ...ev, Title: '' }, '/Events/Edit/1')).la, '/Events/Edit/1')
  egal('nimic modificat', sql('SELECT Title FROM Events WHERE Id = 1'), ['Hackathon "24h"'])

  // ștergere
  egal('GET pe Delete nu există', (await w.get('/Events/Delete/1')).status, 404)
  egal('ștergere', (await w.post('/Events/Delete/1', {}, '/Events/Show/1')).la, '/Events')
  egal('a rămas evenimentul 2', sql('SELECT Title FROM Events WHERE Id < 3'), ['Concert de toamnă'])

  // categorii
  for (const c of ['Workshop', 'Concert']) egal('categorie nouă: ' + c, (await w.post('/Categories/New', { CategoryName: c }, '/Categories/New')).la, '/Categories')
  const lc = await w.get('/Categories/Index')
  ok('categoriile, în ordine alfabetică', /Concert .*Workshop/.test(lc.text), lc.text)
  ok('o categorie', (await w.get('/Categories/Show/1')).text.includes('Workshop'))
  ok('formularul categoriei', (await w.get('/Categories/Edit/1')).html.includes('name="CategoryName" value="Workshop"'))
  egal('editare categorie', (await w.post('/Categories/Edit/1', { CategoryName: 'Atelier' }, '/Categories/Edit/1')).la, '/Categories')
  egal('ștergere categorie', (await w.post('/Categories/Delete/2', {}, '/Categories/Show/2')).la, '/Categories')
  egal('categoriile din bază', sql('SELECT Id, CategoryName FROM Categories'), ['1|Atelier'])
  egal('categorie fără nume: nu se salvează', [(await w.post('/Categories/New', { CategoryName: '' }, '/Categories/New')).status, sql('SELECT COUNT(*) FROM Categories')], [200, ['1']])
  egal('categorie inexistentă', [(await w.get('/Categories/Show/2')).status, (await w.post('/Categories/Edit/2', { CategoryName: 'x' })).status], [404, 404])
}
