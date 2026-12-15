"""
api_client.py

Purpose:
    Provides a reusable API client for sending HTTP requests to the
    Application Tracker API.

Overview:
    The APIClient class centralizes common API operations such as
    authentication, GET and POST requests, response handling, and
    HTTP status-code validation.

    It supports both authenticated and unauthenticated API requests.
    For authenticated clients, the access token is obtained during
    initialization and automatically included in subsequent requests.

Key Features:
    - Automatic API authentication using configured credentials.
    - Support for authenticated and unauthenticated clients.
    - Reusable GET and POST request methods.
    - JSON response handling.
    - Automatic authorization header management.
    - HTTP status-code validation.
    - Logging of API operations.

Dependencies:
    - requests: Sends HTTP requests.
    - logging: Records API activity.
    - configs.settings: Provides API configuration and credentials.

"""


import requests
import logging
from configs.settings import BASE_URL, API_USERNAME, API_PASSWORD

logger = logging.getLogger(__name__)

class APIClient:

    """
    Reusable client for interacting with the Application Tracker API.

    Handles authentication, HTTP requests, authorization headers,
    JSON response processing, and status-code validation.

    Args:
        authenticated (bool): Whether to authenticate the client.
            Defaults to True.
        username (str): API login username/email.
        password (str): API login password.

    Methods:
        login(): Authenticates and retrieves an access token.
        get(): Sends an HTTP GET request.
        get_json(): Sends a GET request and returns JSON data.
        post(): Sends an HTTP POST request.
        post_json(): Sends a POST request and returns JSON data.
        build_headers(): Combines authentication and custom headers.
        verify_status_code(): Validates the HTTP response status.
    """


    def __init__(self, authenticated=True, username= API_USERNAME, password=API_PASSWORD):
        """
        Initializes the API client.

        If authentication is enabled, logs in and stores the access
        token for subsequent API requests.

        Args:
            authenticated (bool): Enable or disable authentication.
            username (str): Login username/email.
            password (str): Login password.
        """

        self.auth_header = {}
        self.authenticated = authenticated
        if authenticated:
            logger.info(f"Initializing API Client for {username}")
            access_token = self.login(username, password)
            self.auth_header["Authorization"] =  f"Bearer {access_token}"
        else:
            logger.info(f"Initializing unauthenticated API Client")

    def login(self,username, password):
        """
        Authenticates with the API and retrieves an access token.

        Args:
            username (str): Login email.
            password (str): Login password.

        Returns:
            str: Access token.
        """
        logger.info(f"Attenmpting to login at /api/v1/auth/login as {username}")
        url = f"{BASE_URL}/api/v1/auth/login"
        payload = {
            "email": username,
            "password": password
         }
        respone_body = self.post_json(url=url, payload=payload)
        return respone_body["access_token"]

    def get(self, url, headers=None, expected_status_code=200):
        """
        Sends an HTTP GET request.

        Args:
            url (str): API endpoint URL.
            headers (dict, optional): Additional request headers.
            expected_status_code (int): Expected HTTP status code.

        Returns:
            requests.Response: HTTP response object.
        """
        headers = self.build_headers(headers=headers)
        logger.info(f"Get request for url: {url}")
        response = requests.get(url, headers=headers)
        logger.debug(f"Get Response: {response}")
        self.verify_status_code(response, expected_status_code, url=url)
        return response

    def get_json(self, url, headers=None, expected_status_code=200):
        """
        Sends a GET request and returns the response as JSON.

        Returns:
            dict or list: Parsed JSON response.
        """
        response = self.get(url, headers=headers, expected_status_code=expected_status_code)
        return response.json()

    def post(self, url, payload, headers=None, expected_status_code=200):
        """
        Sends an HTTP POST request with a JSON payload.

        Args:
            url (str): API endpoint URL.
            payload (dict): Request body.
            headers (dict, optional): Additional request headers.
            expected_status_code (int): Expected HTTP status code.

        Returns:
            requests.Response: HTTP response object.
        """
        headers = self.build_headers(headers=headers)
        logger.info(f"Post request url: {url}")
        response = requests.post(url, json=payload, headers=headers)
        logger.debug(f"Post Response: {response}")
        self.verify_status_code(response, expected_status_code, url=url)
        return response

    def post_json(self, url, payload, headers=None, expected_status_code=200):
        """
        Sends a POST request and returns the response as JSON.

        Returns:
            dict or list: Parsed JSON response.
        """
        response = self.post(url, payload=payload, headers=headers, expected_status_code=expected_status_code)
        return response.json()

    def delete(self, url, headers=None, expected_status_code=204):
        headers = self.build_headers(headers=headers)
        response  = requests.delete(url=url,headers=headers)
        self.verify_status_code(response, expected_status_code, url=url)
        return response

    def patch(self, url, payload, headers=None, expected_status_code=200):
        """
        Sends an HTTP Patch request with a JSON payload.

        """
        headers = self.build_headers(headers=headers)
        logger.info(f"Patch request url: {url}")
        response = requests.patch(url=url, headers=headers, json=payload)
        logger.debug(f"Patch Response: {response}")
        self.verify_status_code(response, expected_status_code, url=url)
        return response

    def patch_json(self, url, payload, headers=None, expected_status_code=200):
        """
        Sends a PATCH request and returns the response as JSON.

        """
        response = self.patch(url=url, payload=payload, headers=headers, expected_status_code=expected_status_code)
        return response.json()

    def build_headers(self, headers=None):
        """
        Combines default authorization headers with custom headers.

        Custom headers override default headers when keys overlap.

        Returns:
            dict: Combined request headers.
        """
        if self.authenticated:
            return {**self.auth_header, **(headers or {})}         # python dictionary unpacking.

    def verify_status_code(self, response, expected_status_code, url):
        """
        Validates the HTTP response status code.

        Args:
            response (requests.Response): HTTP response.
            expected_status_code (int): Expected status code.
            url (str): Requested endpoint URL.

        Raises:
            AssertionError: If the actual status differs from expected.
        """
        if (response.status_code != expected_status_code):
            logger.warning(f"unexpected respons code for url: {url}. Expected: {expected_status_code}, Actual: {response.status_code}.\
                           Response content: {response.content}")
        else:
            logger.info(f"The response code matched")

        assert response.status_code  == expected_status_code, f"Code Mismatch. Expected: {expected_status_code}, \
            Actual: {response.status_code}. URL: {url}"
 