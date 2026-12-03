import os

import pytest
import requests

BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")


@pytest.mark.integration
def test_health():
    response = requests.get(f"{BASE_URL}/health", timeout=5)
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


@pytest.mark.integration
def test_add_endpoint():
    response = requests.get(
        f"{BASE_URL}/add", params={"a": 2, "b": 3}, timeout=5
    )
    assert response.status_code == 200
    assert response.json()["result"] == 5


@pytest.mark.integration
def test_div_zero_endpoint():
    response = requests.get(
        f"{BASE_URL}/div", params={"a": 1, "b": 0}, timeout=5
    )
    assert response.status_code == 400
