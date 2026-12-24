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
| SO | 0 | ghid și exerciții în lucru |
| SABD, DAW, PS | 0 | 1000 fiecare sau cât permite materialul |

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

## Urmează
Un eventual lot 2 la AF (loc estimat de autori: încă 70–105 întrebări), apoi SO, SABD, DAW, PS. Fiecare: ghid, exerciții, întrebări, după același proces ca la PF.

## Probleme deschise
- Mediile de rulare pentru SABD (Oracle), SO (Linux) și DAW (.NET 10) nu sunt pregătite.
