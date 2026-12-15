# setup = create a new application

from clients.api_client import APIClient
from configs.settings import BASE_URL

# Create instance of the authenticate API Client
api_client = APIClient()

#  creare the payload
payload = {
        "company_name": "Manny test delete company",
        "job_url": "https://example.com/jobs/api-test-engineer",
        "location": "Remote",
        "next_action": "Follow up with recruiter",
        "notes": "Submitted through indeed",
        "remote_type": "remote",
        "role_title": "API Test Engineer",
        "salary_range": "$100k - $130k",
        "status": "applied"
        }

#  make the api call to create a new application
url = f"{BASE_URL}/api/v1/applications"
create_application_json=api_client.post_json(url=url,payload=payload,expected_status_code=201)
application_id = create_application_json["id"]

# test = Delete the application and then try to get it
# Delete the application
delete_application_url = f"{BASE_URL}/api/v1/applications/{application_id}"
delete_response = api_client.delete(url=delete_application_url,expected_status_code=204)
print(delete_response)


def test_get_deleted_application():
    url = f"{BASE_URL}/api/v1/applications/{application_id}"
    response = api_client.get(url=url,expected_status_code=404)
    assert response.status_code == 404, f"The Application deletion failed, the get call is successful."

