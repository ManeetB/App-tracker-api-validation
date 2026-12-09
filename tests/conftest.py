import requests
import pytest
from configs.settings import BASE_URL, API_USERNAME, API_PASSWORD


@pytest.fixture(scope="session")
def login_response_json():

    url = f"{BASE_URL}/api/v1/auth/login"

    payload = {
        "email": API_USERNAME,
        "password": API_PASSWORD
    }

    response = requests.post(url, json=payload, timeout=10)

    assert response.status_code == 200, "Login failed"

    return response.json()


@pytest.fixture(scope="session")
def access_token(login_response_json):

    return login_response_json["access_token"]
