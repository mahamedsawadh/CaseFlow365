
import requests

# Address of our local Python API.
BASE_URL = "http://127.0.0.1:8000"

# Step 1: Retrieve existing records.
response = requests.get(
    f"{BASE_URL}/requests",
    timeout=10
)

print("GET Status:", response.status_code)
print("Existing requests:", response.json())

# Step 2: Prepare a new request.
new_request = {
    "request_name": "Day 6 Python API Test",
    "priority": "High"
}

# Step 3: Send the request to the server.
response = requests.post(
    f"{BASE_URL}/requests",
    json=new_request,
    timeout=10
)

print("\nPOST Status:", response.status_code)
print("Created record:", response.json())

# Step 4: Retrieve the updated records.
response = requests.get(
    f"{BASE_URL}/requests",
    timeout=10
)

print("\nFinal GET Status:", response.status_code)
print("Total requests:", len(response.json()))
print("Updated requests:", response.json())
