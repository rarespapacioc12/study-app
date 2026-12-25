import { readFileSync } from 'node:fs'
const fisier = readFileSync(new URL('../eventhub6linq/Data/date.sql', import.meta.url), 'utf8')
const bloc = n => fisier.split(`-- #region ${n}`)[1].split('-- #endregion')[0]

export default async ({ w, ok, egal, sql }) => {
  const j = async a => { const r = await w.get('/Cereri/' + a); try { return JSON.parse(r.html) } catch { return r.html } }

  egal('tabelele după migrații', sql(bloc('tabele')), ['__EFMigrationsHistory', 'AspNetRoleClaims', 'AspNetRoles', 'AspNetUserClaims', 'AspNetUserLogins', 'AspNetUserRoles', 'AspNetUsers', 'AspNetUserTokens', 'Categories', 'Events', 'Reviews'])

  // contul: fără confirmare, autentificarea nu reușește
  const r = await w.post('/Identity/Account/Register', { 'Input.Email': 'student@example.com', 'Input.Password': 'Parola1!', 'Input.ConfirmPassword': 'Parola1!' }, '/Identity/Account/Register')
  egal('contul neconfirmat', sql(bloc('cont')), ['student@example.com|student@example.com|0'])
  const l = await w.nou().post('/Identity/Account/Login', { 'Input.Email': 'student@example.com', 'Input.Password': 'Parola1!', 'Input.RememberMe': 'false' }, '/Identity/Account/Login')
  ok('neconfirmat: autentificare refuzată', l.status === 200 && l.text.includes('Invalid login attempt.'), l.text)
  const conf = await w.get(r.la)
  await w.get(/id="confirm-link" href="([^"]+)"/.exec(conf.html)[1].replaceAll('&amp;', '&'))
  egal('contul confirmat', sql(bloc('cont')), ['student@example.com|student@example.com|1'])
  const parola = sql('SELECT PasswordHash FROM AspNetUsers')[0]
  ok('parola nu este păstrată în clar', !parola.includes('Parola1!') && parola.length > 60, parola)

  // ordinea inserării: fără categorie, evenimentul este respins
  let eroare = ''
  try { sql("INSERT INTO Events (Title, Description, Date, Location, CategoryId) VALUES (N'x', N'x', '2026-01-01', N'x', 1)") } catch (e) { eroare = String(e) }
  ok('eveniment fără categorie: conflict cu cheia externă', eroare.includes('FK_Events_Categories_CategoryId'), eroare)
  // încercarea respinsă a consumat Id-ul 1: tabelul se golește și numerotarea pornește de la început
  sql('TRUNCATE TABLE Reviews; DELETE FROM Events; DBCC CHECKIDENT (Events, RESEED, 0) WITH NO_INFOMSGS')
  sql(bloc('date'))
  egal('datele', sql('SELECT Id, CategoryName FROM Categories'), ['1|Hackathon', '2|Workshop', '3|Concert'])
  egal('evenimentele', sql('SELECT Id, CategoryId, Title FROM Events'), ['1|1|Hackathon FMI 2026', '2|2|Workshop ASP.NET Core MVC', '3|2|Workshop Git și GitHub'])

  const c = await j('Categorie')
  egal('primul eveniment, cu categoria lui', c[0], { id: 1, title: 'Hackathon FMI 2026', description: 'Maraton de programare', date: '2026-11-14T10:00:00', location: 'FMI', categoryId: 1, category: { id: 1, categoryName: 'Hackathon', events: [null] }, reviews: [] })
  egal('al treilea: categoria îl conține și pe al doilea', c[2].category.events.map(e => e && e.id), [2, null])

  const rec = [{ reviewContent: 'Organizare foarte bună', reviewDate: '2026-11-15T12:00:00' }, { reviewContent: 'Teme interesante', reviewDate: '2026-11-15T18:30:00' }]
  egal('recenzii', await j('Recenzii'), [
    { eventTitle: 'Hackathon FMI 2026', categoryTitle: 'Hackathon', reviews: rec },
    { eventTitle: 'Workshop ASP.NET Core MVC', categoryTitle: 'Workshop', reviews: [] },
    { eventTitle: 'Workshop Git și GitHub', categoryTitle: 'Workshop', reviews: [] }])
  const s = await j('FaraCategorie')
  ok('Include este ignorat la proiecție', !s.includes('Categories') && s.includes('LEFT JOIN [Reviews]'), s)
  egal('grupare', await j('Grupare'), [{ categoryId: 1, categoryName: 'Hackathon', eventsCount: 1 }, { categoryId: 2, categoryName: 'Workshop', eventsCount: 2 }])
  const t = await j('Toate')
  egal('toate categoriile', t.map(x => [x.categoryName, x.eventsCount, x.categoryEvents.length]), [['Hackathon', 1, 1], ['Workshop', 2, 2], ['Concert', 0, 0]])
  egal('evenimentele din Workshop', t[1].categoryEvents, [{ eventTitle: 'Workshop ASP.NET Core MVC', eventDate: '2026-11-05T16:00:00' }, { eventTitle: 'Workshop Git și GitHub', eventDate: '2026-12-03T16:00:00' }])

  // Lab 6, fără validare: titlul gol ajunge la baza de date, care îl respinge
  const n = await w.post('/Events/New', { Title: '', Description: 'd', Date: '2030-01-01T10:00', Location: 'l', CategoryId: '1' }, '/Events/New')
  egal('titlu gol: înapoi la formular', [n.status, n.la], [302, '/Events/New'])
  egal('niciun eveniment nou', sql('SELECT COUNT(*) FROM Events'), ['3'])
}
