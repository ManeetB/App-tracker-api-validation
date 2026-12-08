from configs.settings import BASE_URL, API_USERNAME, API_PASSWORD
import requests
import pytest

# Creating fixture for supplying test data for tests.

@pytest.fixture(scope="module")
def login_response():
    url = f"{BASE_URL}/api/v1/auth/login"
    payload = {
    "email": API_USERNAME,
    "password": API_PASSWORD
    }
    return requests.post(url, json=payload, timeout=10)


@pytest.fixture(scope="module")
def response_json(login_response):
    assert login_response.status_code == 200
    return login_response.json()


@pytest.fixture(scope="module")
def access_token(response_json):
    return response_json["access_token"]




"""
sample response:

{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwiZW1haWwiOiJzdHVkZW50QGV4YW1wbGUuY29tIiwicm9sZSI6InVzZXIiLCJpYXQiOjE3OTY3NDg5MjAsImV4cCI6MTc5Njc3NzcyMH0.qU4QWMClUFZ5Le8l4WNtXVhaRz1utqmoQFC9LZLJ7PU",
  "token_type": "bearer",
  "expires_in": 28800,
  "user": {
    "id": 1,
    "email": "student@example.com",
    "full_name": "first last",
    "role": "user",
    "is_active": true,
    "created_at": "2026-08-06T00:01:52",
    "updated_at": "2026-08-06T00:01:52"
  }
}

"""

# Tests using fixture data and making assertions

def test_status_response(login_response):
    assert login_response.status_code == 200, f"Unexpected status code Found: {login_response.status_code}"

def test_access_token(access_token):
    assert access_token, "Check the truthiness of the access token"

def test_token_type(response_json):
    assert response_json["token_type"] == 'bearer', "Check the access token in type bearer"

def test_user(response_json):
    assert response_json["user"], "Check the truthiness of the user"

def test_user_id(response_json):
    assert response_json["user"]["id"], f"The user id is required but got: {response_json["user"]["id"]}"

def test_user_role(response_json):
    assert response_json["user"]["role"], f"The user role is required but got: {response_json["user"]["role"]}" 

def test_user_email(response_json):
    assert response_json["user"]["email"] == API_USERNAME, f"Unexpected user email found: {response_json["user"]["email"]}"

def test_is_active(response_json):
    assert response_json["user"]["is_active"] is True, f"Unexpected user status found: {response_json["user"]["is_active"]}"





    


    
    
    



    
