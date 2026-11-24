import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.auth import hash_password
from app.database import Base, get_db
from app.main import app
from app.models import User

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSession = sessionmaker(bind=engine, autocommit=False, autoflush=False)


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture
def db():
    Base.metadata.create_all(bind=engine)
    session = TestingSession()
    yield session
    session.close()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client(db):
    return TestClient(app)


@pytest.fixture
def client_headers(client):
    client.post("/auth/register", json={"email": "klient@test.pl", "name": "Klient Testowy", "password": "klient123"})
    r = client.post("/auth/login", data={"username": "klient@test.pl", "password": "klient123"})
    return {"Authorization": "Bearer " + r.json()["access_token"]}


@pytest.fixture
def employee_headers(client, db):
    db.add(User(email="pracownik@test.pl", name="Pracownik", password_hash=hash_password("prac123"), role="pracownik"))
    db.commit()
    r = client.post("/auth/login", data={"username": "pracownik@test.pl", "password": "prac123"})
    return {"Authorization": "Bearer " + r.json()["access_token"]}
