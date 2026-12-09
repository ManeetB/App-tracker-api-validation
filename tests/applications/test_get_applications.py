from configs.settings import BASE_URL
import requests
import pytest

# Creating fixture for supplying test data for tests.

@pytest.fixture(scope="module")
def applications_response(access_token):
    url = f"{BASE_URL}/api/v1/applications"

    headers = {
    "Authorization": f"Bearer {access_token}"
    }
    return requests.get(url, timeout=10, headers=headers)

@pytest.fixture(scope="module")
def application_response_json(applications_response):
    assert applications_response.status_code == 200
    return applications_response.json()


# Tests using fixture data and making assertions

def test_status_response(applications_response):
    assert applications_response.status_code == 200, f"Unexpected status code Found: {applications_response.status_code}"

def test_response_not_empty(application_response_json):
    assert application_response_json, f"The applications end point returned a empty response."

def test_response_type(application_response_json):
    assert isinstance(application_response_json, list), f"The applications endpoint returned {type(application_response_json)} and not a list."