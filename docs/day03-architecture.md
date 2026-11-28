# CaseFlow365 — Day 3 Technical Architecture

## 1. Project overview

**Application:** CaseFlow365 Request Manager  
**Platform:** Microsoft Power Apps and Microsoft Dataverse  
**Application type:** Model-driven application  
**Development environment:** Educational sandbox  
**Solution:** CaseFlow365  
**Solution publisher prefix:** `cf`

### Business objective

CaseFlow365 is a demonstration enterprise service request management application.

The application allows users to create, review, update, prioritize and assign service requests to designated teams.

It provides filtered views to support operational monitoring and case management.

All service requests and team names are synthetic demonstration data.

## 2. System architecture

The solution contains three primary layers:

**Presentation layer:** A Microsoft Power Apps model-driven application provides forms, views and navigation.

**Application configuration:** Microsoft Power Platform components define business fields, choice values, relationships and saved view filters.

**Data layer:** Microsoft Dataverse stores service requests and team records persistently.

The model-driven application interacts with Microsoft Dataverse through supported platform functionality.

The earlier standalone HTML, Cascading Style Sheets (CSS) and JavaScript prototype is not yet integrated with Microsoft Dataverse.

## 3. Database design

### Table A: CaseFlow Team

Logical name: `cf_caseflowteam`

Purpose: Maintain a centralized collection of teams responsible for managing service requests.

| Column | Data type | Purpose |
|---|---|---|
| Team Name | Single line of text | Human-readable name of the team |
| Team Description | Multiple lines of text | Description of team responsibilities |

Demonstration records:

- IT Support
- Application Services
- Data Services

### Table B: Service Request

Logical name: `cf_servicerequest`

Purpose: Store business service requests, priorities, progress information and team assignments.

| Column | Data type | Purpose |
|---|---|---|
| Request Name | Single line of text | Human-readable title |
| Requester Name | Single line of text | Fictional requester |
| Priority | Choice | Low, Medium or High |
| Status | Choice | New, In Progress or Resolved |
| Description | Multiple lines of text | Details of the request |
| Assigned Team | Lookup | Related CaseFlow Team |

Microsoft Dataverse also maintains system-managed identifiers and metadata.

### Relationship

**CaseFlow Team (one) → Service Request (many)**

Each service request can reference an existing CaseFlow Team through its Assigned Team lookup.

This reduces inconsistent team naming and supports a relational data model.

## 4. Main form configuration

The Service Request main form is organized into three sections.

**Request Information**
- Request Name
- Requester Name
- Description

**Priority and Status**
- Priority
- Status

**Assignment and Ownership**
- Assigned Team
- Owner

The Owner field is a system-managed Dataverse ownership field and is distinct from the custom Assigned Team lookup.

## 5. Custom public views

### High Priority Requests

Filter condition:

`Priority equals High`

This view displays requests with a High priority regardless of their business Status.

Expected count in the demonstration dataset: **6 records**.

### Unresolved Requests

Filter conditions:

`Status equals New OR Status equals In Progress`

This view excludes requests with a custom Status of Resolved.

Expected count in the demonstration dataset: **9 records**.

The custom business Status choice is distinct from the Dataverse system-managed Active/Inactive state.

## 6. Functional testing

| Test | Observed result |
|---|---|
| Create CaseFlow Team records | Passed |
| Assign a team using a lookup | Passed |
| Display an existing Service Request | Passed |
| Modify Status and refresh | Passed |
| Display High Priority Requests | Passed |
| Display Unresolved Requests | Passed |
| Update request Status and refresh views | Passed |

## 7. Development limitations

- The solution is in an educational sandbox, not a production deployment.
- The standalone JavaScript application is not yet integrated with Dataverse.
- No custom C# plugin has been implemented.
- Workflow automation has not yet been implemented.
- User permissions and enterprise security have not been comprehensively tested.
- Automated unit tests and deployment pipelines remain future work.

## 8. Planned development

- Implement Microsoft Power Automate workflows.
- Investigate Dataverse Application Programming Interface (API) integration.
- Add programmatic input validation and custom business rules.
- Practise Python-based data import and validation.
- Study C# plugin development.
- Introduce automated testing and deployment practices.

## 9. Learning outcomes

This exercise provided hands-on experience with:

- Enterprise data modelling
- Microsoft Dataverse tables
- Choice and lookup columns
- One-to-many relationships
- Model-driven application configuration
- Form design
- Public views
- Boolean filtering logic
- Persistent data storage
- Create, Read, Update and Delete (CRUD) concepts

**Project status:** Working educational prototype with Dataverse-backed service request management.