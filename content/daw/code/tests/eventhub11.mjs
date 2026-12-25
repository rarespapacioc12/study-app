export default async ({ w, ok, egal, sql }) => {
  egal('coloanele noi', sql("SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME='Reviews' AND COLUMN_NAME LIKE 'Sentiment%' ORDER BY COLUMN_NAME"), ['SentimentAnalyzedAt|datetime2|YES', 'SentimentConfidence|float|YES', 'SentimentLabel|nvarchar|YES'])
  const admin = await w.nou().login('admin@test.com', 'Admin1!'), user = await w.nou().login('user@test.com', 'User1!')
  sql("INSERT Categories(CategoryName) VALUES ('Concert'); INSERT Events(Title,Description,Date,Location,CategoryId,Image) VALUES ('Concert mare','Text','2030-01-01','Parc',1,'')")
  egal('fără cheie API, recenzia se salvează', (await user.post('/Events/Show/1', { Content: 'Foarte bun' }, '/Events/Show/1')).la, '/Events/Show/1')
  egal('fără etichetă', sql('SELECT Content, SentimentLabel, SentimentConfidence FROM Reviews'), ['Foarte bun|NULL|NULL'])
  ok('Admin nu vede nicio etichetă', !(await admin.get('/Events/Show/1')).html.includes('badge'))
  sql("UPDATE Reviews SET SentimentLabel='positive', SentimentConfidence=0.85, SentimentAnalyzedAt=GETDATE()")
  const h = await admin.get('/Events/Show/1')
  ok('Admin vede eticheta', /badge bg-success/.test(h.html) && /positive \(85\s?%\)/.test(h.text), h.text)
  ok('User nu o vede', !(await user.get('/Events/Show/1')).html.includes('badge'))
  egal('editarea fără cheie șterge eticheta veche', [(await user.post('/Reviews/Edit/1', { Content: 'Slab' }, '/Reviews/Edit/1')).la, sql('SELECT Content, SentimentLabel FROM Reviews')], ['/Events/Show/1', ['Slab|NULL']])
}
