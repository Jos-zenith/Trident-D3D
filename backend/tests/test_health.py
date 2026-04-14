from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"


def test_catalog_endpoint() -> None:
    response = client.get("/api/v1/catalog")
    assert response.status_code == 200
    body = response.json()
    assert "datasets" in body
    assert isinstance(body["datasets"], list)
