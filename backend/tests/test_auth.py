def test_register(client):
    r = client.post("/auth/register", json={"email": "jan@test.pl", "name": "Jan", "password": "tajne123"})
    assert r.status_code == 201
    data = r.json()
    assert data["email"] == "jan@test.pl"
    assert data["role"] == "klient"
    assert "password_hash" not in data


def test_register_same_email(client):
    client.post("/auth/register", json={"email": "jan@test.pl", "name": "Jan", "password": "tajne123"})
    r = client.post("/auth/register", json={"email": "jan@test.pl", "name": "Jan 2", "password": "tajne123"})
    assert r.status_code == 400


def test_register_short_password(client):
    r = client.post("/auth/register", json={"email": "jan@test.pl", "name": "Jan", "password": "123"})
    assert r.status_code == 400


def test_login(client):
    client.post("/auth/register", json={"email": "jan@test.pl", "name": "Jan", "password": "tajne123"})
    r = client.post("/auth/login", data={"username": "jan@test.pl", "password": "tajne123"})
    assert r.status_code == 200
    assert r.json()["token_type"] == "bearer"
    assert r.json()["access_token"]


def test_login_wrong_password(client):
    client.post("/auth/register", json={"email": "jan@test.pl", "name": "Jan", "password": "tajne123"})
    r = client.post("/auth/login", data={"username": "jan@test.pl", "password": "zlehaslo"})
    assert r.status_code == 401


def test_me_without_token(client):
    r = client.get("/auth/me")
    assert r.status_code == 401


def test_me(client, client_headers):
    r = client.get("/auth/me", headers=client_headers)
    assert r.status_code == 200
    assert r.json()["email"] == "klient@test.pl"


def test_employee_role(client, employee_headers):
    r = client.get("/auth/me", headers=employee_headers)
    assert r.json()["role"] == "pracownik"
