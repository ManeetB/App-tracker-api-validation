import requests
from configs.settings import BASE_URL

url = f"{BASE_URL}/api/v1/public/demo-stats"
response  = requests.get(url)
response_data = response.json()


def test_status_code():
    # Validate the status code of the response.
    assert response.status_code == 200, f"Wrong status code, actual status code is {response.status_code}"

def test_key_count(): 
    # validate the number of keys
    assert len(response_data.keys()) == 2, f"the response keys are mismatched"

def test_keys_data_types():
    # validate the data type of the keys in the response
    assert isinstance(response_data["total_seeded_applications"], int), f"the \"total_seeded_applications\" key has an unexpected data type. Expected data type of key is int"
    assert isinstance(response_data["status_counts"], dict), f"the \"total_seeded_applications\" key has an unexpected data type. Expected data type of key is dict"


def test_sub_key_data_types():
    # validate the key names of "status_counts"
    status_counts = response_data["status_counts"]

    for k, v in status_counts.items():
        assert isinstance(v,int), f"Error: Unexpected data type found in key value  = {k}."