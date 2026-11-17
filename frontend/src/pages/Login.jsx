import { useState } from 'react'
import { Alert, Button, Card, Form } from 'react-bootstrap'
import api, { errorMessage } from '../api'

function Login({ onLogin }) {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')

  async function handleSubmit(e) {
    e.preventDefault()
    setError('')
    const form = new URLSearchParams()
    form.append('username', email)
    form.append('password', password)
    try {
      const res = await api.post('/auth/login', form)
      onLogin(res.data)
    } catch (err) {
      setError(errorMessage(err))
    }
  }

  return (
    <Card style={{ maxWidth: 400 }}>
      <Card.Body>
        <Card.Title>Logowanie</Card.Title>
        {error && <Alert variant="danger">{error}</Alert>}
        <Form onSubmit={handleSubmit}>
          <Form.Group className="mb-2">
            <Form.Label>E-mail</Form.Label>
            <Form.Control type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
          </Form.Group>
          <Form.Group className="mb-3">
            <Form.Label>Hasło</Form.Label>
            <Form.Control type="password" value={password} onChange={(e) => setPassword(e.target.value)} required />
          </Form.Group>
          <Button type="submit">Zaloguj</Button>
        </Form>
      </Card.Body>
    </Card>
  )
}

export default Login
