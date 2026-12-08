from configs.settings import BASE_URL
import requests
import pytest

# Creating fixture for supplying test data for tests.

@pytest.fixture(scope="module")
def login_response():
    url = f"{BASE_URL}/api/v1/auth/login"
    payload = {
    "email": "invalid_user@example.com",
    "password": "invalidPassword123!"
    }
    return requests.post(url, json=payload, timeout=10)


@pytest.fixture(scope="module")
def response_json(login_response):
    assert login_response.status_code == 401
    return login_response.json()


@pytest.fixture(scope="module")
def login_error(response_json):
    return response_json["error"]




"""
{
  "error": {
    "code": "INVALID_CREDENTIALS",
    "message": "Invalid email or password",
    "details": []
  }
}

"""

# API Tests using fixture data and making assertions

# HTTP Validation Tests

def test_status_response(login_response):
    assert login_response.status_code == 401, f"Unexpected status code Found: {login_response.status_code}"

def test_error(login_error):
    assert login_error, "Check the truthiness of the login error"

def test_error_code(login_error):
    assert login_error["code"] == 'INVALID_CREDENTIALS', "Check the error code"

def test_error_message(login_error):
    assert login_error["message"] == 'Invalid email or password', "Check the error message"


# Response Structure Tests

def test_error_structure(login_error):
    assert set(login_error.keys()) == {"code", "message", "details"}



# Data Validation Tests

def test_error_code_type(login_error):
    assert isinstance(login_error["code"], str)


def test_error_message_type(login_error):
    assert isinstance(login_error["message"], str)


def test_error_details_type(login_error):
    assert isinstance(login_error["details"], list)


def test_response_content_type(login_response):
    assert "application/json" in login_response.headers["Content-Type"]


# Security Validation tests

def test_no_access_token(response_json):
    assert "access_token" not in response_json


def test_no_email_in_response(response_json):
    assert "email" not in response_json

    
def test_no_password_in_response(response_json):
    assert "password" not in response_json

    
    
    



    
