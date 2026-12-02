
import requests


class CaseFlowClient:
    """Client for the local CaseFlow365 practice API."""

    def __init__(self, base_url="http://127.0.0.1:8000"):
        self.base_url = base_url.rstrip("/")

    def get_requests(self):
        """Retrieve all service requests."""

        response = requests.get(
            f"{self.base_url}/requests",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    def create_request(self, request_name, priority):
        """Create a new service request."""

        payload = {
            "request_name": request_name,
            "priority": priority
        }

        response = requests.post(
            f"{self.base_url}/requests",
            json=payload,
            timeout=10
        )

        response.raise_for_status()

        return response.json()
