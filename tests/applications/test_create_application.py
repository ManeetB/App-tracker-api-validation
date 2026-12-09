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

#  make the api call
url = f"{BASE_URL}/api/v1/applications"
create_application_json=api_client.post_json(url=url,payload=payload,expected_status_code=201)


#  validate the response
def test_id_type():
    assert isinstance(create_application_json["id"], int), f"Unexpected Id type. Expected: int, Acutal: {type(create_application_json["id"])}"

def test_company_name():
    assert create_application_json['company_name'] == payload["company_name"]

def test_job_url():
    assert create_application_json['job_url'] == payload["job_url"]

def test_location():
    assert create_application_json['location'] == payload["location"]

def test_description():
    assert create_application_json['description'] == None

#  do a get call to verify the data
application_id = create_application_json['id']
get_application_url = f"{BASE_URL}/api/v1/applications/{application_id}"
get_application_json = api_client.get_json(get_application_url)


def test_application_company_name():
    assert get_application_json['company_name'] == payload["company_name"], f"unexpected \
        company name: {get_application_json['company_name']}, Expected: {payload['company_name']}"

# Clean up or tear down: delete the application
delete_application_url = f"{BASE_URL}/api/v1/applications/{application_id}"
delete_response = api_client.delete(url=delete_application_url,expected_status_code=204)
