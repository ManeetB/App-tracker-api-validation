import requests
from configs.settings import BASE_URL, API_USERNAME, API_PASSWORD

class APIClient:

    def __init__(self, authenticated=True, username= API_USERNAME, password=API_PASSWORD):
        self.auth_header = {}
        self.authenticated = authenticated
        if authenticated:
            access_token = self.login(username, password)
            self.auth_header["Authorization"] =  f"Bearer {access_token}"


    def login(self,username, password):
        url = f"{BASE_URL}/api/v1/auth/login"
        payload = {
            "email": username,
            "password": password
         }
        respone_body = self.post_json(url=url, payload=payload)
        return respone_body["access_token"]

    def get(self, url, headers=None, expected_status_code=200):
        headers = self.build_headers(headers=headers)
        response = requests.get(url, headers=headers)
        self.verify_status_code(response, expected_status_code, url=url)
        return response

    def get_json(self, url, headers=None, expected_status_code=200):
        response = self.get(url, headers=headers, expected_status_code=expected_status_code)
        return response.json()

    def post(self, url, payload, headers=None, expected_status_code=200):
        headers = self.build_headers(headers=headers)
        response = requests.post(url, json=payload,headers=headers)
        self.verify_status_code(response, expected_status_code, url=url)
        return response

    def post_json(self, url, payload, headers=None, expected_status_code=200):
        response = self.post(url, payload=payload, headers=headers, expected_status_code=expected_status_code)
        return response.json()

    def build_headers(self, headers=None):
        if self.authenticated:
            return {**self.auth_header, **(headers or {})}         # python dictionary unpacking.

    def verify_status_code(self, response, expected_status_code, url):
        assert response.status_code  == expected_status_code, f"Code Mismatch. Expected: {response.status_code}, \
        Actual: {expected_status_code}. URL: {url}"
 