from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    body = r.json()
    assert body["app"] == "demo-app"
    assert "version" in body and "pod" in body


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "roto"}


def test_secret_check_sin_password(monkeypatch):
    monkeypatch.delenv("DB_PASSWORD", raising=False)
    assert client.get("/secret-check").json() == {"db_password_configured": False}


def test_secret_check_con_password(monkeypatch):
    monkeypatch.setenv("DB_PASSWORD", "x")
    assert client.get("/secret-check").json() == {"db_password_configured": True}