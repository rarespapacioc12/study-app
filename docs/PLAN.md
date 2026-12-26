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

## SO
Cursul începe cu capitolul 2 (capitolul 1 lipsește din materiale). Programele sunt C, rulate pe Linux în container; codul de kernel OpenBSD nu poate fi rulat și este marcat „neverificat”.

| Cap. | Conținut | Curs (capitol: slide-uri) | Laborator |
|---|---|---|---|
| 1 | Servicii și apeluri de sistem | 2: 1–31 | Lab 1, Lab 2 |
| 2 | Structura, pornirea și depanarea SO | 2: 32–60 | Lab 1 |
| 3 | Procese | 3: 1–28 | Lab 4 |
| 4 | Comunicarea între procese | 3: 29–71 | Lab 6, Lab 7, Lab 8 |
| 5 | Un apel de sistem nou în kernel | 2: 16–19 | Lab 3 |
| 6 | Fire de execuție și semnale | 4 | Lab 5, Lab 9 |
| 7 | Algoritmi de planificare CPU | 5: 1–36 | – |
| 8 | Planificare: multiprocesor, timp real, sisteme reale | 5: 37–80 | – |
| 9 | Secțiunea critică și suportul hardware | 6: 1–33 | Lab 10 |
| 10 | Semafoare, monitoare, variabile condiție | 6: 34–59 | Lab 10, Lab 11 |
| 11 | Probleme clasice de sincronizare | 7 | Lab 10, Lab 11 |
| 12 | Deadlock | 8 | – |
| 13 | Memoria principală | 9: 1–38 | – |
| 14 | Tabele de pagini, swapping, arhitecturi | 9: 39–67 | – |
| 15 | Memoria virtuală și înlocuirea paginilor | 10: 1–47, 82–83 | – |
| 16 | Alocarea cadrelor, thrashing, memoria kernelului | 10: 48–81, 84–86 | – |

## SABD
Cursurile 0–2 sunt doar imagini, citite vizual. Scripturile SQL ale laboratoarelor lipsesc: schema HR și copiile `_pnu` sunt reconstituite în `content/sabd/db/` și verificate cu valorile de control din laboratoare (107 angajați, totalul 684400 etc.); rândurile din `projects` și `works_on` sunt date de exemplu. Rularea se face în Oracle Database Free (23ai/26ai), iar materialele descriu 19c: diferențele se marchează.

| Cap. | Conținut | Curs: slide-uri | Laborator (exerciții) |
|---|---|---|---|
| 1 | Oracle 19c și mediul de lucru | 0; 1: 4–8 | Lab 1 (1) |
| 2 | Recapitulare SQL: interogări | 1: 9–13 | Lab 1 (2, 3) |
| 3 | LMD, tranzacții și constrângeri | 1: 14 | Lab 1 (4) |
| 4 | PL/SQL: blocuri și variabile | 1: 15; 2: 3–11 | Lab 1 (5), Lab 2 (1, 2) |
| 5 | SQL în PL/SQL și structuri de control | 2: 12–17 | Lab 2 (3, 4, 5) |
| 6 | RECORD și colecții | 3 | Lab 3 |
| 7 | Colecții stocate, multinivel, operatori pe mulțimi | 4: 3–9 | Lab 4 (1, 2, 3, 5) |
| 8 | Operații în bloc și tabele temporare | 4: 10–16 | Lab 4 (4) |
| 9 | Cursoare implicite și explicite | 5 | Lab 5 |
| 10 | Cursoare dinamice și SQL dinamic | 6 | Lab 6 |
| 11 | Proceduri și funcții | 7: 3–9 | Lab 7 (1, 2, 3) |
| 12 | Subprograme: aspecte avansate | 7: 10–17 | Lab 7 (4, 5) |
| 13 | Tratarea erorilor | 8 | Lab 8 |
| 14 | Triggeri LMD | 9 | Lab 9 |
| 15 | Pachete | 10 | Lab 10 |

## DAW
Materialele folosesc ASP.NET Core MVC pe .NET 10, EF Core 10, SQL Server LocalDB și Visual Studio. Rularea se face din linia de comandă, cu SDK-ul .NET 10 de pe `D:` și SQL Server 2022 în container (`scripts/dotnet.ts`): verificări scurte de C#, LINQ și MVC în memorie și aplicații întregi, pornite și testate prin cereri HTTP. Șabloanele EventHubLab6–9 lipsesc din materiale: aplicația EventHub este reconstituită din laboratoare, câte o etapă (`content/daw/code/eventhub6` … `eventhub11`).

| Cap. | Conținut | Surse |
|---|---|---|
| 1 | Aplicații web și platforma .NET | C1 |
| 2 | C#: program, tipuri și conversii | C2, L2 |
| 3 | C#: control, colecții și clase | C2, L2 |
| 4 | Arhitectura MVC și structura proiectului | C3, L3 |
| 5 | Program.cs, middleware și rutare | C3, L3 |
| 6 | Controller și acțiuni | C4, L4 |
| 7 | Entity Framework Core: model, context, migrații | C5, L5 |
| 8 | CRUD cu Entity Framework și async | C5, L5 |
| 9 | Proiectarea bazei de date și Identity | C6, L6 |
| 10 | Interogări LINQ cu EF Core | C6, L6, L7 |
| 11 | Relații între entități | C6, L6 |
| 12 | View, Razor și transferul datelor | C7, L7 |
| 13 | HTML Helpers și Tag Helpers | C7, L7 |
| 14 | Validarea datelor | C8, L8 |
| 15 | CSRF, Layout și Partial View | C8, L8 |
| 16 | Utilizatori și roluri | C9, L9 |
| 17 | Autorizare și încărcarea fișierelor | C9, L9 |
| 18 | Agende, paginare, editor și căutare | C10, L10 |
| 19 | Design și pagina principală | C10, L10 |
| 20 | Integrarea unui serviciu AI | C11 |

## PS
Cursurile sunt scrise de mână: au fost transcrise vizual, pagină cu pagină. Cursul 7 și fișa lui lipsesc; din Laboratorul 1 există doar programul, iar enunțul este reconstruit. Programele sunt în Python (numpy, scipy, matplotlib) și se rulează cu `scripts/python.ts`.

| Cap. | Conținut | Cursuri | Fișe (P) și laboratoare (L) |
|---|---|---|---|
| 1 | Evenimente și σ-algebre | C1 | P1 |
| 2 | Probabilitatea | C1 | L1, L2, P1 |
| 3 | Condiționare și independență | C2 | L2, P2 |
| 4 | Probabilitate totală și formula lui Bayes | C2, C3 | L3, L4, L8, P3 |
| 5 | Variabile aleatoare discrete | C3 | L7, P3 |
| 6 | Media | C4 | L5, L6, P4 |
| 7 | Varianța. Bernoulli și binomiala | C4 | P4 |
| 8 | Variabile independente și funcția de repartiție | C5 | P5 |
| 9 | Repartițiile geometrică și Poisson | C5, C6 | L7, P5, P6 |
| 10 | Covarianță și corelație | C6 | P6 |
| 11 | Variabile aleatoare continue. Uniforma | C8 | P8 |
| 12 | Exponențiala, Cauchy și transformarea inversă | C8, C9 | L9, P8, P9 |
| 13 | Inegalitățile lui Markov și Cebâșev | C9 | P9 |
| 14 | Legea numerelor mari și Monte Carlo | C10 | L10, L11, P10 |
| 15 | Repartiția normală | C11 | P11 |
| 16 | Teorema limită centrală | C10, C11 | L11, P10, P11 |

## Fișiere excluse
- `DAW/Laboratoare/Laborator_5.pdf` (duplicat al `Laborator_5-1.pdf`)
- `PS/Proiect/` (proiect personal și copii ale cursurilor)
- `DAW/Proiecte_Laborator.pdf`, `DAW/Raport Recipe Box*.docx`
- `PS/curs_ps.pdf`: notițe personale, doar sursă secundară
- PF Curs 1, slide-urile 3–10 și Curs 10, slide 2 (administrativ)

## Goluri în materiale (confirmate de utilizator)
PS Curs 7 și fișa lui; SO capitolul 1; DAW Lab 1; scripturile SQL de la SABD; enunțurile celor mai multe probleme de laborator de la AF. `PF/Lab 12/main.hs` rezolvă Lab 11, deci nu lipsește un enunț.
