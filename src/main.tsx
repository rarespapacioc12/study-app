import { lazy, StrictMode, Suspense, useEffect } from 'react'
import { createRoot } from 'react-dom/client'
import { HashRouter, Navigate, NavLink, Link, Route, Routes, useLocation } from 'react-router-dom'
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

function App() {
  const { pathname } = useLocation()
  useEffect(() => { window.scrollTo({ top: 0, behavior: 'instant' }) }, [pathname])
  const s = getSubject(pathname.split('/')[1]) ?? subjects[0]
  const links = [['', 'Capitole'], ['/test', 'Teste'], ['/exercitii', 'Exerciții'], ['/progres', 'Progres']]
  const inGuide = pathname.startsWith(`/${s.id}/ghid`)
  return <div className="shell">
    <aside className="side">
      <Link to="/" className="brand"><img src="./icon.svg" alt="" />Învățare FMI</Link>
      <nav aria-label="Materii">{subjects.length > 1 && subjects.map(x => <NavLink key={x.id} to={`/${x.id}`}>{x.short}</NavLink>)}</nav>
      <div className="label">{s.title}</div>
      <nav aria-label={s.title}>
        {links.map(([p, t]) => <NavLink key={p} to={`/${s.id}${p}`} end={!p} className={({ isActive }) => isActive || (!p && inGuide) ? 'active' : ''}>{t}</NavLink>)}
        <NavLink to={`/${s.id}/harta`}>Curs ↔ laborator</NavLink>
        <NavLink to={`/${s.id}/glosar`}>Glosar</NavLink>
        <NavLink to={`/${s.id}/probleme`}>Greșeli în materiale</NavLink>
        <NavLink to="/cauta">Caută</NavLink>
      </nav>
      <NavLink to="/setari" className="set">Backup și resetare</NavLink>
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
    <nav className="tabs" aria-label="Navigare">
      {links.map(([p, t]) => <NavLink key={p} to={`/${s.id}${p}`} end={!p} className={({ isActive }) => isActive || (!p && inGuide) ? 'active' : ''}>{t}</NavLink>)}
      <NavLink to="/cauta">Caută</NavLink>
    </nav>
  </div>
}

createRoot(document.getElementById('root')!).render(<StrictMode><HashRouter><App /></HashRouter></StrictMode>)
