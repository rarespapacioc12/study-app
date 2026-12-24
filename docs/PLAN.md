# Plan (Faza 1)

## Arhitectură
React + TypeScript + Vite, fără backend, offline (PWA). Progres în IndexedDB. Rutare pe hash, ca build-ul să meargă din orice folder.

```
study-app/
  content/<materie>/
    subject.json          titlu, capitole, subiecte, fișiere sursă
    guide/<capitol>.md    study guide
    questions/<capitol>.json
    exercises/<lab>.json
    code/                 surse rulabile, incluse în exerciții
    map.json              legături curs <-> laborator
    glossary.json
    issues.json           greșeli găsite în materiale
  src/                    aplicația (nu conține nimic specific unei materii)
  scripts/                validare, duplicate, export fără cheie, rulare cod
  tests/
```

O materie nouă înseamnă un folder nou în `content/`; aplicația o descoperă la build. Fiecare capitol se încarcă separat, la cerere.

## Schema unei întrebări
| Câmp | Regulă |
|---|---|
| `id` | stabil, ex. `pf-c06-0012`; nu se refolosește |
| `subject`, `chapter`, `topic` | trebuie să existe în `subject.json` |
| `difficulty` | `usor`, `mediu`, `greu` (aprox. 30/50/20) |
| `kind` | `concept`, `aplicare`, `calcul`, `cod`, `greseala`, `comparatie`, `scenariu` |
| `answerType` | `single` sau `multiple` |
| `prompt` | Markdown, cu cod și formule |
| `options[]` | `{ id, text, correct, explanation }`; explicația e obligatorie pentru fiecare variantă |
| `refs[]` | `{ source, page }`; sursa și pagina sunt verificate cu numărul real de pagini |
| `verification` | `{ blind: bool, executed: bool }` |

## Schema unui exercițiu
`id`, `source` (referință), `statement`, `concepts[]` (linkuri în ghid), `hints[]`, `approach`, `steps[]` (`text` și `why`), `code` (fișier din `code/`), `result`, `check`, `status` (`verificat` sau `neverificat` cu `reason`).

## Scor pe subiect
- Fiecare răspuns are ponderea `dificultate × recență`: ușor 1, mediu 1.5, greu 2; recența se înjumătățește la fiecare 20 de răspunsuri mai noi din același subiect.
- Scor = suma ponderilor corecte / suma tuturor ponderilor.
- Sub 5 răspunsuri pe subiect sau 10 pe capitol: „date insuficiente”.
- Întrebările greșite intră în repetiție spațiată: 1, 3, 7, 16, 35 de zile; o greșeală readuce intervalul la 1.

## Ordinea materiilor
PF (pilot), apoi AF, SO, SABD, DAW, PS. PS e ultima, pentru că toate cursurile sunt scrise de mână și cer transcriere atentă.

## Pilot: PF
| Cap. | Conținut | Curs | Laborator | Țintă 1000 | Pilot 100 |
|---|---|---|---|---|---|
| 1 | Paradigma funcțională, legări, `let`/`where` | C01 | Lab 0–1 | 45 | 5 |
| 2 | Tipuri, funcții, recursivitate, pattern matching | C02 | Lab 2 | 80 | 8 |
| 3 | Liste, selecție, lazy, operatori | C02 | Lab 3 | 100 | 10 |
| 4 | Lambda, currying, compunere, `$` | C03 | Lab 4 | 70 | 7 |
| 5 | `map` și `filter` | C03 | Lab 4 | 75 | 7 |
| 6 | `foldr` și `foldl` | C03–C04 | Lab 5 | 85 | 9 |
| 7 | Tipuri de date algebrice | C05 | Lab 6–8 | 90 | 9 |
| 8 | Clase de tipuri | C06 | Lab 7–10 | 90 | 9 |
| 9 | Functori | C07 | Lab 11 | 70 | 7 |
| 10 | Functori aplicativi | C07 | – | 55 | 5 |
| 11 | Semigrupuri și monoizi | C08 | – | 60 | 6 |
| 12 | Foldable | C08 | – | 45 | 4 |
| 13 | Monade și notația `do` | C09 | – | 60 | 6 |
| 14 | Maybe, Either, listă, Writer, Reader | C10 | – | 75 | 8 |

Verificare la 500 de întrebări: dacă lotul nou produce prea multe cvasi-duplicate, ne oprim și propunem un total mai mic.

Rezultat: la 501 întrebări, ideile distincte rămase erau estimate la 70–110. Lotul final a adus totalul la 608.

## Greșeli găsite în materialele PF (confirmate; lista actuală este în `content/pf/issues.json`)
| Referință | Problemă |
|---|---|
| Curs 3, slide 42; Curs 4, slide 11 | `concat :: [Int] -> Int` ar trebui să fie `[[a]] -> [a]` |
| Curs 5, slide 23 | în `lastName`, tiparul `Person` are 6 câmpuri în loc de 5 |
| Curs 7, slide 9 | `instance Functor (->) t` ar trebui să fie `Functor ((->) t)` |
| Curs 9, slide 10 | `(Just x+1)` ar trebui să fie `Just (x+1)` |
| Curs 9, slide 11 | etichetele „la dreapta” și „la stânga” sunt inversate |
| Curs 10, slide 23 | `return = Reader const` ar trebui să fie `Reader . const` |

Convenție: numărul din referință este pagina din PDF, nu numărul tipărit pe slide.

## Fișiere excluse
- `DAW/Laboratoare/Laborator_5.pdf` (duplicat al `Laborator_5-1.pdf`)
- `PS/Proiect/` (proiect personal și copii ale cursurilor)
- `DAW/Proiecte_Laborator.pdf`, `DAW/Raport Recipe Box*.docx`
- `PS/curs_ps.pdf`: notițe personale, doar sursă secundară
- PF Curs 1, slide-urile 3–10 și Curs 10, slide 2 (administrativ)

## Goluri în materiale (confirmate de utilizator)
PS Curs 7 și fișa lui; SO capitolul 1; DAW Lab 1; scripturile SQL de la SABD; enunțurile celor mai multe probleme de laborator de la AF. `PF/Lab 12/main.hs` rezolvă Lab 11, deci nu lipsește un enunț.
