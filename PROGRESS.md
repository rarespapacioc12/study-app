# Progres

## Stare
- [x] Faza 0: inventar (confirmat)
- [x] Faza 1: plan (`docs/PLAN.md`)
- [x] Faza 2: pilot PF, testat și acceptat de utilizator; interfața a fost apoi modernizată la cererea lui
- [ ] Faza 3: scalare
- [ ] Faza 4: verificare finală

## Întrebări
| Materie | Validate | Țintă |
|---|---|---|
| PF | 608 | lot final; materialul nu permite 1000 fără repetări (total acceptat de utilizator) |
| AF | 704 | lotul 1 gata, toate capitolele; un lot 2 (70–105 întrebări) rămâne opțional |
| SO | 777 | lotul 1 gata, toate capitolele; un lot 2 (70–108 întrebări) rămâne opțional |
| SABD | 747 | lotul 1 gata, total acceptat de utilizator; un lot 2 (80–115 întrebări) rămâne opțional |
| DAW | 795 | lotul 1 gata, total acceptat de utilizator; un lot 2 (80–120 întrebări) rămâne opțional |
| PS | 709 | lotul 1 gata, toate capitolele; un lot 2 (70–100 întrebări) rămâne opțional |

## Pilot PF: ce s-a verificat
- 14 capitole de ghid, 135 de exerciții, 100 de întrebări (30 ușoare, 50 medii, 20 grele).
- Cod: 12 fișiere, 132 de teste, GHC 9.6.7. Întrebări și exemple din ghid: 218 verificări GHC.
- A doua rezolvare fără cheie: 100/100, apoi 8/8 pentru întrebările reformulate.
- Referințele au fost comparate cu textul paginilor citate, nu doar cu numărul de pagini.
- Browser (Chrome): 160 de pagini pe desktop, 37 pe ecran de telefon, teste, examen, backup, resetare, offline.
- Neverificat prin rulare: `pf-l0-2` (sesiune GHCi interactivă).

## PF, loturile 2 și 3: ce s-a verificat
- 508 întrebări noi (401 + 107). Total: 183 ușoare, 300 medii, 125 grele.
- Pe capitole: 01: 28, 02: 51, 03: 61, 04: 42, 05: 44, 06: 52, 07: 57, 08: 57, 09: 40, 10: 32, 11: 37, 12: 28, 13: 36, 14: 43.
- Toate au fost citite integral și rezolvate a doua oară fără cheie. O singură nepotrivire (`pf-c07-0055`): greșeala rezolvitorului, confirmată cu GHC și de o rezolvare nouă.
- 1216 verificări GHC pentru întrebări și ghid. Browser: 33/33.
- Autorii lotului 3 estimează că ar mai fi loc de cel mult 10–20 de întrebări distincte pe toată materia.
- Perechile semnalate ca asemănătoare la validare au fost comparate: folosesc același cod, dar testează idei diferite.

## AF, ghid și exerciții: ce s-a verificat
- 18 capitole de ghid, 220 de exerciții, 177 de termeni în glosar, 57 de greșeli semnalate în materiale și în programele de laborator.
- Cod: 161 de programe C++ (g++ 14), 430 de teste, majoritatea cu comparație prin forță brută. Exemple din ghid: 184 de verificări în Python.
- Exercițiile fără cod (demonstrații, întrebări teoretice) apar ca „neverificat prin rulare”.
- Toate capitolele și exercițiile au fost recitite integral.
- Browser: 331 de vizite de pagini, desktop și telefon, fără erori; desenele din ghid au fost privite unul câte unul.
- Enunțurile problemelor de laborator lipsesc din materiale: sunt reconstruite din programe și din exemplele de test și marcate așa.
- `af-s1-loopover` tratează doar cerința 1; cerința 2 este neterminată în programul original.

## AF, întrebări, lotul 1: ce s-a verificat
- 704 întrebări: 205 ușoare, 360 medii, 139 grele, în toate cele 18 capitole.
- Toate au fost citite și rezolvate a doua oară fără cheie: 704 din 704 coincid. Enunțurile semnalate ca neclare au fost precizate.
- 853 de verificări rulate pentru întrebări și ghid, fără erori.
- Browser: fiecare întrebare, desktop și telefon. Reparat: rândul cu referințe ieșea din ecran pe telefon.

## SO, ghid și exerciții: ce s-a verificat
- 16 capitole de ghid, 259 de exerciții, 259 de termeni în glosar, 91 de greșeli semnalate în materiale.
- Cod: 186 de programe C (gcc 14, Linux, în container), 372 de teste. Numerele și tabelele din ghid: 221 de verificări.
- Toate ghidurile și exercițiile au fost recitite integral.
- 37 exerciții apar ca „neverificat”: întrebări teoretice, codul de kernel OpenBSD (doar funcțiile lui, pe o simulare) și gdb.
- Codul Java, Windows și Mach din curs este explicat, dar nu a fost rulat. SCHED_FIFO nu a putut fi pornit în container (cere privilegii).
- Browser: 26 de pagini de bază pe desktop și telefon, toate exercițiile pe desktop și fiecare al patrulea pe telefon, fără erori. Reparat: capitolul 11 bloca browserul (o expresie regulată din `displayMath` devenea exponențială la rânduri cu multe spații la început); există test.

## SO, întrebări: ce s-a verificat
- 777 de întrebări: 223 ușoare, 410 medii, 144 grele. Pe capitole, 01–16: 45, 40, 55, 60, 29, 55, 49, 49, 45, 55, 45, 49, 50, 50, 55, 46.
- Toate au fost citite și rezolvate a doua oară fără cheie: 777 din 777 coincid. Enunțurile semnalate ca neclare au fost precizate după aceea.
- 713 verificări rulate pentru întrebări și ghid, fără erori. Întrebările conceptuale au fost judecate doar prin raționament.
- Browser: fiecare întrebare, desktop și telefon, fără erori.
- Loc estimat de autori: încă 70–108 întrebări fără repetări.

## SABD, ghid și exerciții: ce s-a verificat
- 15 capitole de ghid, 318 exerciții (toate cele 301 sarcini din laboratoare, inclusiv temele), 197 de termeni în glosar, 34 de greșeli semnalate în materiale.
- Cod: 307 programe SQL și PL/SQL, toate cu ieșirea comparată; ghid: 532 de verificări. Rulare în Oracle Database Free 26ai (`scripts/oracle.ts`), în container local.
- Materia este pentru Oracle 19c. Nimic nu a fost rulat pe 19c; diferențele cunoscute sunt marcate „Completare”, iar răspunsul este cel pentru 19c.
- Toate ghidurile și exercițiile au fost recitite integral.
- 6 exerciții apar ca „neverificat”: interfața SQL Developer, întrebările deschise din introducere și temele de lectură.
- Scripturile profesorului (`hr_create.sql`, `01_init_tabele.sql`, `02_verificare.sql`) lipsesc. Schema HR vine din exemplele publice Oracle; copiile `_pnu` sunt reconstruite, iar rândurile din `projects` și `works_on` sunt inventate, deci rezultatele care depind de ele pot diferi la laborator.
- Neverificate prin rulare: afișarea în SQL Developer și AUTHID între doi utilizatori.
- Browser: 25 de pagini de bază pe desktop și telefon, toate exercițiile pe desktop și fiecare al patrulea pe telefon. Reparat: numele lungi ieșeau din desenul arborilor.

## SABD, întrebări: ce s-a verificat
- 747 de întrebări: 199 ușoare, 404 medii, 144 grele. Pe capitole, 01–15: 30, 77, 44, 52, 54, 47, 42, 40, 65, 53, 50, 47, 54, 47, 45.
- Toate au fost citite și rezolvate a doua oară fără cheie: 747 din 747 coincid. După aceea au fost precizate 8 formulări și două explicații.
- 1102 verificări rulate, pentru 608 întrebări, fără erori. Celelalte 139 (conceptuale, mai mulți utilizatori, două sesiuni) au fost judecate doar prin raționament.
- Corectat în ghid: la `CAST(MULTISET(...))` constructorul de obiect nu este obligatoriu (07); codul departamentului luat din `d` este refuzat doar în 19c (03). `CARDINALITY` pe o colecție vidă dă 0 la rulare, deși documentația anunță NULL (07).
- Browser: fiecare întrebare, desktop și telefon, fără erori.
- Loc estimat de autori: încă 80–115 întrebări fără repetări.

## DAW, ghid și exerciții: ce s-a verificat
- 20 de capitole de ghid, 214 exerciții, 250 de termeni în glosar, 24 de greșeli semnalate în materiale.
- Cod: 48 de programe .NET 10 (cu SQL Server 2022 unde este nevoie), 604 teste. Exemple din ghid: 464 de verificări rulate.
- Toate ghidurile și exercițiile au fost recitite integral.
- 13 exerciții apar ca „neverificat”: teorie, pași din Visual Studio, întrebări deschise de design.
- Reparat în etapele EventHub: câmpuri care se puteau completa direct din cerere (over-posting) și linkul „Înapoi la eveniment” după o editare nevalidă; există teste.
- Browser: 30 de pagini de bază pe desktop și telefon, toate exercițiile pe desktop și fiecare al patrulea pe telefon. Reparat: trei exerciții nu se deschideau, fiindcă fișierele `.sql` din subfoldere nu erau încărcate; `validate` verifică acum extensia.
- Neverificat: ferestrele din Visual Studio, LocalDB, `dotnet aspnet-codegenerator` pentru Register, aspectul în browser al editorului Summernote, al fonturilor și al footerului, un API AI real (doar răspunsuri false).

## DAW, întrebări: ce s-a verificat
- 795 de întrebări: 237 ușoare, 416 medii, 142 grele. Pe capitole, 01–20: 24, 55, 55, 25, 50, 44, 43, 41, 29, 49, 41, 36, 45, 50, 38, 35, 45, 40, 20, 30.
- Toate au fost citite și rezolvate a doua oară fără cheie: 795 din 795 coincid. După aceea au fost precizate 21 de enunțuri sau explicații; la una (04, `/Views/Products/Index.cshtml`) motivul din răspuns era greșit.
- 732 de verificări rulate, pentru 600 de întrebări, fără erori. Celelalte 195 (conceptuale, design, CSS și JavaScript în browser, scenarii CSRF) au fost judecate doar prin raționament.
- Autentificarea din verificările capitolului 17 folosește un cookie de test, nu paginile Identity. Nicio cerere nu a ajuns la un API AI real.
- Completat în ghid (20): fără `HttpClient` înregistrat, aplicația nu pornește în Development; confirmat prin rulare.
- Browser: fiecare întrebare, desktop și telefon (1590 de afișări), fără erori.
- Loc estimat de autori: încă 80–120 de întrebări fără repetări.

## PS, ghid și exerciții: ce s-a verificat
- 16 capitole de ghid, 100 de exerciții, 98 de termeni în glosar, 18 greșeli semnalate în materiale.
- Cod: 100 de programe Python, 669 de teste (calcul exact, enumerare sau simulare). Numerele și tabelele din ghid: 191 de verificări.
- Toate ghidurile și exercițiile au fost recitite integral, iar calculele-cheie refăcute.
- Browser: 26 de pagini de bază pe desktop și telefon, toate exercițiile pe desktop și fiecare al patrulea pe telefon, fără erori; cele 22 de grafice au fost privite unul câte unul. Reparat: blocurile `grafic` erau trimise la componenta de grafuri și opreau pagina.
- Lipsesc din materiale: Cursul 7 și fișa lui, enunțul Laboratorului 1 (reconstruit din program și marcat așa).
- `l10-integrale` și `l11-integrale` rulează 20–30 de secunde: enunțul cere 1000 de repetări.

## PS, întrebări: ce s-a verificat
- 709 întrebări: 193 ușoare, 377 medii, 139 grele. Pe capitole, 01–16: 38, 39, 43, 45, 44, 48, 42, 45, 50, 45, 46, 47, 45, 46, 41, 45.
- Toate au fost citite și rezolvate a doua oară fără cheie: 709 din 709 coincid. Trei întrebări din 05 au fost scoase, fiindcă repetau idei din 02; 14 enunțuri sau explicații au fost precizate.
- 657 de verificări rulate, pentru 651 de întrebări, fără erori. Celelalte 58 (definiții, pași de demonstrație, interpretări) au fost judecate doar prin raționament.
- Browser: fiecare întrebare, desktop și telefon (1418 afișări), fără erori după repararea unei formule prea late (13) și a unor ghilimele dintr-o formulă (02).
- Loc estimat de autori: încă 70–100 de întrebări fără repetări.

## Urmează
PS: acceptul utilizatorului pentru 709 întrebări, apoi Faza 4 (verificarea finală). Opțional, lotul 2 la AF (loc estimat de autori: încă 70–105 întrebări), la SO (70–108), la SABD (80–115), la DAW (80–120) și la PS (70–100). Fiecare: ghid, exerciții, întrebări, după același proces ca la PF.

## Probleme deschise
- DAW: SDK-ul .NET 10 este în `D:\Unelte\dotnet10`, pachetele în `D:\Unelte\nuget`; baza de date este SQL Server 2022, în containerul `study-mssql`.
