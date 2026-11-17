import { useState } from 'react'
import { Alert, Container, Nav, Navbar } from 'react-bootstrap'
import Login from './pages/Login'
import Register from './pages/Register'

function App() {
  const [user, setUser] = useState(JSON.parse(localStorage.getItem('user')))
  const [page, setPage] = useState('home')
  const [info, setInfo] = useState('')

  function handleLogin(data) {
    const u = { name: data.name, role: data.role }
    localStorage.setItem('token', data.access_token)
    localStorage.setItem('user', JSON.stringify(u))
    setUser(u)
    setPage('home')
  }

  function handleRegistered() {
    setInfo('Konto zostało założone, możesz się zalogować.')
    setPage('login')
  }

  function logout() {
    localStorage.removeItem('token')
    localStorage.removeItem('user')
    setUser(null)
    setPage('home')
  }

  function go(name) {
    setInfo('')
    setPage(name)
  }

  return (
    <>
      <Navbar bg="dark" variant="dark" expand="sm">
        <Container fluid>
          <Navbar.Brand onClick={() => go('home')} style={{ cursor: 'pointer' }}>BoardGameLib</Navbar.Brand>
          <Nav className="me-auto text-nowrap"></Nav>
          <Nav>
            {user ? (
              <>
                <Navbar.Text className="me-3 text-nowrap">{user.name} ({user.role})</Navbar.Text>
                <Nav.Link onClick={logout}>Wyloguj</Nav.Link>
              </>
            ) : (
              <>
                <Nav.Link onClick={() => go('login')}>Logowanie</Nav.Link>
                <Nav.Link onClick={() => go('register')}>Rejestracja</Nav.Link>
              </>
            )}
          </Nav>
        </Container>
      </Navbar>
      <Container className="mt-4">
        {info && <Alert variant="success">{info}</Alert>}
        {page === 'home' && (
          <div>
            <h3>Wypożyczalnia gier planszowych</h3>
            <p>Zaloguj się, aby rezerwować gry.</p>
          </div>
        )}
        {page === 'login' && <Login onLogin={handleLogin} />}
        {page === 'register' && <Register onRegistered={handleRegistered} />}
      </Container>
    </>
  )
}

export default App
