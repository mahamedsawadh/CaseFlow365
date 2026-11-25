
const form = document.getElementById("requestForm");
const message = document.getElementById("message");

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

  if (!requester || !subject || !description) {
    message.textContent = "Please complete all required fields.";
    return;
  }

  const request = {
    requester: requester,
    subject: subject,
    priority: priority,
    description: description,
    status: "New"
  };

  console.log("Request created locally:", request);

message.textContent =
  "Success! Your " + request.priority +
  " priority request has been submitted: " +
  request.subject;

  form.reset();
});
