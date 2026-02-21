import { Link, Route, Routes } from 'react-router-dom'
import Home from './pages/Home'
import ScanResult from './pages/ScanResult'
import History from './pages/History'
import Reports from './pages/Reports'
import SubmitReport from './pages/SubmitReport'
import Education from './pages/Education'
import Login from './pages/Login'
import Register from './pages/Register'
import Profile from './pages/Profile'

export default function App(){
  return <div className='container'>
    <h1>ScamShield</h1>
    <nav style={{display:'flex',gap:10}}><Link to='/'>Home</Link><Link to='/history'>History</Link><Link to='/reports'>Reports</Link><Link to='/learn'>Learn</Link><Link to='/login'>Login</Link></nav>
    <Routes>
      <Route path='/' element={<Home/>} />
      <Route path='/scan/:id' element={<ScanResult/>} />
      <Route path='/history' element={<History/>} />
      <Route path='/reports' element={<Reports/>} />
      <Route path='/reports/new' element={<SubmitReport/>} />
      <Route path='/learn' element={<Education/>} />
      <Route path='/login' element={<Login/>} />
      <Route path='/register' element={<Register/>} />
      <Route path='/profile' element={<Profile/>} />
    </Routes>
  </div>
}
