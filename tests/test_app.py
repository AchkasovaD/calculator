import pytest

from src.app import create_app


@pytest.fixture()
def client():
    app = create_app()
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_add_route(client):
    response = client.get("/add?a=2&b=3")
    assert response.status_code == 200
    assert response.get_json()["result"] == 5


def test_mul_route(client):
    response = client.get("/mul?a=4&b=5")
    assert response.get_json()["result"] == 20


def test_div_route(client):
    response = client.get("/div?a=10&b=2")
    assert response.get_json()["result"] == 5


def test_div_zero_route(client):
    response = client.get("/div?a=1&b=0")
    assert response.status_code == 400
    assert "Division by zero" in response.get_json()["error"]
