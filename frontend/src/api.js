import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
})

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = 'Bearer ' + token
  }
  return config
})

export function errorMessage(err) {
  if (err.response && err.response.data && err.response.data.detail) {
    const detail = err.response.data.detail
    if (typeof detail === 'string') {
      return detail
    }
    return 'Niepoprawne dane w formularzu'
  }
  return 'Brak połączenia z serwerem'
}

export default api
