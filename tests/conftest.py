import requests
import pytest
from configs.settings import BASE_URL, API_USERNAME, API_PASSWORD
from clients.api_client import APIClient


@pytest.fixture(scope="session")
def login_response_json():

    url = f"{BASE_URL}/api/v1/auth/login"

    payload = {
        "email": API_USERNAME,
        "password": API_PASSWORD
    }

    # The api client will handle making the request calls
    api_client = APIClient()
    response_json = api_client.post_json(url, payload=payload)
    return response_json


@pytest.fixture(scope="session")
def access_token(login_response_json):

    return login_response_json["access_token"]
