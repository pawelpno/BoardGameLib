from app.models import Category, Copy, Game


def add_games(db):
    strategy = Category(name="Strategiczna")
    party = Category(name="Imprezowa")

    catan = Game(title="Catan", min_players=3, max_players=4, play_time=90, categories=[strategy])
    catan.copies.append(Copy(inventory_number="T-1"))
    catan.copies.append(Copy(inventory_number="T-2", available=False))

    dobble = Game(title="Dobble", min_players=2, max_players=8, play_time=15, categories=[party])
    dobble.copies.append(Copy(inventory_number="T-3", available=False))

    db.add_all([catan, dobble])
    db.commit()
    return catan, dobble


def titles(response):
    return [g["title"] for g in response.json()]


def test_list_games(client, db):
    add_games(db)
    r = client.get("/games/")
    assert r.status_code == 200
    assert titles(r) == ["Catan", "Dobble"]


def test_search_by_title(client, db):
    add_games(db)
    r = client.get("/games/", params={"title": "cat"})
    assert titles(r) == ["Catan"]


def test_filter_players(client, db):
    add_games(db)
    r = client.get("/games/", params={"players": 6})
    assert titles(r) == ["Dobble"]


def test_filter_time(client, db):
    add_games(db)
    r = client.get("/games/", params={"max_time": 30})
    assert titles(r) == ["Dobble"]


def test_filter_category(client, db):
    catan, dobble = add_games(db)
    category_id = catan.categories[0].id
    r = client.get("/games/", params={"category_id": category_id})
    assert titles(r) == ["Catan"]


def test_only_available(client, db):
    add_games(db)
    r = client.get("/games/", params={"only_available": True})
    assert titles(r) == ["Catan"]


def test_available_copies(client, db):
    catan, dobble = add_games(db)
    r = client.get("/games/%d" % catan.id)
    assert r.status_code == 200
    assert r.json()["available_copies"] == 1
    assert r.json()["all_copies"] == 2


def test_game_not_found(client, db):
    r = client.get("/games/999")
    assert r.status_code == 404
