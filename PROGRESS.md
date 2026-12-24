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
| PF | 501 | cât permite materialul, fără repetări (estimat 580–600) |
| AF, SO, SABD, DAW, PS | 0 | 1000 fiecare sau cât permite materialul |

## Pilot PF: ce s-a verificat
- 14 capitole de ghid, 135 de exerciții, 100 de întrebări (30 ușoare, 50 medii, 20 grele).
- Cod: 12 fișiere, 132 de teste, GHC 9.6.7. Întrebări și exemple din ghid: 218 verificări GHC.
- A doua rezolvare fără cheie: 100/100, apoi 8/8 pentru întrebările reformulate.
- Referințele au fost comparate cu textul paginilor citate, nu doar cu numărul de pagini.
- Browser (Chrome): 160 de pagini pe desktop, 37 pe ecran de telefon, teste, examen, backup, resetare, offline.
- Neverificat prin rulare: `pf-l0-2` (sesiune GHCi interactivă).

## Urmează
După acordul utilizatorului: restul PF până la 1000 (sau cât permite materialul), apoi AF, SO, SABD, DAW, PS.

## Probleme deschise
- Mediile de rulare pentru SABD (Oracle), SO (Linux) și DAW (.NET 10) nu sunt pregătite.
