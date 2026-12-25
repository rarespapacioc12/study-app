export default async ({ w, ok, egal }) => {
  const da = async (url, vrea) => { const r = await w.get(url); egal(url, [r.status, r.html], [200, vrea]) }
  const nu = async url => egal(url + ' dă 404', (await w.get(url)).status, 404)

  const p = await w.get('/Products/Index')
  ok('produsele, în layout', /Lista de Produse Produs1 Descriere produs 1 350 Produs2 Descriere produs 2 550 Produs3 Descriere produs 3 150/.test(p.text) && p.text.includes('Privacy'), p.text)
  await da('/Products/Adauga', 'Produse în listă: 4')
  await da('/Products/Numar', 'Produse în listă: 3')

  await da('/', 'Hello Everyone ')
  await da('/Students/Index', 'Hello Everyone ')
  await da('/Students/Index/students', 'Hello students ')
  await da('/Students/Index/students/123', 'Hello students id = 123')
  await da('/Students/Index?id=7', 'Hello Everyone id = 7')
  await da('/Students/Index/ana/3?id=7&name=dan', 'Hello ana id = 3')   // ruta are prioritate față de query string
  await nu('/Test/Index')

  await da('/users', 'Hello world!!! ')
  await da('/users/Students/Index/abc', 'Hello abc ')
  await da('/users/Ana/5', 'Hello Ana id = 5')
  ok('/Home/Page', (await w.get('/Home/Page')).text.includes('Welcome'))
  ok('/Home/Page/Home/Privacy', (await w.get('/Home/Page/Home/Privacy')).text.includes('Privacy Policy'))
  await da('/Home/Page/Students/Index', 'Hello  ')
  await nu('/Home/Page/Users/Read')

  await da('/Verify/10', '10'); await da('/Verify/100', '100')
  ok('int este trimis ca JSON', (await w.get('/Verify/50')).antete.get('content-type').startsWith('application/json'))
  await nu('/Verify/9'); await nu('/Verify/101'); await nu('/Verify/abc')
  await da('/VerifyDigits/123', 'VerifyDigits 123')
  await nu('/VerifyDigits/12abc')
  await da('/VerifyDigits/99999999999', 'VerifyDigits 0')   // doar cifre, dar prea mare pentru int

  await da('/evenimente', 'Lista tuturor evenimentelor')
  await da('/evenimente/5', 'Afișarea evenimentului cu ID: 5')
  await da('/evenimente/new', 'Formular pentru un eveniment nou')
  await da('/evenimente/categorie/concert', 'Evenimentele din categoria: concert')
  await da('/calendar', 'Calendarul evenimentelor')
  await nu('/evenimente/abc'); await nu('/evenimente/calendar'); await nu('/Events/Index')
  egal('POST /calendar', (await w.cere('POST', '/calendar')).status, 200)
  egal('POST /evenimente', (await w.cere('POST', '/evenimente')).status, 405)

  const css = /href="(\/css\/site\.[^"]+)"/.exec(p.html)?.[1]
  const c = await w.get(css), gz = await fetch(new URL(css, w.base), { headers: { 'accept-encoding': 'gzip' } })
  egal('fișierul CSS, cu hash în URL și comprimat', [css.replace(/v=.*/, 'v=HASH'), c.status, gz.headers.get('content-encoding')], ['/css/site.css?v=HASH', 200, 'gzip'])
}
