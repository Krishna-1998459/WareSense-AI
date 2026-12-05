
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json()["application"] == "WareSense AI"


def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"

    assert response.json()["database"] == "connected"


def test_capabilities():

    response = client.get("/api/v1/capabilities")

    assert response.status_code == 200

    assert "Machine Learning Demand Forecasting" in (
        response.json()["planned_modules"]
    )
