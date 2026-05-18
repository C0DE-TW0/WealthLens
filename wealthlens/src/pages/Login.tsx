import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { login } from '../api/services'
import { useWealthStore } from '../store/useWealthStore'

export default function Login() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const navigate = useNavigate()
  const fetchAll = useWealthStore((s) => s.fetchAll)

  const handleSubmit = async () => {
    const res = await login(email, password)
    localStorage.setItem('token', res.data.access_token)
    await fetchAll()
    navigate('/')
  }

  return (
    <div>
      <input value={email} onChange={e => setEmail(e.target.value)} placeholder="Email" />
      <input type="password" value={password} onChange={e => setPassword(e.target.value)} placeholder="Password" />
      <button onClick={handleSubmit}>Login</button>
    </div>
  )
}