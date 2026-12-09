import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["application"] == "Advanced DevSecOps Pipeline"


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_api_info(client):
    response = client.get("/api/info")

    assert response.status_code == 200
    assert response.json["version"] == "1.0.0"


def test_invalid_endpoint(client):
    response = client.get("/invalid")

    assert response.status_code == 404