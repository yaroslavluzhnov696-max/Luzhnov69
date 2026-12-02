from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").json() == {"status": "ok"}

def test_register_and_login():
    r = client.post("/auth/register", json={"email": "t@example.com", "password": "password123"})
    assert r.status_code in (201, 400)
    r = client.post("/auth/login", data={"username": "t@example.com", "password": "password123"})
    assert r.status_code == 200
    assert "access_token" in r.json()