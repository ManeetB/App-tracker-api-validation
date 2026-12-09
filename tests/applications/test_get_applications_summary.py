from configs.settings import BASE_URL
from clients.api_client import APIClient 
import requests
import pytest

# Creating fixture for supplying test data for tests.

# API client instantiation for using in fixtures.
api_client = APIClient(authenticated=True)

@pytest.fixture(scope="module")
def applications_response():
    url = f"{BASE_URL}/api/v1/applications/summary"
    response = api_client.get(url)
    return response

@pytest.fixture(scope="module")
def application_response_json(applications_response):
    return applications_response.json()


# Tests using fixture data and making assertions

def test_status_response(applications_response):
    assert applications_response.status_code == 200, f"Unexpected status code Found: {applications_response.status_code}"

def test_response_not_empty(application_response_json):
    assert application_response_json, f"The applications\\summary end point returned a empty response."

def test_response_type(application_response_json):
    assert isinstance(application_response_json, dict), f"The applications\\summary endpoint returned {type(application_response_json)} and not a dict."




def test_expected_key(application_response_json):

    expected_keys = ["potential",
        "applied",
        "in_progress",
        "final_stage",
        "hired",
        "rejected",
        "withdrawn",
        "total"
    ]
    actual_keys = set(application_response_json.keys())
    assert actual_keys  == set(expected_keys), f"Unexpected key values found: {application_response_json.keys()}"

def test_datatypes_response_values(application_response_json):

    for key, value in application_response_json.items():
        assert isinstance(key, str), f"Unexpected key type found!"
        assert isinstance(value, int), f"Unexpected value type found!"