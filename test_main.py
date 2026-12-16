from fastapi.testclient import TestClient

from main import app


def test_version(monkeypatch):
    monkeypatch.setenv("APP_VERSION", "9.9.9")
    r = TestClient(app).get("/version")
    assert r.status_code == 200
    assert r.json() == {"version": "9.9.9"}


client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
