import React, {useEffect, useState} from 'react'

export default function App(){
  const [status, setStatus] = useState('unknown')

  useEffect(()=>{
    fetch(import.meta.env.VITE_API_BASE || 'http://localhost:8000' + '/api/health')
      .then(r=>r.json())
      .then(j=>setStatus(j.status))
      .catch(()=>setStatus('error'))
  }, [])

  return (
    <div style={{padding: 20}}>
      <h1>Trends Engine</h1>
      <p>Backend health: <strong>{status}</strong></p>
      <p>This is a minimal scaffold. See README to run the backend and frontend.</p>
    </div>
  )
}
