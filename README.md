# BoardGameLib – internetowy system wypożyczalni gier planszowych

Projekt zaliczeniowy z przedmiotu **Metody dostępu do danych**.

Autorzy: **Adrian Sarna**, **Paweł Żuberek**

## Opis

Aplikacja webowa wspierająca prowadzenie wypożyczalni gier planszowych (małe wypożyczalnie,
kluby gier, koła studenckie). Zamiast arkusza kalkulacyjnego system przechowuje katalog gier,
egzemplarze oraz wypożyczenia w bazie danych i pokazuje, które gry są aktualnie dostępne.

System składa się z dwóch części:

- **backend** – serwer REST API (FastAPI),
- **frontend** – aplikacja kliencka (React), która komunikuje się z serwerem tylko przez API.

Role użytkowników: **klient** i **pracownik** wypożyczalni.

## Funkcjonalności (plan)

- katalog gier z wyszukiwaniem i filtrowaniem (tytuł, kategoria, liczba graczy, czas rozgrywki),
- rejestracja i logowanie, role, autoryzacja tokenami JWT,
- rezerwacja gry przez klienta, wydanie i zwrot gry przez pracownika,
- historia wypożyczeń z terminami zwrotu i oznaczaniem przeterminowanych,
- panel pracownika: zarządzanie grami i egzemplarzami, aktywne wypożyczenia, opłaty za przetrzymanie,
- proste statystyki.

## Technologie

- Backend: Python 3.12, FastAPI, SQLAlchemy, Alembic
- Baza danych: PostgreSQL (SQLite lokalnie i w testach)
- Frontend: React + Vite, Axios, React-Bootstrap
- Uwierzytelnianie: JWT, bcrypt
- Testy: pytest
- Docker Compose

## Podział prac

| Osoba | Zakres |
|---|---|
| Paweł Żuberek | struktura backendu, modele i migracje bazy, logowanie/rejestracja (JWT), wypożyczenia i opłaty, testy, frontend historii wypożyczeń |
| Adrian Sarna | frontend (React), Docker, katalog gier i egzemplarzy (API), statystyki, eksport/import danych, dokumentacja |

Szczegółowy plan tydzień po tygodniu: [docs/harmonogram.md](docs/harmonogram.md)

## Struktura repozytorium

```
backend/    - REST API (FastAPI)
frontend/   - aplikacja React
docs/       - dokumentacja
```

## Uruchomienie (wersja robocza)

Backend:

```
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:

```
cd frontend
npm install
npm run dev
```
