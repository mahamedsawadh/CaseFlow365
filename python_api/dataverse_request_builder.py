
import os
import requests


class DataverseClient:
    """Read-only client for Microsoft Dataverse."""

    def __init__(self, environment_url, access_token):
        if not environment_url.startswith("https://"):
            raise ValueError("Dataverse requires an HTTPS URL.")

        if not access_token:
            raise ValueError("An access token is required.")

        self.base_url = environment_url.rstrip("/")
        self.session = requests.Session()

        self.session.headers.update({
            "Authorization": f"Bearer {access_token}",
            "Accept": "application/json",
            "OData-Version": "4.0",
            "OData-MaxVersion": "4.0"
        })

    def get_service_requests(self, limit=5):
        if not isinstance(limit, int) or not 1 <= limit <= 100:
            raise ValueError("Limit must be an integer from 1 to 100.")

        endpoint = (
            f"{self.base_url}/api/data/v9.2/"
            "cf_servicerequests"
        )

        params = {
            "$select": "cf_servicerequestid",
            "$top": limit
        }

        response = self.session.get(
            endpoint,
            params=params,
            timeout=30
        )

        response.raise_for_status()
        return response.json().get("value", [])
