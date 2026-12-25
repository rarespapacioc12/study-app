export default async ({ w, ok, egal }) => {
  // Student
  const st = d => w.post('/Students/New', { Name: 'Ana', Email: 'ana@fmi.ro', CNP: '2990101123456', Address: 'FMI', ...d }, '/Students/New')
  egal('student valid', (await st()).text, 'Studentul Ana este valid')
  const gol = (await st({ Name: '', Email: '', CNP: '', Address: '' })).text
  ok('student gol', ['Numele studentului este obligatoriu', 'Câmpul e-mail este obligatoriu', 'CNP-ul este obligatoriu', 'Adresa este obligatorie'].every(m => gol.includes(m)), gol)
  const gresit = (await st({ Email: 'ana', CNP: '123', Address: 'x'.repeat(51) })).text
  ok('student greșit', ['Adresa de e-mail nu este validă', 'Lungimea minimă trebuie să fie de 13', 'Adresa nu poate avea mai mult de 50'].every(m => gresit.includes(m)), gresit)
  ok('CNP prea lung', (await st({ CNP: '1'.repeat(14) })).text.includes('Lungimea maximă trebuie să fie de 13'))

  // sumarul
  const s = (await w.post('/Sumar', { Title: '' }, '/Sumar')).html
  const li = id => { const i = s.indexOf(`<div id="${id}">`), j = s.indexOf(id === 'none' ? '<label' : '<h5>', i); return [...s.slice(i, j).matchAll(/<li>([^<]+)</g)].map(m => m[1]) }
  egal('ModelOnly', li('modelonly'), ['Titlul trebuie completat'])
  egal('All', li('all'), ['Titlul este obligatoriu', 'Titlul trebuie completat'])
  egal('None', li('none'), [])

  // antiforgery
  const p = (await w.get('/Atac')).html, form = id => new RegExp(`<form id="${id}"[\\s\\S]*?</form>`).exec(p)[0]
  egal('formularele cu token', ['a', 'b', 'c', 'd', 'e'].filter(x => form(x).includes('__RequestVerificationToken')), ['a', 'c', 'd'])
  egal('POST de pe alt site, cu filtru', (await w.nou().post('/Atac/Delete/3')).status, 400)
  egal('același POST, fără protecție', (await w.nou().post('/Atac/DeleteFaraProtectie/3')).text, 'Evenimentul 3 a fost șters')
  egal('din pagina aplicației', (await w.post('/Atac/Delete/1', {}, '/Atac')).text, 'Evenimentul 1 a fost șters')
  egal('formularul B, fără token', (await w.post('/Atac/Delete/2', {}, '/Atac')).status, 400)

  // id-ul: în adresă sau ascuns
  const e = (await w.get('/Editare/Edit/10')).html
  egal('adresele', ['adresa', 'ascuns', 'curat'].map(i => new RegExp(`<form id="${i}"[^>]*action="([^"]*)"`).exec(e)[1]), ['/Editare/Edit/10', '/Editare/Edit/10', '/Editare/Edit'])
  egal('id ascuns, adresă curată', (await w.post('/Editare/Edit', { Id: '10' }, '/Editare/Edit/10')).text, 'adresa /Editare/Edit, id = 10, articol.Id = 10')
  egal('id schimbat de utilizator', (await w.post('/Editare/Edit/10', { Id: '7' }, '/Editare/Edit/10')).text, 'adresa /Editare/Edit/10, id = 7, articol.Id = 7')

  // sursele
  const json = u => w.cere('POST', u, '{"title":"Bun"}', { 'content-type': 'application/json' }), f = () => new URLSearchParams({ Title: 'Bun' })
  egal('FromBody cu JSON', (await json('/Surse/Corp')).text, 'Bun')
  egal('FromBody cu formular', (await w.cere('POST', '/Surse/Corp', f())).status, 415)
  egal('JSON fără FromBody', (await json('/Surse/Implicit')).text, 'Id = 0, Title =')
  egal('FromForm ignoră ruta', (await w.cere('POST', '/Surse/Formular/5', f())).text, 'Id = 0, Title = Bun')
  egal('fără atribut, ruta ajunge în Id', (await w.cere('POST', '/Surse/Implicit/5', f())).text, 'Id = 5, Title = Bun')
  egal('FromQuery', (await w.get('/Surse/Interogare/1?id=2')).text, 'id = 2')
  egal('FromRoute', (await w.get('/Surse/Ruta/1?id=2')).text, 'id = 1')
  egal('FromHeader', (await w.cere('GET', '/Surse/Antet', undefined, { 'X-Cheie': 'abc' })).text, 'cheie = abc')
  egal('FromServices', (await w.get('/Surse/Serviciu')).text, 'mediu = Development')
}
