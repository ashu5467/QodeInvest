import React from 'react'
import { NavLink, Routes, Route } from 'react-router-dom'
import Home from './pages/Home'
import Portfolios from './pages/Portfolios'
import Experiments from './pages/Experiments'
import Account from './pages/Account'
import './app.css'

export default function App(){
  return (
    <div className="wrapper">
      <aside className="sidebar">
        <div className="brand">capitalmind <span className="tag">premium</span></div>
        <nav className="nav">
          <NavLink to="/" end>Home</NavLink>
          <NavLink to="/portfolios">Portfolios</NavLink>
          <NavLink to="/experiments">Experimentals</NavLink>
          <NavLink to="/account">Account</NavLink>
        </nav>
        <footer>© {new Date().getFullYear()} Demo</footer>
      </aside>
      <main>
        <div className="header">Home</div>
        <div className="content">
          <Routes>
            <Route path="/" element={<Home/>} />
            <Route path="/portfolios" element={<Portfolios/>} />
            <Route path="/experiments" element={<Experiments/>} />
            <Route path="/account" element={<Account/>} />
          </Routes>
        </div>
      </main>
    </div>
  )
}
