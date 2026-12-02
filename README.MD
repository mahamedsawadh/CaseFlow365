
# CaseFlow365

## Enterprise Service Request Management Application

CaseFlow365 is a portfolio project designed to demonstrate
web development, business process automation, and enterprise
application development concepts.

## Business Problem

Organizations require efficient methods to receive, track,
prioritize, and resolve service requests.

CaseFlow365 aims to provide a centralized request-management
application with clear workflows and reporting capabilities.

## Technologies

Currently implemented:
- HTML5
- CSS3
- JavaScript
- Git and GitHub

Planned:
- Microsoft Dataverse
- Microsoft Power Apps
- Power Automate
- Python and REST APIs
- C# business logic examples

## Day 1 Features

- Service request submission form
- Required-field validation
- Priority selection
- JavaScript event handling
- Local request object creation
- Browser console debugging

## Current Limitations

- No persistent database
- No user authentication
- No backend API
- No production deployment

## Development Roadmap

Day 2: Interactive interface and request tracking
Day 3: Dataverse data modelling
Day 4: JavaScript business logic
Day 5: Workflow automation
Day 6: Python and APIs
Day 7: Data migration
Day 8: C# plugin concepts
Day 9: Testing and security
Day 10: Portfolio preparation
Day 11: Final review

## Data Protection

All demonstration data is synthetic.
No confidential information or real client records are used.

## Application Screenshot

![CaseFlow365](screenshots/day01-request-form.png)

## Day 2 — Interactive Dashboard

New functionality:
- JavaScript array for storing requests temporarily
- Automatic request ID generation
- Interactive request table
- Priority filtering
- Dynamic dashboard statistics
- Input validation
- Safe text rendering

Limitations:
- Requests disappear when the page is refreshed
- No Dataverse integration yet
- No authentication or authorization

Testing:
- Valid submission
- Missing required fields
- Priority filtering
- Statistics verification
- Browser refresh
- HTML injection displayed as text

### Day 2 Dashboard

![CaseFlow365 Dashboard](screenshots/day02-dashboard.png)


## Day 3 — Microsoft Dataverse and Power Apps

### Development milestone

Built a working Microsoft Power Apps model-driven
application backed by Microsoft Dataverse.

### Implemented functionality

- Created CaseFlow Team and Service Request tables
- Configured custom Priority and Status choices
- Created a lookup relationship between the tables
- Built the CaseFlow365 Request Manager application
- Customized the Service Request main form
- Configured five-column service request views
- Created High Priority Requests public view
- Created Unresolved Requests public view
- Verified persistent records after refresh
- Tested dynamic filtering after status changes

### Technical architecture

[Read the Day 3 architecture document](docs/day03-architecture.md)

### Application screenshots

#### Service Request list

![Service Request list](screenshots/day03-service-requests-view.png)

#### Service Request form

![Service Request form](screenshots/day03-service-request-form.png)

#### High Priority Requests

![High Priority Requests](screenshots/day03-high-priority-view.png)

#### Unresolved Requests

![Unresolved Requests](screenshots/day03-unresolved-view.png)

### Development status

The Microsoft Dataverse-backed application is a
working educational prototype.

The standalone JavaScript application remains
separate and is not yet integrated with Dataverse.

All data is synthetic. No confidential records
are used.


## Day 4 — JavaScript Application Customization

### Development objective

Add custom JavaScript behaviour to the CaseFlow365
model-driven application.

### Source code

[scripts/caseflow-form.js](scripts/caseflow-form.js)

### Technical documentation

[Day 4 Client-Side Scripting](docs/day04-client-scripting.md)

### JavaScript concepts

- JavaScript web resources
- Event-driven programming
- OnLoad and OnChange event handlers
- Execution context
- Form context
- Dataverse logical column names
- Form notifications
- Client Application Programming Interface (Client API)

### Intended application behaviour

- Display a notification for High-priority requests
- Clear the notification for Medium and Low priorities
- Respond when the form loads or Priority changes

### Implementation status

JavaScript source code created.
Live functionality is pending final testing.

### Limitations

- The script provides client-side feedback only.
- No automated email or escalation is implemented.
- No server-side enforcement is implemented.
```

After testing succeeds, change the implementation status to reflect the actual verified results and add the screenshot links.

Save with `Ctrl + S`.

## Step 7 — Preview your documentation

Before uploading to GitHub:

1. Open `README.MD` in Visual Studio Code.
2. Press `Ctrl + Shift + V` to open the rendered Markdown preview.
3. Verify the Day 4 heading appears.
4. Click the link to `day04-client-scripting.md`.
5. Confirm the document contains your technical explanation.
6. Verify the JavaScript source link points to `scripts/caseflow-form.js`.

This is the same method we used to troubleshoot your Day 3 architecture documentation.

---

# Step 8 — Publish your Day 4 work to GitHub

## 8.1 Open the Visual Studio Code terminal

Select **Terminal → New Terminal**.

You should see a path similar to:

```powershell
PS C:\Users\Thinkpad X1 Carbon\OneDrive\Documents\CaseFlow365>
```

## 8.2 Check the Git status

Run:

```powershell
git status
```

You should see your modified README and new files.

For example:

```text
Changes not staged for commit:
    modified: README.MD

Untracked files:
    docs/day04-client-scripting.md
    scripts/caseflow-form.js
```

## 8.3 Stage your files

Run:

```powershell
git add README.MD docs/day04-client-scripting.md scripts/caseflow-form.js
```

If you've captured and reviewed the two Day 4 screenshots, stage those too:

```powershell
git add screenshots/day04-high-priority-warning.png screenshots/day04-warning-cleared.png
```

Only run the screenshot command if both files actually exist.

### What does Git add do?

`git add` places file changes into the **Git staging area**.

The staging area is a temporary preparation area for changes that will be included in the next Git commit.

It does not upload anything to GitHub.

## 8.4 Verify staged changes

Run:

```powershell
git diff --cached --stat
```

This displays a summary of changes you are about to commit.

Then run:

```powershell
git status
```

You should see your Day 4 files under **Changes to be committed**.

## 8.5 Create your Git commit

Run:

```powershell
git commit -m "Day 4 - Add Power Apps JavaScript customization"
```

This records a snapshot of the staged work in your local Git repository.

## 8.6 Upload to GitHub

Run:

```powershell
git push origin main
```

### What is a Git push?

A *Git push* transfers your local commits to a remote repository.

In our project:

- **Local repository:** CaseFlow365 on your laptop.
- **Remote repository:** CaseFlow365 on GitHub.
- **Branch:** `main`.

## 8.7 Verify GitHub

Open your CaseFlow365 GitHub repository and confirm:

- `scripts/caseflow-form.js` is visible and contains your JavaScript.
- `docs/day04-client-scripting.md` displays the technical document.
- The Day 4 README section is displayed.
- Any included screenshots render properly.

Run one final terminal command:

```powershell
git status
```

Expected result:

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```
### Day 4 — JavaScript Notification Screenshots

#### High-priority warning
![High Priority Warning](screenshots/day04-high-priority-warning.png)

#### Warning cleared
![Warning Cleared](screenshots/day04-warning-cleared.png)
---

## Day 5 — Automated Workflow Development and Dataverse Integration

### Overview

Developed and implemented a Microsoft Power Automate cloud workflow that automatically evaluates newly created service requests, applies priority-based processing logic, and generates persistent processing records in Microsoft Dataverse.

The implementation extends CaseFlow365's application functionality through event-driven automation, conditional processing, and relational data integration.

### Key Features

- **Automated Request Processing:** Detects newly created Service Request records using a Microsoft Dataverse trigger.
- **Priority-Based Classification:** Evaluates request priority and directs execution through the appropriate conditional branch.
- **Persistent Automation Logging:** Creates a corresponding record in the CaseFlow Automation Log table.
- **Relational Data Integration:** Associates each automation log with its originating Service Request through a Dataverse lookup relationship.
- **Dynamic Data Mapping:** Uses trigger outputs and expressions to populate log information automatically.
- **Processing History:** Provides a dedicated Automation Processing History view for reviewing workflow outcomes and associated requests.
- **Execution Monitoring:** Supports workflow validation and troubleshooting through Power Automate run history.

### Technical Implementation

**Platform:** Microsoft Power Automate and Microsoft Dataverse  
**Flow:** CaseFlow365 - Evaluate New Service Request  
**Trigger:** When a row is added, modified or deleted  
**Change type:** Added  
**Source table:** Service Requests  
**Destination table:** CaseFlow Automation Logs

The workflow evaluates the configured Priority choice value and executes one of two processing paths:

- **High Priority:** Generates a High-priority processing record.
- **Standard Priority:** Generates a Standard-priority processing record.

Both paths create persistent records associated with the original service request.

### Testing and Validation

The workflow was validated using synthetic service requests representing both High- and Low-priority scenarios.

| Test Scenario | Result |
|---|---|
| Dataverse trigger execution | Passed |
| High-priority conditional processing | Passed |
| Standard-priority conditional processing | Passed |
| Automation Log record creation | Passed |
| Source Request lookup relationship | Passed |

Both processing branches executed successfully, and the resulting Dataverse records were verified against their originating service requests.

### Technical Documentation

[Day 5 — Power Automate and Dataverse Integration](docs/day05-power-automate.md)

### Implementation Evidence

**Workflow Architecture**

![Power Automate Workflow](screenshots/day05-flow-design.png)

**High-Priority Processing**

![High Priority Workflow Execution](screenshots/day05-high-priority-run.png)

**Standard-Priority Processing**

![Standard Priority Workflow Execution](screenshots/day05-standard-priority-run.png)

**Automation Processing History**

![Automation Processing History](screenshots/day05-automation-history.png)

### Technologies and Competencies

Microsoft Power Automate · Microsoft Dataverse · Microsoft Power Apps · Cloud Workflow Automation · Conditional Logic · Dynamic Content · Data Integration · Lookup Relationships · Workflow Testing · Application Lifecycle Management (ALM)

## Day 6 — Python API Development and Integration Testing

### Overview

Developed a Python-based API implementation supporting client-server communication, service request retrieval, record creation, validation, and automated testing.

The implementation includes a local REST-style API, reusable Python client components, and a Microsoft Dataverse Web API client validated through mock-based unit testing.

### Key Features

- **Local API Server:** Supports HTTP GET and POST operations for service request management.
- **JSON Data Exchange:** Uses structured JSON request and response bodies.
- **Request Validation:** Rejects invalid priorities, missing required information, and malformed input.
- **HTTP Error Handling:** Returns and processes appropriate error responses.
- **Reusable Python Client:** Encapsulates API operations in a maintainable class structure.
- **Automated Testing:** Verifies record creation, data integrity, and client behaviour.
- **Dataverse Web API Integration Design:** Constructs authenticated request configurations using verified Dataverse table metadata.
- **Mock Testing:** Validates API endpoint construction, OData parameters, authentication headers, and error handling without live Dataverse access.

### Technical Implementation

**Programming Language:** Python 3.11  
**HTTP Client:** Python Requests  
**Local Server:** Python `http.server`  
**Testing Framework:** Python `unittest.mock`  
**Data Format:** JavaScript Object Notation (JSON)  
**Dataverse Entity Set:** `cf_servicerequests`

### Test Results

| Test Scenario | Result |
|---|---|
| HTTP GET request | Passed — 200 |
| HTTP POST request | Passed — 201 |
| New record verification | Passed |
| Invalid Priority validation | Passed — 400 |
| Unknown endpoint handling | Passed — 404 |
| Reusable client assertions | Passed |
| Dataverse configuration validation | Passed — 3/3 |
| Dataverse mock verification | Passed — 4/4 |

### Implementation Scope

The local Python API and reusable client were executed and tested successfully.

The Microsoft Dataverse Web API client was validated through mock-based testing. Live authenticated Dataverse connectivity was not tested.

### Source Code

[Python API Implementation](python_api/)

### Technical Documentation

[Day 6 — Python API Development and Dataverse Client Testing](docs/day06-python-api.md)

### Implementation Evidence

**Local API Response**

![Day 6 API GET](screenshots/day06-api-get.png)

**HTTP POST Record Creation**

![Day 6 API POST](screenshots/day06-api-post.png)

**Input Validation and Error Handling**

![Day 6 Validation](screenshots/day06-api-validation.png)

**Dataverse Mock Tests**

![Day 6 Mock Testing](screenshots/day06-dataverse-mock-tests.png)

### Technologies and Competencies

Python · HTTP · REST APIs · JSON · Python Requests · Object-Oriented Programming (OOP) · Input Validation · Exception Handling · Microsoft Dataverse Web API · Open Data Protocol (OData) · Unit Testing · Mocking · Git · GitHub