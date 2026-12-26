from fastapi.testclient import TestClient

from app.database import connection
from app.main import app


def test_health_ok(monkeypatch):
    monkeypatch.setattr(connection, "check_database", lambda: True)
    with TestClient(app) as client:
        response = client.get("/api/health")
        assert response.status_code == 200
        assert response.json()["database"] == "connected"
        monkeypatch.setattr(connection, "check_database", lambda: False)
        response = client.get("/api/health")
        assert response.status_code == 503