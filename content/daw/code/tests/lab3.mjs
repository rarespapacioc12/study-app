export default async ({ w, ok, egal }) => {
  const da = async (url, vrea) => { const r = await w.get(url); egal(url, [r.status, r.html], [200, vrea]) }
  const nu = async url => egal(url + ' dă 404', (await w.get(url)).status, 404)
  ok('pagina principală', (await w.get('/')).text.includes('Welcome'))

  // exercițiul 1
  await da('/concatenare/abc/def', 'abcdef')
  await da('/concatenare/12/34', '1234')
  await nu('/concatenare/abc')
  await da('/produs/6/7', '42')
  await da('/produs/6', 'Introduceți ambele valori')
  await da('/produs/100000/100000', '10000000000')
  await nu('/produs'); await nu('/produs/abc/2'); await nu('/produs/2/abc')
  await da('/operatie/7/2/plus', '7 plus 2 = 9')
  await da('/operatie/7/2/minus', '7 minus 2 = 5')
  await da('/operatie/7/2/ori', '7 ori 2 = 14')
  await da('/operatie/7/2/div', '7 div 2 = 3')
  await da('/operatie/7/0/div', 'Împărțirea la 0 nu este permisă')
  await da('/operatie/7/2/putere', 'Operație necunoscută: putere')
  await da('/operatie', 'Introduceți parametrul 1')
  await da('/operatie/7', 'Introduceți parametrul 2')
  await da('/operatie/7/2', 'Introduceți parametrul 3')
  await da('/operatie/7/plus', 'Introduceți parametrul 2')
  await da('/operatie?param2=2&op=plus', 'Introduceți parametrul 1')

  // exercițiul 2
  await da('/Students/Index', 'Afișarea tuturor studenților')
  await da('/students/all', 'Afișarea tuturor studenților')
  await da('/students/new', 'Creare student în baza de date')
  await da('/students/7', 'Afișare student cu ID: 7')
  await da('/students', 'Afișare student cu ID: ')
  await nu('/students/abc')
  await da('/students/7/edit', 'Editare student cu ID: 7')
  await da('/students/7/delete', 'Ștergere student cu ID: 7')
  await da('/Students/Edit/7', 'Editare student cu ID: 7')   // prin ruta default

  // exercițiul 3
  await da('/search/telefon/0722123456', 'Căutare pentru nr de telefon: 0722123456')
  await da('/search/telefon/07221', 'Numărul de telefon nu are suficiente cifre')
  await da('/search/telefon/072212345678', 'Numărul de telefon are prea multe cifre')
  await da('/search/telefon', 'Introduceți numărul de telefon')
  await nu('/search/telefon/07a2123456'); await nu('/search/telefon/1722123456')
  await da('/Search/NumarTelefon?telef=abc', 'Numărul de telefon nu are suficiente cifre')   // ruta default ocolește constrângerile

  // rutarea prin atribute
  await da('/studenti', 'Afișarea tuturor studenților (rute prin atribute)')
  await da('/studenti/7', 'Afișare student cu ID: 7')
  await da('/studenti/new', 'Creare student în baza de date')
  await da('/studenti/7/edit', 'Editare student cu ID: 7')
  await da('/studenti/7/delete', 'Ștergere student cu ID: 7')
  await da('/studenti/an/2', 'Studenții din anul 2')
  await da('/studenti/an', 'Studenții din anul 1')
  await nu('/studenti/an/5'); await nu('/studenti/abc'); await nu('/StudentsAttr/Index')
}
