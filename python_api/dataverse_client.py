
import os

# Read the environment address from a local setting.
DATAVERSE_URL = os.getenv("DATAVERSE_URL", "").rstrip("/")

ENTITY_SET = "cf_servicerequests"

if not DATAVERSE_URL:
    print("DATAVERSE_URL is not configured.")
else:
    endpoint = (
        f"{DATAVERSE_URL}/api/data/v9.2/"
        f"{ENTITY_SET}"
    )

    print("Dataverse API endpoint:")
    print(endpoint)

    print("\nHTTP Method: GET")
    print("Authentication: Required")
    print("Request status: Prepared, not sent")
