export default async ({ w, ok, egal, sql }) => {
  egal('ambele migrații sunt aplicate', sql("SELECT SUBSTRING(MigrationId, 16, 50) FROM __EFMigrationsHistory ORDER BY MigrationId"), ['CreateStudent', 'AddAddressToStudent', 'Verificare'])
  egal('coloana nouă', sql("SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE, COLUMN_DEFAULT FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME = 'Students' AND COLUMN_NAME = 'Address'"), ["Address|nvarchar|NO|(N'')"])
  const s = { Name: 'Popescu Ana', Email: 'ana@test.com', CNP: '6050101123456', Address: 'Str. Academiei 14' }
  egal('adăugare', (await w.post('/Students/New', s, '/Students/New')).la, '/Students')
  ok('afișare', (await w.get('/Students/Show/1')).text.includes('Str. Academiei 14'))
  egal('editare', (await w.post('/Students/Edit/1', { ...s, Address: 'Bd. Unirii 1' }, '/Students/Edit/1')).la, '/Students')
  egal('în bază', sql('SELECT Name, Address FROM Students'), ['Popescu Ana|Bd. Unirii 1'])
}
