import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import api from '../api/client'
export default function Reports(){const [rows,setRows]=useState([]); useEffect(()=>{api.get('/reports/').then(r=>setRows(r.data.results || r.data)).catch(()=>{})},[]); return <div className='card'><h2>Community Reports</h2><Link to='/reports/new'>Report a scam</Link>{rows.map(r=><div key={r.id}>{r.reported_org_name} ({r.category}) - upvotes: {r.upvotes}</div>)}</div>}
