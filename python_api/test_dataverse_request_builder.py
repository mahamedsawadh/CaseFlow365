
from dataverse_request_builder import DataverseClient

# Test 1: Reject an insecure connection.
try:
    DataverseClient(
        "http://example.invalid",
        "test-token"
    )
except ValueError as error:
    print("Test 1 passed:", error)

# Test 2: Reject missing authentication.
try:
    DataverseClient(
        "https://example.invalid",
        ""
    )
except ValueError as error:
    print("Test 2 passed:", error)

# Test 3: Validate query limits.
client = DataverseClient(
    "https://example.invalid",
    "test-token"
)

try:
    client.get_service_requests(limit=0)
except ValueError as error:
    print("Test 3 passed:", error)

print("Local validation tests completed.")
