export default async ({ w, ok, egal, sql }) => {
  const s = { Name: 'Popescu Ana', Email: 'ana@test.com', CNP: '6050101123456' }
  egal('adăugare', (await w.post('/Students/New', s, '/Students/New')).la, '/Students')
  await w.post('/Students/New', { ...s, Name: 'Ionescu Dan', Email: 'dan@test.com', CNP: '5050101123456' }, '/Students/New')
  egal('în bază', sql('SELECT StudentId, Name, Email, CNP FROM Students'), ['1|Popescu Ana|ana@test.com|6050101123456', '2|Ionescu Dan|dan@test.com|5050101123456'])
  const l = await w.get('/Students')
  ok('lista, ordonată după nume', /Ionescu Dan .*Popescu Ana/.test(l.text), l.text)
  ok('afișare', (await w.get('/Students/Show/1')).text.includes('6050101123456'))
  egal('student inexistent', (await w.get('/Students/Show/9')).status, 404)
  ok('nume gol: excepție la salvare, din nou formularul', (await w.post('/Students/New', { ...s, Name: '' }, '/Students/New')).text.includes('Formular adăugare student') && sql('SELECT COUNT(*) FROM Students')[0] === '2')
  ok('formularul de editare', (await w.get('/Students/Edit/1')).html.includes('name="Name" value="Popescu Ana"'))
  egal('editare', (await w.post('/Students/Edit/1', { ...s, Name: 'Pop Ana' }, '/Students/Edit/1')).la, '/Students')
  egal('editare greșită', (await w.post('/Students/Edit/1', { ...s, Name: '' }, '/Students/Edit/1')).la, '/Students/Edit/1')
  egal('ștergere', (await w.post('/Students/Delete/2', {}, '/Students/Show/2')).la, '/Students')
  egal('la final', sql('SELECT Name FROM Students'), ['Pop Ana'])
}
