import { useEffect, useState } from 'react'
import api from '../api/client'
export default function History(){const [rows,setRows]=useState([]); useEffect(()=>{api.get('/scans/history/').then(r=>setRows(r.data.results)).catch(()=>{})},[]); return <div className='card'><h2>History</h2>{rows.map(r=><div key={r.id}>{r.input_type} - {r.trust_score} - {r.verdict}</div>)}</div>}
