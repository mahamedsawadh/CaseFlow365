
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

# Fictional service requests for our practice API.
requests_data = [
    {
        "id": 1,
        "request_name": "Dashboard Access",
        "priority": "High",
        "status": "New"
    },
    {
        "id": 2,
        "request_name": "Password Reset",
        "priority": "Low",
        "status": "Resolved"
    }
]


class CaseFlowHandler(BaseHTTPRequestHandler):

    def send_json(self, status_code, data):
        # Convert the Python data into JSON.
        response_body = json.dumps(data).encode("utf-8")

        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response_body)))
        self.end_headers()

        self.wfile.write(response_body)

    def do_GET(self):
        if self.path == "/requests":
            self.send_json(200, requests_data)
        else:
            self.send_json(404, {"error": "Endpoint not found"})

    def do_POST(self):
        if self.path != "/requests":
            self.send_json(404, {"error": "Endpoint not found"})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))

            if length <= 0 or length > 10000:
                self.send_json(400, {"error": "Invalid request size"})
                return

            raw_body = self.rfile.read(length)
            new_request = json.loads(raw_body)

        except (ValueError, UnicodeDecodeError):
            self.send_json(400, {"error": "Invalid JSON"})
            return

        if not isinstance(new_request, dict):
            self.send_json(400, {"error": "Expected a JSON object"})
            return

        name = new_request.get("request_name")
        priority = new_request.get("priority")

        if not isinstance(name, str) or not name.strip():
            self.send_json(400, {"error": "Request name is required"})
            return

        if priority not in ("Low", "Medium", "High"):
            self.send_json(400, {"error": "Invalid priority"})
            return

        new_id = max(
            (item["id"] for item in requests_data),
            default=0
        ) + 1

        record = {
            "id": new_id,
            "request_name": name.strip(),
            "priority": priority,
            "status": "New"
        }

        requests_data.append(record)

        self.send_json(201, record)


server = HTTPServer(("127.0.0.1", 8000), CaseFlowHandler)

print("CaseFlow365 Practice API running")
print("Open http://127.0.0.1:8000/requests")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
finally:
    server.server_close()
