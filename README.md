# Învățare FMI

Aplicație de învățare pentru Anul 2, Semestrul 1, construită din cursurile și laboratoarele de la facultate. Are, pentru fiecare materie: ghid pe capitole cu referințe, teste grilă, exerciții rezolvate cu cod rulat și urmărirea progresului.

Rulează local, fără cont, fără server și fără chei API.

| Materie | Capitole | Întrebări | Exerciții |
|---|---|---|---|
| Programare funcțională (`pf`) | 14 | 608 | 135 |
| Algoritmi fundamentali (`af`) | 18 | 704 | 220 |
| Sisteme de operare (`so`) | 16 | 777 | 259 |
| Sisteme avansate de baze de date (`sabd`) | 15 | 747 | 318 |
| Dezvoltarea aplicațiilor web (`daw`) | 20 | 795 | 214 |
| Probabilități și statistică (`ps`) | 16 | 709 | 100 |

## Pornire pe Windows
1. Instalează [Node.js](https://nodejs.org) 22 sau mai nou.
2. Dublu clic pe `start.bat`. Prima pornire instalează dependențele, deci are nevoie de internet.
3. Aplicația se deschide la `http://localhost:5173`. Lasă fereastra deschisă cât timp o folosești.

Din terminal: `npm install` o singură dată, apoi `npm start`.

După prima încărcare, paginile se păstrează în browser și merg și offline.

**Pe telefon**, în aceeași rețea: `npx vite preview --host`, apoi deschide adresa „Network” afișată. Prin această adresă nu merge modul offline (browserele îl permit doar pe `localhost` sau HTTPS). Progresul de pe telefon este separat de cel de pe laptop.

**Căutare rapidă**: `Ctrl+K` sau `/`, de oriunde.

## Progresul și backup-ul
Progresul stă în IndexedDB, în browserul folosit, legat de adresa `localhost:5173`. Se pierde dacă ștergi datele browserului.

„Backup și resetare” → „Descarcă backup” salvează un fișier `progres-AAAA-LL-ZZ.json`. Importul lui înlocuiește tot progresul existent, după confirmare. Fișierele acestea sunt excluse din Git.

## Comenzi
| Comandă | Ce face |
|---|---|
| `npm start` | validează conținutul, construiește și pornește aplicația |
| `npm run dev` | mod de dezvoltare, pe portul 5174, cu progres separat |
| `npm test` | testele automate: scor, repetiție, selecție, salvare, conținut |
| `npm run validate` | verifică schema, referințele, linkurile, duplicatele |
| `npx tsx scripts/run-code.ts <materie>` | rulează codul exercițiilor și verificările întrebărilor și ale ghidului; adaugă `cod` sau `intrebari` pentru o singură parte, iar după `cod`, numele programelor dorite |

Rularea codului este necesară doar dacă schimbi conținutul. Mediul depinde de materie:

| Materie | Mediu |
|---|---|
| `pf` | GHC 9.6.7, în Docker |
| `af`, `so` | g++/gcc 14 și Python, pe Linux, în Docker (imaginea `gcc:14`) |
| `sabd` | Oracle Database Free (imaginea `database/free:latest-lite`, circa 6 GB); pornește singur containerul local `study-oracle`, fără porturi publicate. `sabd cod <nume…> --scrie` salvează ieșirea ca așteptată, după ce o citești |
| `daw` | .NET 10 SDK, implicit în `D:\Unelte\dotnet10` (altfel, variabila `DOTNET10`), și SQL Server 2022 în containerul `study-mssql` |
| `ps` | Python cu NumPy, SciPy, SymPy și Matplotlib, implicit în `D:\Unelte\python-ps` (altfel, variabila `PS_PYTHON`) |

## Structura
```
content/<materie>/
  subject.json      culoarea de accent, capitole, subiecte, surse (cu numărul de pagini)
  guide/NN.md       ghidul fiecărui capitol
  questions/NN.json întrebările fiecărui capitol
  exercises/*.json  exercițiile, pe laboratoare
  code/*            codul complet al rezolvărilor, cu testele lui
  checks/*.json     expresii rulate în limbajul materiei, cu rezultatul așteptat
  map.json          curs ↔ laborator
  glossary.json     glosar
  issues.json       greșeli găsite în materiale
src/                aplicația (schema datelor: src/schema.ts)
scripts/            validare, rularea codului, a doua rezolvare
tests/              teste automate
docs/PLAN.md        planul și deciziile
```

## Formatul datelor
Schema completă este în `src/schema.ts`. Pe scurt:
- **Întrebare**: id stabil (`pf-c06-0012`), capitol, subiect, dificultate, tip, patru variante, fiecare cu explicație, referințe. `verification.blind` înseamnă că o a doua rezolvare, fără cheie, a dat același răspuns; `verification.executed`, că rezultatul a fost confirmat prin rulare.
- **Exercițiu**: enunț, noțiuni, indicii, abordare, pași cu justificare, rezultat, verificare. `code` indică o regiune din `code/`, delimitată de `-- #region nume` și `-- #endregion`.
- **Ghid**: Markdown cu formule KaTeX. `[C04:17]` devine „[Curs 4, slide 17]”. Blocurile ` ```quiz ` și ` ```tree ` sunt întrebări de autoverificare și arbori.

**Numărul din referință este pagina din PDF**, nu numărul tipărit pe slide. Cele două diferă: în Curs 1, slide-ul tipărit 13 este pagina 15.

## Adăugarea sau refacerea unei materii
1. Creează `content/<id>/subject.json` cu sursele și capitolele. Aplicația găsește singură folderul.
2. Adaugă celelalte fișiere din structura de mai sus.
3. Rulează `npm run validate` și repară erorile.
4. Adaugă întrebările pe loturi. Formatul compact este descris la începutul lui `scripts/lot.ts`:
   ```
   npx tsx scripts/lot.ts pf 06 lot.json            # verifică schema, referințele, asemănările, codul
   npx tsx scripts/lot.ts pf 06 lot.json --scrie    # verifică și adaugă în aplicație
   ```
5. Verifică întrebările fără cheie:
   ```
   npx tsx scripts/blind.ts export pf intrebari.json
   npx tsx scripts/blind.ts check pf intrebari.json raspunsuri.json
   ```
   Exportul conține doar întrebările fără a doua rezolvare. Dacă modifici sensul unei întrebări, pune `verification.blind` pe `false`.
6. Pentru un limbaj nou (acum: Haskell, C++, C, SQL, C#, Python): adaugă limbajul în `src/components/Md.tsx` și mediul de rulare lângă `scripts/ghc.ts` și `scripts/gcc.ts`, apoi pune-l la `runner` în `subject.json`.

Desene în ghid și exerciții: blocul `graf` (`1(0,0) 2(1,0) 1-2:5 2>1*`: coordonate, `-` muchie, `>` arc, `:` etichetă, `*` evidențiat) și blocul `tree` (`(1 2 (3 4))`).

Nu schimba id-urile întrebărilor existente: progresul este legat de ele.
