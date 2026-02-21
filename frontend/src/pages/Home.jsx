import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../api/client'

export default function Home(){
  const [inputType,setInputType]=useState('url'); const [inputValue,setInputValue]=useState(''); const [loading,setLoading]=useState(false)
  const nav = useNavigate()
  const submit = async()=>{setLoading(true); try{const r=await api.post('/scan/',{input_type:inputType,input_value:inputValue}); nav(`/scan/${r.data.id}`)}finally{setLoading(false)}}
  return <div className='card'><h2>Is this opportunity real?</h2>
    <select value={inputType} onChange={e=>setInputType(e.target.value)}><option value='url'>URL</option><option value='text'>Text</option></select>
    <textarea rows='6' value={inputValue} onChange={e=>setInputValue(e.target.value)} placeholder='Paste URL or text here' style={{width:'100%',marginTop:8}}/>
    <button onClick={submit} disabled={loading}>{loading?'Scanning...':'Scan Now'}</button>
  </div>
}
