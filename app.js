
"use strict";

// DAY 2: CaseFlow365 Request Management

// Store requests temporarily in browser memory.
const requests = [];

let nextRequestId = 1;

// Find our HTML elements.
const form = document.getElementById("requestForm");
const message = document.getElementById("message");

const table = document.getElementById("requestTable");
const priorityFilter = document.getElementById("priorityFilter");

const totalRequests = document.getElementById("totalRequests");
const highPriority = document.getElementById("highPriority");
const newRequests = document.getElementById("newRequests");

// Handle new form submissions.
form.addEventListener("submit", function(event) {
  event.preventDefault();

  const requester =
    document.getElementById("requester").value.trim();

  const subject =
    document.getElementById("subject").value.trim();

  const priority =
    document.getElementById("priority").value;

  const description =
    document.getElementById("description").value.trim();

  // Validate user input.
  if (!requester || !subject || !description) {
    message.textContent =
      "Please complete all required fields.";
    return;
  }

  // Create the service request object.
  const request = {
    id: nextRequestId,
    requester: requester,
    subject: subject,
    priority: priority,
    description: description,
    status: "New"
  };

  // Increase the ID for the next request.
  nextRequestId++;

  // Add this object to our array.
  requests.push(request);

  console.log("Request created:", request);

  message.textContent =
    "Request #" + request.id + " created locally.";

  // Update the dashboard.
  updateDashboard();

  // Clear the form.
  form.reset();
});

// Calculate statistics.
function updateStatistics() {
  totalRequests.textContent = requests.length;

  const highCount = requests.filter(function(request) {
    return request.priority === "High";
  }).length;

  highPriority.textContent = highCount;

  const newCount = requests.filter(function(request) {
    return request.status === "New";
  }).length;

  newRequests.textContent = newCount;
}

// Display service requests in the table.
function renderRequests() {
  const selectedPriority = priorityFilter.value;

  const filteredRequests = requests.filter(function(request) {
    return selectedPriority === "All" ||
           request.priority === selectedPriority;
  });

  // Remove previous table rows.
  table.replaceChildren();

  // Create a row for each request.
  filteredRequests.forEach(function(request) {
    const row = document.createElement("tr");

    const values = [
      request.id,
      request.subject,
      request.priority,
      request.status
    ];

    values.forEach(function(value) {
      const cell = document.createElement("td");

      // textContent treats user input as text,
      // rather than interpreting it as HTML.
      cell.textContent = value;

      row.appendChild(cell);
    });

    table.appendChild(row);
  });
}

// Refresh dashboard contents.
function updateDashboard() {
  updateStatistics();
  renderRequests();
}

// Update the table when the filter changes.
priorityFilter.addEventListener("change", function() {
  renderRequests();
});

// Initialize dashboard.
updateDashboard();
