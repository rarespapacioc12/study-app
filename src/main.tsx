import { lazy, StrictMode, Suspense, useEffect, useState, type CSSProperties } from 'react'
import { createRoot } from 'react-dom/client'
import { HashRouter, Navigate, NavLink, Link, Route, Routes, useLocation } from 'react-router-dom'
import { ArrowLeftRight, BookOpen, ChartLine, CircleAlert, Dumbbell, HardDriveDownload, Library, ListChecks, Search as SearchIcon, type LucideIcon } from 'lucide-react'
import '@fontsource-variable/geist'
import '@fontsource-variable/jetbrains-mono'
import { getSubject, subjects } from './lib/content'
import { Loading } from './components/ui'
import './styles.css'

const Home = lazy(() => import('./pages/Home'))
const Subject = lazy(() => import('./pages/Subject'))
const Guide = lazy(() => import('./pages/Guide'))
const Quiz = lazy(() => import('./pages/Quiz'))
const Exercises = lazy(() => import('./pages/Exercises'))
const ExercisePage = lazy(() => import('./pages/Exercise'))
const Progress = lazy(() => import('./pages/Progress'))
const LabMap = lazy(() => import('./pages/LabMap'))
const Glossary = lazy(() => import('./pages/Glossary'))
const Issues = lazy(() => import('./pages/Issues'))
const Search = lazy(() => import('./pages/Search'))
const Settings = lazy(() => import('./pages/Settings'))
const Palette = lazy(() => import('./components/Palette'))

const MAIN: [string, string, LucideIcon][] = [['', 'Capitole', BookOpen], ['/test', 'Teste', ListChecks], ['/exercitii', 'Exerciții', Dumbbell], ['/progres', 'Progres', ChartLine]]
const MORE: [string, string, LucideIcon][] = [['/harta', 'Curs ↔ laborator', ArrowLeftRight], ['/glosar', 'Glosar', Library], ['/probleme', 'Greșeli în materiale', CircleAlert]]

function App() {
  const { pathname } = useLocation(), [find, setFind] = useState(false)
  useEffect(() => { window.scrollTo({ top: 0, behavior: 'instant' }) }, [pathname])
  useEffect(() => {
    const h = (e: KeyboardEvent) => {
      const typing = (e.target as HTMLElement).closest('input, select, textarea')
      if ((e.key.toLowerCase() === 'k' && (e.ctrlKey || e.metaKey)) || (e.key === '/' && !typing)) { e.preventDefault(); setFind(true) }
    }
    window.addEventListener('keydown', h); return () => window.removeEventListener('keydown', h)
  }, [])
  const s = getSubject(pathname.split('/')[1]) ?? subjects[0]
  const inGuide = pathname.startsWith(`/${s.id}/ghid`)
  const item = ([p, t, Icon]: (typeof MAIN)[number]) => <NavLink key={p} to={`/${s.id}${p}`} end={!p} className={({ isActive }) => isActive || (!p && inGuide) ? 'active' : ''}><Icon size={19} aria-hidden /><span>{t}</span></NavLink>
  return <div className="shell" style={{ '--accent': s.accent } as CSSProperties}>
    <aside className="side">
      <Link to="/" className="brand"><img src="./icon.svg" alt="" />Învățare FMI</Link>
      <button className="find" onClick={() => setFind(true)}><SearchIcon size={16} aria-hidden /><span>Caută</span><kbd>Ctrl K</kbd></button>
      {subjects.length > 1 && <nav aria-label="Materii" className="subjects">{subjects.map(x => <NavLink key={x.id} to={`/${x.id}`} style={{ '--accent': x.accent } as CSSProperties}>{x.short}</NavLink>)}</nav>}
      <div className="label">{s.title}</div>
      <nav aria-label={s.title}>{MAIN.map(item)}<hr />{MORE.map(item)}</nav>
      <NavLink to="/setari" className="set"><HardDriveDownload size={19} aria-hidden /><span>Backup și resetare</span></NavLink>
    </aside>
    <main><Suspense fallback={<Loading />}><Routes>
      <Route path="/" element={<Home />} />
      <Route path="/cauta" element={<Search />} />
      <Route path="/setari" element={<Settings />} />
      <Route path="/:s" element={<Subject />} />
      <Route path="/:s/ghid/:ch" element={<Guide key={pathname} />} />
      <Route path="/:s/test" element={<Quiz />} />
      <Route path="/:s/exercitii" element={<Exercises />} />
      <Route path="/:s/exercitii/:id" element={<ExercisePage key={pathname} />} />
      <Route path="/:s/progres" element={<Progress />} />
      <Route path="/:s/harta" element={<LabMap />} />
      <Route path="/:s/glosar" element={<Glossary />} />
      <Route path="/:s/probleme" element={<Issues />} />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes></Suspense></main>
    <nav className="tabs" aria-label="Navigare">{MAIN.map(item)}<NavLink to="/cauta"><SearchIcon size={19} aria-hidden /><span>Caută</span></NavLink></nav>
    {find && <Suspense><Palette s={s} onClose={() => setFind(false)} /></Suspense>}
  </div>
}

createRoot(document.getElementById('root')!).render(<StrictMode><HashRouter><App /></HashRouter></StrictMode>)
