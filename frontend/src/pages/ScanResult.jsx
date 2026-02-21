import { useEffect, useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import api from '../api/client'

export default function ScanResult(){
  const {id}=useParams(); const [data,setData]=useState(null)
  useEffect(()=>{api.get(`/scans/${id}/`).then(r=>setData(r.data)).catch(()=>{})},[id])
  if(!data) return <div className='card'>Result unavailable (login required for saved scan details).</div>
  return <div className='card'><h2>Score: {data.trust_score}</h2><p>Verdict: {data.verdict}</p><pre>{JSON.stringify(data.score_breakdown,null,2)}</pre><Link to='/'>Scan another</Link></div>
}
