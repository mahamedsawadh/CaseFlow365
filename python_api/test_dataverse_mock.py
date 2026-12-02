
from unittest.mock import Mock, patch
import requests

from dataverse_request_builder import DataverseClient


TEST_URL = "https://example.crm.dynamics.com"
TEST_TOKEN = "fictional-test-token"

client = DataverseClient(
    environment_url=TEST_URL,
    access_token=TEST_TOKEN
)


# TEST 1: Simulate a successful HTTP 200 response.

fake_response = Mock()
fake_response.status_code = 200

fake_response.json.return_value = {
    "value": [
        {"cf_servicerequestid": "test-id-001"},
        {"cf_servicerequestid": "test-id-002"}
    ]
}

fake_response.raise_for_status.return_value = None

with patch.object(
    client.session,
    "get",
    return_value=fake_response
) as mock_get:

    records = client.get_service_requests(limit=2)

    assert len(records) == 2
    assert records[0]["cf_servicerequestid"] == "test-id-001"

    mock_get.assert_called_once_with(
        f"{TEST_URL}/api/data/v9.2/cf_servicerequests",
        params={
            "$select": "cf_servicerequestid",
            "$top": 2
        },
        timeout=30
    )

print("Test 1 passed: Records parsed correctly.")
print("Test 2 passed: Endpoint and query parameters correct.")


# TEST 3: Verify authentication headers.

assert client.session.headers["Authorization"] == (
    f"Bearer {TEST_TOKEN}"
)

assert client.session.headers["Accept"] == "application/json"

print("Test 3 passed: Authentication headers configured.")


# TEST 4: Simulate HTTP 403 Forbidden.

error_response = Mock()
error_response.status_code = 403

error_response.raise_for_status.side_effect = (
    requests.exceptions.HTTPError(
        "403 Client Error: Forbidden"
    )
)

with patch.object(
    client.session,
    "get",
    return_value=error_response
):

    try:
        client.get_service_requests(limit=2)

        raise AssertionError(
            "Expected an HTTPError for status 403"
        )

    except requests.exceptions.HTTPError:
        print("Test 4 passed: HTTP 403 error propagated.")


print("\nAll four mock verification checks passed!")
