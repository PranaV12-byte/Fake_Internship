import { useEffect, useState } from 'react'
import api from '../api/client'
export default function Education(){const [rows,setRows]=useState([]); useEffect(()=>{api.get('/education/').then(r=>setRows(r.data.results || r.data)).catch(()=>{})},[]); return <div className='card'><h2>Education</h2>{rows.map(r=><div key={r.id}><h4>{r.title}</h4><p>{r.content}</p></div>)}</div>}
