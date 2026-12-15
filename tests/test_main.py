import os
os.environ["DATABASE_URL"] = "sqlite:///./test.db"

from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine

Base.metadata.create_all(bind=engine)
client = TestClient(app)

def test_healthcheck():
    res = client.get("/")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}

def test_register_and_login():
    res = client.post("/auth/register", json={"username": "tester", "password": "123", "role": "admin"})
    assert res.status_code == 200
    login = client.post("/auth/login", data={"username": "tester", "password": "123"})
    assert login.status_code == 200
    assert "access_token" in login.json()
