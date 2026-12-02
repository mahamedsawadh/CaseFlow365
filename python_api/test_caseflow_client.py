
from caseflow_client import CaseFlowClient

client = CaseFlowClient()

# Retrieve the current service requests.
print("Retrieving service requests...")

existing_requests = client.get_requests()

print("Existing request count:", len(existing_requests))


# Create a new service request.
print("\nCreating a new service request...")

new_request = client.create_request(
    request_name="Reusable Client Test",
    priority="Medium"
)

print("Created request:", new_request)


# Verify that the request was added.
print("\nVerifying the result...")

updated_requests = client.get_requests()

print("Updated request count:", len(updated_requests))

assert len(updated_requests) == len(existing_requests) + 1

assert new_request["priority"] == "Medium"

print("\nAll verification checks passed!")
