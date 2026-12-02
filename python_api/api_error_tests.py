
import requests

BASE_URL = "http://127.0.0.1:8000"


def display_response(test_name, response):
    print(f"\n--- {test_name} ---")
    print("HTTP status:", response.status_code)
    print("Response:", response.json())


# Test 1: Submit an invalid Priority.
invalid_request = {
    "request_name": "Invalid Priority Test",
    "priority": "Critical"
}

response = requests.post(
    f"{BASE_URL}/requests",
    json=invalid_request,
    timeout=10
)

display_response("Test 1: Invalid Priority", response)


# Test 2: Request a nonexistent endpoint.
response = requests.get(
    f"{BASE_URL}/nonexistent",
    timeout=10
)

display_response("Test 2: Unknown Endpoint", response)


# Test 3: Verify the original requests are unchanged.
response = requests.get(
    f"{BASE_URL}/requests",
    timeout=10
)

display_response("Test 3: Existing Requests", response)

print("\nTotal requests:", len(response.json()))
