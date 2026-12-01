import { useEffect, useState } from 'react'
import { Alert, Badge, Button, Col, Form, Row, Table } from 'react-bootstrap'
import api, { errorMessage } from '../api'

function Catalog({ user }) {
  const [games, setGames] = useState([])
  const [categories, setCategories] = useState([])
  const [title, setTitle] = useState('')
  const [categoryId, setCategoryId] = useState('')
  const [players, setPlayers] = useState('')
  const [maxTime, setMaxTime] = useState('')
  const [onlyAvailable, setOnlyAvailable] = useState(false)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  async function loadGames() {
    const params = {}
    if (title) params.title = title
    if (categoryId) params.category_id = categoryId
    if (players) params.players = players
    if (maxTime) params.max_time = maxTime
    if (onlyAvailable) params.only_available = true
    try {
      const res = await api.get('/games/', { params })
      setGames(res.data)
    } catch (err) {
      setError(errorMessage(err))
    }
  }

  useEffect(() => {
    api.get('/categories/').then((res) => setCategories(res.data))
    loadGames()
  }, [])

  function handleSearch(e) {
    e.preventDefault()
    setError('')
    loadGames()
  }

  async function reserve(game) {
    setMessage('')
    setError('')
    try {
      await api.post('/rentals/reserve/' + game.id)
      setMessage('Zarezerwowano grę "' + game.title + '". Odbierz ją w wypożyczalni.')
      loadGames()
    } catch (err) {
      setError(errorMessage(err))
    }
  }

  return (
    <div>
      <h3>Katalog gier</h3>
      <Form onSubmit={handleSearch} className="mb-3">
        <Row className="g-2">
          <Col md={3}>
            <Form.Control placeholder="Tytuł" value={title} onChange={(e) => setTitle(e.target.value)} />
          </Col>
          <Col md={2}>
            <Form.Select value={categoryId} onChange={(e) => setCategoryId(e.target.value)}>
              <option value="">Wszystkie kategorie</option>
              {categories.map((c) => (
                <option key={c.id} value={c.id}>{c.name}</option>
              ))}
            </Form.Select>
          </Col>
          <Col md={2}>
            <Form.Control type="number" min="1" placeholder="Liczba graczy" value={players} onChange={(e) => setPlayers(e.target.value)} />
          </Col>
          <Col md={2}>
            <Form.Control type="number" min="1" placeholder="Maks. czas (min)" value={maxTime} onChange={(e) => setMaxTime(e.target.value)} />
          </Col>
          <Col md={2} className="d-flex align-items-center">
            <Form.Check label="Tylko dostępne" checked={onlyAvailable} onChange={(e) => setOnlyAvailable(e.target.checked)} />
          </Col>
          <Col md={1}>
            <Button type="submit">Szukaj</Button>
          </Col>
        </Row>
      </Form>

      {message && <Alert variant="success">{message}</Alert>}
      {error && <Alert variant="danger">{error}</Alert>}

      <Table striped bordered size="sm">
        <thead>
          <tr>
            <th>Tytuł</th>
            <th>Kategorie</th>
            <th>Gracze</th>
            <th>Czas</th>
            <th>Dostępne</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {games.map((g) => (
            <tr key={g.id}>
              <td>
                <b>{g.title}</b>
                <div className="small text-muted">{g.description}</div>
              </td>
              <td>{g.categories.map((c) => c.name).join(', ')}</td>
              <td>{g.min_players} - {g.max_players}</td>
              <td>{g.play_time} min</td>
              <td>
                <Badge bg={g.available_copies > 0 ? 'success' : 'secondary'}>
                  {g.available_copies} / {g.all_copies}
                </Badge>
              </td>
              <td>
                {user && g.available_copies > 0 && (
                  <Button size="sm" onClick={() => reserve(g)}>Zarezerwuj</Button>
                )}
              </td>
            </tr>
          ))}
          {games.length === 0 && (
            <tr>
              <td colSpan="6">Brak gier spełniających kryteria</td>
            </tr>
          )}
        </tbody>
      </Table>
    </div>
  )
}

export default Catalog
