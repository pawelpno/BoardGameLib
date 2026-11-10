# Schemat bazy danych

Baza jest tworzona przez migracje Alembic (`backend/alembic/versions`) na podstawie modeli
z pliku `backend/app/models.py`. Lokalnie używamy SQLite (plik `boardgamelib.db`),
w Dockerze PostgreSQL – zmienia się tylko adres w zmiennej `DATABASE_URL`.

## Tabele

**users** – użytkownicy systemu

| kolumna | typ | uwagi |
|---|---|---|
| id | integer | klucz główny |
| email | varchar(100) | unikalny |
| name | varchar(100) | |
| password_hash | varchar(200) | skrót hasła (bcrypt), nie samo hasło |
| role | varchar(20) | `klient` albo `pracownik` |
| created_at | timestamp | |

**categories** – kategorie gier (np. strategiczna, imprezowa)

| kolumna | typ | uwagi |
|---|---|---|
| id | integer | klucz główny |
| name | varchar(50) | unikalna |

**games** – gry w katalogu

| kolumna | typ | uwagi |
|---|---|---|
| id | integer | klucz główny |
| title | varchar(150) | |
| description | text | |
| min_players, max_players | integer | liczba graczy |
| play_time | integer | czas rozgrywki w minutach |

**game_categories** – tabela łącząca gry i kategorie (wiele do wielu)

| kolumna | typ | uwagi |
|---|---|---|
| game_id | integer | FK → games.id |
| category_id | integer | FK → categories.id |

**copies** – fizyczne egzemplarze gier

| kolumna | typ | uwagi |
|---|---|---|
| id | integer | klucz główny |
| game_id | integer | FK → games.id |
| inventory_number | varchar(30) | numer inwentarzowy, unikalny |
| condition | varchar(50) | stan egzemplarza |
| available | boolean | czy egzemplarz można wypożyczyć |

**rentals** – rezerwacje i wypożyczenia

| kolumna | typ | uwagi |
|---|---|---|
| id | integer | klucz główny |
| user_id | integer | FK → users.id |
| copy_id | integer | FK → copies.id |
| status | varchar(20) | `zarezerwowana`, `wypozyczona`, `zwrocona`, `anulowana` |
| reserved_at | timestamp | data rezerwacji |
| rented_at | timestamp | data wydania gry |
| due_date | timestamp | termin zwrotu |
| returned_at | timestamp | data zwrotu |

## Relacje

```mermaid
erDiagram
    users ||--o{ rentals : "ma"
    copies ||--o{ rentals : "dotyczy"
    games ||--o{ copies : "posiada"
    games }o--o{ categories : "game_categories"
```

- **egzemplarz → gra** – relacja wiele do jednego (wiele egzemplarzy jednej gry),
- **wypożyczenie → użytkownik** i **wypożyczenie → egzemplarz** – relacje wiele do jednego,
- **gra ↔ kategoria** – relacja wiele do wielu przez tabelę łączącą `game_categories`
  (tak jak tabela `LINK_USER_GROUP` z przykładu User/Group na wykładzie, moduł 07),
- dla relacji gra → egzemplarze ustawiona jest kaskada `all, delete-orphan` – usunięcie gry usuwa
  jej egzemplarze. Dla użytkowników kaskady nie ma, bo usunięcie np. wypożyczenia nie może usuwać
  użytkownika (ostrzeżenie z wykładu o ostrożnym używaniu operacji kaskadowych).
