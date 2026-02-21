import { useEffect, useState } from 'react'; import api from '../api/client'
export default function Profile(){const [u,setU]=useState(null); useEffect(()=>{api.get('/auth/users/me/').then(r=>setU(r.data)).catch(()=>{})},[]); return <div className='card'><h2>Profile</h2><pre>{JSON.stringify(u,null,2)}</pre></div>}
