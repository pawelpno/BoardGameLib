import { useState } from 'react'
import { Alert, Button, Card, Form } from 'react-bootstrap'
import api, { errorMessage } from '../api'

function Register({ onRegistered }) {
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')

  async function handleSubmit(e) {
    e.preventDefault()
    setError('')
    try {
      await api.post('/auth/register', { name, email, password })
      onRegistered()
    } catch (err) {
      setError(errorMessage(err))
    }
  }

  return (
    <Card style={{ maxWidth: 400 }}>
      <Card.Body>
        <Card.Title>Rejestracja</Card.Title>
        {error && <Alert variant="danger">{error}</Alert>}
        <Form onSubmit={handleSubmit}>
          <Form.Group className="mb-2">
            <Form.Label>Imię i nazwisko</Form.Label>
            <Form.Control value={name} onChange={(e) => setName(e.target.value)} required />
          </Form.Group>
          <Form.Group className="mb-2">
            <Form.Label>E-mail</Form.Label>
            <Form.Control type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
          </Form.Group>
          <Form.Group className="mb-3">
            <Form.Label>Hasło (min. 6 znaków)</Form.Label>
            <Form.Control type="password" value={password} onChange={(e) => setPassword(e.target.value)} required />
          </Form.Group>
          <Button type="submit">Załóż konto</Button>
        </Form>
      </Card.Body>
    </Card>
  )
}

export default Register
