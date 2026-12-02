# CaseFlow365 — Python API Development and Dataverse Client Testing

**Project:** CaseFlow365 Request Manager  
**Technology Stack:** Python 3.11, Python Requests, Microsoft Dataverse Web API, HTTP, JSON  
**Component:** Python API Server and Reusable Client  
**Status:** Local integration implemented and tested; Dataverse client validated through mocked HTTP tests  
**Implementation Date:** December 1, 2026

---

## 1. Executive Summary

Designed, developed, and tested a Python-based Application Programming Interface (API) implementation as part of the CaseFlow365 service request management solution.

The implementation demonstrates client-server communication, HTTP request handling, structured data exchange, input validation, exception handling, reusable Python components, and automated testing.

A local REST-style API was developed to support service request retrieval and creation through HTTP GET and POST operations.

The implementation was extended through a reusable Python client class and a separate Microsoft Dataverse Web API client component.

Dataverse client functionality was validated using controlled mock responses, including verification of request construction, Open Data Protocol (OData) query parameters, authorization headers, response parsing, and HTTP error propagation.

## 2. Business Objective

Service request management systems frequently require integration with applications beyond their primary user interface.

An API enables external applications to exchange structured information through defined communication interfaces.

The CaseFlow365 Python implementation demonstrates how service request information can be retrieved, submitted, validated, and processed programmatically.

The architecture also illustrates how an external Python integration can be structured for interaction with Microsoft Dataverse.

## 3. Solution Architecture

### 3.1 Local API Server

**File:** `python_api/api_server.py`

Developed using Python's built-in `http.server` module.

The server exposes a local API endpoint:

`http://127.0.0.1:8000/requests`

The endpoint supports:

| HTTP Method | Operation | Successful Status |
|---|---|---|
| GET | Retrieve service requests | 200 OK |
| POST | Create a new service request | 201 Created |

Records are represented as JSON objects containing:

- Request identifier
- Request name
- Priority
- Status

The implementation uses an in-memory Python list as a temporary data store.

Records created during a running server session are retained in memory but are not persisted across server restarts.

### 3.2 Python API Client

**File:** `python_api/api_client.py`

Implemented a Python client using the Requests library.

The client performs the following operations:

1. Retrieves the existing service request collection.
2. Submits a new service request using an HTTP POST operation.
3. Retrieves the updated collection.
4. Displays the returned status codes and response data.

### 3.3 Reusable Client Component

**File:** `python_api/caseflow_client.py`

Implemented a reusable `CaseFlowClient` class that encapsulates HTTP communication.

The class includes:

- `__init__()` — Initializes client configuration.
- `get_requests()` — Retrieves service requests.
- `create_request()` — Submits a new service request.

The component separates API request logic from application-specific execution code.

## 4. Input Validation and Error Handling

The local API validates incoming request data before creating new records.

Validation includes:

- Ensuring the request body contains valid JSON.
- Confirming the submitted data is a JSON object.
- Requiring a non-empty request name.
- Restricting Priority values to Low, Medium, or High.
- Enforcing a request-body size limit.

The API returns appropriate HTTP status codes when requests cannot be processed.

| Status | Description | Scenario |
|---|---|---|
| 200 | OK | Successful GET request |
| 201 | Created | Successful POST request |
| 400 | Bad Request | Invalid Priority or request data |
| 404 | Not Found | Unknown API endpoint |

The server uses URL parsing to separate endpoint paths from query parameters.

This allows the `/requests` endpoint to be recognized even when the requested URL includes additional query parameters.

Client-side exception handling uses the Requests library's `raise_for_status()` method to identify unsuccessful HTTP responses.

## 5. Local API Testing

### Test 1 — Retrieve Service Requests

**Operation:** HTTP GET `/requests`

**Expected result:** The server returns the existing service request collection.

**Actual result:** Passed — HTTP 200.

### Test 2 — Create Service Request

**Operation:** HTTP POST `/requests`

**Test input:** A new High-priority service request.

**Expected result:** The server creates a new record and returns HTTP 201.

**Actual result:** Passed — HTTP 201.

### Test 3 — Verify Record Creation

**Operation:** HTTP GET `/requests`

**Expected result:** The newly created request appears in the returned collection.

**Actual result:** Passed.

### Test 4 — Invalid Priority

**Input:** Priority = Critical

**Expected result:** The request is rejected with HTTP 400.

**Actual result:** Passed — HTTP 400.

### Test 5 — Unknown Endpoint

**Operation:** HTTP GET `/nonexistent`

**Expected result:** HTTP 404.

**Actual result:** Passed — HTTP 404.

### Test 6 — Data Integrity

**Expected result:** Rejected requests do not create additional records.

**Actual result:** Passed.

### Test 7 — Reusable Client

**Expected result:** A reusable client creates one request and increases the returned record count by one.

**Actual result:** Passed.

The client test verified that a Medium-priority request was created successfully and that the collection increased from five to six records during the observed test execution.

## 6. Microsoft Dataverse Web API Client

**File:** `python_api/dataverse_request_builder.py`

Implemented a reusable `DataverseClient` class for constructing read-only Dataverse Web API requests.

The client is designed to use:

- HTTPS connections.
- Bearer token authorization.
- JSON responses.
- OData query parameters.
- Configurable request limits.
- HTTP error propagation.

### Endpoint Construction

The client constructs a Dataverse endpoint using the verified entity set name:

`cf_servicerequests`

Endpoint structure:

`https://[environment]/api/data/v9.2/cf_servicerequests`

### OData Parameters

The implementation uses:

- `$select=cf_servicerequestid`
- `$top=5` or another validated limit

The `$select` parameter limits the returned columns.

The `$top` parameter limits the number of requested records.

### Configuration Validation

The client rejects invalid configuration before attempting an HTTP request.

The following tests passed:

| Test | Result |
|---|---|
| Reject non-HTTPS environment URL | Passed |
| Reject missing access token | Passed |
| Reject query limit outside supported range | Passed |

## 7. Mock-Based Testing

**File:** `python_api/test_dataverse_mock.py`

Used Python's `unittest.mock` library to validate the Dataverse client without contacting the live Microsoft Dataverse service.

The HTTP session's GET method was temporarily replaced with a mock implementation.

### Test Results

| Test | Result |
|---|---|
| Parse mocked Dataverse response containing two records | Passed |
| Verify endpoint, OData parameters, and timeout | Passed |
| Verify Authorization and Accept headers | Passed |
| Verify HTTP 403 Forbidden error propagation | Passed |

**Overall result: Four of four mock verification checks passed.**

### Testing Methodology

The mock implementation returned controlled fictional responses.

`patch.object()` replaced the HTTP GET operation during testing.

`assert_called_once_with()` verified the request's expected endpoint and parameters.

A simulated `HTTPError` verified that unsuccessful responses were not silently treated as successful.

These tests validate client behaviour independently of live authentication and external service availability.

## 8. Authentication and Authorization

The Dataverse client is structured to accept an OAuth 2.0 Bearer access token.

The Authorization header follows this format:

`Authorization: Bearer [access-token]`

Authentication establishes the identity represented by the access token.

Authorization determines whether that identity has the required permissions to access Dataverse resources.

The implementation does not embed account passwords, application secrets, or real access tokens in source code.

### Integration Scope

The local API and reusable Python client were executed successfully.

The Dataverse request-building component was validated through configuration checks and mock-based unit testing.

A live authenticated Dataverse Web API request was not executed as part of the verified implementation.

## 9. Design Considerations

**Modularity:** HTTP operations are encapsulated in reusable Python classes.

**Validation:** Invalid inputs are rejected before record creation or network requests.

**Exception handling:** Unsuccessful HTTP responses are surfaced through exceptions.

**Security:** Dataverse requests are designed to require HTTPS and Bearer token authorization.

**Testability:** Mocked dependencies enable repeatable unit tests without external connectivity.

**Data minimization:** OData query options restrict requested fields and record counts.

**Scope isolation:** The local API uses synthetic records and does not modify Microsoft Dataverse.

## 10. Technical Skills Demonstrated

- Python application development
- REST-style API design
- HTTP GET and POST methods
- JSON serialization and parsing
- Client-server communication
- Python classes and reusable methods
- Input validation
- Exception handling
- URL parsing
- HTTP response status interpretation
- Automated assertions
- Unit testing using `unittest.mock`
- Mocked HTTP response testing
- Dataverse Web API request construction
- OData query parameters
- Authentication header configuration
- Git and GitHub version control

## 11. Implementation Evidence

### Local API — GET Response

![Local API GET Response](../screenshots/day06-api-get.png)

### HTTP POST — Record Creation

![Local API POST Response](../screenshots/day06-api-post.png)

### Error Handling and Validation

![API Validation Tests](../screenshots/day06-api-validation.png)

### Dataverse Mock Testing

![Dataverse Mock Test Results](../screenshots/day06-dataverse-mock-tests.png)

## 12. Conclusion

The CaseFlow365 Python integration demonstrates the development and testing of reusable API components for service request management.

The local implementation successfully supports HTTP GET and POST operations, validates incoming data, handles invalid requests, and verifies record creation.

The Dataverse client component demonstrates secure request configuration, OData query construction, and repeatable mock-based testing.

Together, these components provide a tested foundation for Python-based integration with Microsoft Dataverse and other HTTP services.