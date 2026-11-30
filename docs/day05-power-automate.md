# CaseFlow365 — Power Automate Workflow and Dataverse Integration

**Project:** CaseFlow365 Request Manager  
**Technology Stack:** Microsoft Power Apps, Microsoft Power Automate, Microsoft Dataverse  
**Component:** Automated Service Request Processing  
**Implementation Date:** November 29, 2026  
**Status:** Implemented and validated

---

## 1. Executive Summary

Designed and implemented an automated service request processing workflow using Microsoft Power Automate and Microsoft Dataverse.

The solution detects newly created service requests, evaluates predefined priority conditions, and generates corresponding processing records in a dedicated Dataverse table.

The implementation incorporates event-driven automation, conditional business logic, dynamic field mapping, relational database integration, and persistent processing history.

Successful execution was validated across High- and Standard-priority scenarios, including verification of the relationships between generated automation logs and their originating service requests.

## 2. Business Objective

Service request management requires consistent classification, traceability, and visibility into automated processing activities.

Manual tracking introduces operational overhead and limits the ability to consistently document processing outcomes.

CaseFlow365 addresses these requirements through an automated workflow that evaluates incoming requests and records their initial processing classifications.

### Business Requirements

| ID | Requirement |
|---|---|
| BR-001 | Automatically detect newly created service requests |
| BR-002 | Evaluate incoming requests against configured priority criteria |
| BR-003 | Execute the appropriate conditional processing branch |
| BR-004 | Generate a persistent record of each processing outcome |
| BR-005 | Maintain a relationship between each processing record and its originating service request |
| BR-006 | Provide a centralized view of automation processing history |

## 3. Solution Architecture

The implementation consists of three primary components.

### 3.1 Microsoft Power Apps

CaseFlow365 Request Manager provides a model-driven User Interface (UI) for creating, managing, and reviewing service requests and their associated records.

The application exposes the Service Requests, CaseFlow Teams, and CaseFlow Automation Logs tables.

### 3.2 Microsoft Dataverse

Microsoft Dataverse provides structured and persistent storage for service requests and processing records.

**Service Request table**

Stores request details, including:

- Request Name
- Requester Name
- Priority
- Status
- Assigned Team
- Description

**CaseFlow Automation Log table**

Stores the results of automated workflow executions.

| Column | Data Type | Purpose |
|---|---|---|
| Log Name | Text (primary name) | Identifies the processing record |
| Processing Result | Text | Records the classification outcome |
| Source Request | Lookup | References the originating Service Request |
| Processing Notes | Multiline text | Describes the processing result |
| Processed On | Date and time | Records the processing timestamp |

The Source Request lookup establishes a many-to-one relationship from Automation Log records to Service Request records.

This structure supports multiple processing records referencing a single service request while preserving the association between the two tables.

### 3.3 Microsoft Power Automate

Microsoft Power Automate manages the automated processing logic through a solution-aware cloud flow.

**Flow Name:** CaseFlow365 - Evaluate New Service Request

**Trigger Configuration:**

- Connector: Microsoft Dataverse
- Trigger: When a row is added, modified or deleted
- Change type: Added
- Source table: Service Requests
- Scope: Organization

The flow evaluates the Priority of each newly created record and executes the applicable processing branch.

## 4. Workflow Logic and Implementation

### 4.1 Event Detection

The workflow is initiated by the creation of a new Service Request record in Microsoft Dataverse.

The trigger receives the associated record data, including its unique identifier and configured Priority value.

### 4.2 Priority Evaluation

A Condition action evaluates the Priority choice value against the configured High-priority identifier.

**High-priority value:** `121470002`

The comparison determines which processing branch is executed.

### 4.3 High-Priority Processing

When the condition evaluates to True, the workflow executes:

1. **Compose — High Priority Result:** Generates the High-priority processing output.
2. **Create High-Priority Automation Log:** Adds a record to CaseFlow Automation Logs.

The generated record contains the request name, High Priority classification, processing notes, timestamp, and Source Request reference.

### 4.4 Standard-Priority Processing

When the condition evaluates to False, the workflow executes:

1. **Compose — Standard Priority Result:** Generates the Standard-priority processing output.
2. **Create Standard Priority Automation Log:** Adds a record to CaseFlow Automation Logs.

This branch handles requests that do not match the configured High-priority choice value.

The generated log records the Standard Priority classification and references the originating request.

## 5. Relational Data Integration

A Dataverse lookup relationship connects the CaseFlow Automation Log table to the Service Request table.

**Service Request table logical name:** `cf_servicerequest`  
**Entity set name:** `cf_servicerequests`  
**Primary key:** `cf_servicerequestid`

The workflow dynamically constructs the related record reference using the Power Automate `concat()` expression.

```text
concat(
  'cf_servicerequests(',
  triggerOutputs()?['body/cf_servicerequestid'],
  ')'
)
```

The expression combines the Service Request entity set name with the unique identifier of the record that initiated the workflow.

This enables each generated automation log to reference its corresponding source record without manually specifying a record identifier.

The relationship was validated by inspecting the stored Source Request lookup values.

## 6. Dynamic Data Mapping

The Add a new row actions populate Dataverse fields using a combination of dynamic content, static classifications, and expressions.

| Destination Field | Data Source |
|---|---|
| Log Name | Prefix combined with originating Request Name |
| Processing Result | Conditional workflow classification |
| Source Request | Dynamically constructed Dataverse lookup reference |
| Processing Notes | Branch-specific processing description |
| Processed On | `utcNow()` expression |

Dynamic content ensures that request-specific values are retrieved from the record that triggered each workflow execution.

The `utcNow()` expression records the processing timestamp in Coordinated Universal Time (UTC).

## 7. Automation Processing History

The Automation Processing History view provides a centralized interface for reviewing workflow-generated records.

The view includes:

- Log Name
- Processing Result
- Source Request
- Processed On
- Created On

Records are displayed with the most recent processing activities first.

The view supports inspection of processing classifications, their associated source records, and execution timestamps.

## 8. Testing and Validation

Functional testing was conducted using synthetic service requests with different priority classifications.

### Test Case 1 — High-Priority Processing

**Input:** Newly created Service Request with Priority set to High.

**Expected Behaviour:**

- Dataverse trigger executes successfully.
- Priority condition evaluates to True.
- High Priority Result action executes.
- High-priority Automation Log record is created.
- Standard-priority branch is skipped.

**Result:** Passed.

### Test Case 2 — Standard-Priority Processing

**Input:** Newly created Service Request with Priority set to Low.

**Expected Behaviour:**

- Dataverse trigger executes successfully.
- Priority condition evaluates to False.
- Standard Priority Result action executes.
- Standard-priority Automation Log record is created.
- High-priority branch is skipped.

**Result:** Passed.

### Test Case 3 — Persistent Data Storage

**Expected Behaviour:** Automation Log records are successfully stored in Microsoft Dataverse.

**Result:** Passed.

Both workflow executions generated records in the CaseFlow Automation Log table.

### Test Case 4 — Lookup Relationship Validation

**Expected Behaviour:** Each generated Automation Log record references its originating Service Request.

**Result:** Passed.

The Source Request lookup relationships were inspected and confirmed against the corresponding original records.

### Validation Summary

| Validation Area | Result |
|---|---|
| Trigger execution | Passed |
| Conditional branching | Passed |
| High-priority processing | Passed |
| Standard-priority processing | Passed |
| Dataverse record creation | Passed |
| Dynamic lookup references | Passed |
| Relational data verification | Passed |

## 9. Design Considerations

The workflow separates the initial request classification process from the creation of processing history records.

**Event-driven execution:** Processing begins in response to a Dataverse record-creation event.

**Conditional processing:** Branch selection is determined by the configured Priority choice value.

**Data consistency:** The Source Request lookup maintains a direct relationship between the processing outcome and the originating record.

**Traceability:** Automation Log records provide a persistent record of initial processing classifications.

**Separation of responsibilities:** The workflow records processing outcomes without automatically changing request ownership, status, or assignment.

**Execution monitoring:** Power Automate run history supports inspection of action results, skipped branches, and execution errors.

The implementation is scoped to newly created service requests. It records classification outcomes rather than performing notifications, service-level escalation, or request reassignment.

## 10. Technical Competencies Demonstrated

The implementation demonstrates experience in:

- Microsoft Power Automate cloud flow development
- Microsoft Dataverse integration
- Model-driven application integration
- Event-driven application architecture
- Conditional logic and branching
- Dynamic content and expressions
- Relational database design
- Dataverse lookup relationships
- Automated record creation
- Data integrity validation
- Workflow testing and troubleshooting
- Application Lifecycle Management (ALM)
- Source control and technical documentation

## 11. Implementation Evidence

### Workflow Design

![Power Automate Workflow Architecture](../screenshots/day05-flow-design.png)

### High-Priority Workflow Execution

![High-Priority Processing](../screenshots/day05-high-priority-run.png)

### Standard-Priority Workflow Execution

![Standard-Priority Processing](../screenshots/day05-standard-priority-run.png)

### Automation Processing History

![Automation Processing History](../screenshots/day05-automation-history.png)

## 12. Conclusion

The CaseFlow365 automation implementation demonstrates the integration of Microsoft Power Automate with related Microsoft Dataverse tables to deliver automated, priority-based service request processing.

The completed solution successfully detects new requests, evaluates configured business conditions, executes conditional actions, and creates persistent processing records associated with their originating requests.

Functional testing confirmed successful execution across both priority branches, with verified record creation and relational data integrity.

The implementation demonstrates practical capabilities in workflow automation, database integration, business logic implementation, and enterprise application development.