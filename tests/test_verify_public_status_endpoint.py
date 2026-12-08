import requests

from configs.settings import BASE_URL

def test_verify_public_status_endpoint():

    """
        Example response body:
        {
        "app_name": "SuperSQA Job Tracker",
        "api_version": "v1",
        "environment": "local",
        "server_time": "2026-12-08T00:56:36.121431Z"
        }
    """
    # make the call to the endopoint
    url = f"{BASE_URL}/api/v1/public/status"
    response = requests.get(url)

    # verify the status code
    assert response.status_code == 200, f"The status code is not 200, the actual status code id {response.status_code}"

    # verify the body
    response_body = response.json()

    app_name = response_body["app_name"]
    assert app_name == "SuperSQA Job Tracker"
    assert response_body["api_version"] == "v1"


