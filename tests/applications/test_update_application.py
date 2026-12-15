from clients.api_client import APIClient
from configs.settings import BASE_URL

# Create instance of the authenticate API Client
api_client = APIClient()

#  creare the payload
payload = {
        "company_name": "Manny test comp",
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


# Update the application
update_url = f"{url}/{application_id}"
update_payload = {
                "status": "in_progress"
                }
update_json_response = api_client.patch_json(url=update_url, payload=update_payload)

# Verify the update status
def test_update_json():
    assert update_json_response["status"] == update_payload["status"]


# Delete the application
# Clean up or tear down: delete the application
delete_application_url = f"{BASE_URL}/api/v1/applications/{application_id}"
delete_response = api_client.delete(url=delete_application_url,expected_status_code=204)
