# Creating fixture for supplying test data for tests.
from configs.settings import API_USERNAME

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


def test_access_token(access_token):
    assert access_token, "Check the truthiness of the access token"

def test_token_type(login_response_json):
    assert login_response_json["token_type"] == 'bearer', "Check the access token in type bearer"

def test_user(login_response_json):
    assert login_response_json["user"], "Check the truthiness of the user"

def test_user_id(login_response_json):
    assert login_response_json["user"]["id"], f"The user id is required but got: {login_response_json["user"]["id"]}"

def test_user_role(login_response_json):
    assert login_response_json["user"]["role"], f"The user role is required but got: {login_response_json["user"]["role"]}" 

def test_user_email(login_response_json):
    assert login_response_json["user"]["email"] == API_USERNAME, f"Unexpected user email found: {login_response_json["user"]["email"]}"

def test_is_active(login_response_json):
    assert login_response_json["user"]["is_active"] is True, f"Unexpected user status found: {login_response_json["user"]["is_active"]}"

