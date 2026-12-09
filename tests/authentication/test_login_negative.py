import pytest
import requests
from configs.settings import BASE_URL
from clients.api_client import APIClient


# Instantiating APIClient 
api_client = APIClient(authenticated=False)

# Creating fixture for supplying test data for tests.

@pytest.fixture(scope="module")
def invalid_login_response_json():

    url = f"{BASE_URL}/api/v1/auth/login"

    payload = {
        "email": "wrong@example.com",
        "password": "wrongPassword123!"
    }

    response_json=api_client.post_json(url=url, payload=payload, expected_status_code=401)
    return response_json

@pytest.fixture(scope="module")
def login_error(invalid_login_response_json):
    return invalid_login_response_json["error"]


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


# def test_response_content_type(login_response):
#     assert "application/json" in login_response.headers["Content-Type"]


# Security Validation tests

def test_no_access_token(invalid_login_response_json):
    assert "access_token" not in invalid_login_response_json


def test_no_email_in_response(invalid_login_response_json):
    assert "email" not in invalid_login_response_json

    
def test_no_password_in_response(invalid_login_response_json):
    assert "password" not in invalid_login_response_json
