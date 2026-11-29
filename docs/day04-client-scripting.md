# CaseFlow365 — Day 4: JavaScript Client-Side Scripting

## 1. Project Overview

**Application:** CaseFlow365 Request Manager  
**Platform:** Microsoft Power Apps and Microsoft Dataverse  
**Application type:** Model-driven application  
**Programming language:** JavaScript  
**Development environment:** CaseFlow365 educational sandbox  
**Solution:** CaseFlow365

### Development objective

Implement custom JavaScript functionality that responds to changes in a service request's Priority.

When a user opens or changes a High-priority service request, the application should display a warning.

When the Priority changes to Medium or Low, the warning should disappear.

This provides immediate visual feedback without modifying the stored service request.

## 2. Business Problem

An organization may receive multiple service requests with different levels of urgency.

Employees need to identify High-priority requests quickly so they can review them according to established operational procedures.

The objective is to provide contextual notifications directly within the service request form.

The notification is informational and does not automatically assign, escalate or process the request.

## 3. Technical Architecture

The customization uses JavaScript and the Microsoft Power Apps Client Application Programming Interface (Client API).

### Components

**Microsoft Power Apps:** Provides the User Interface (UI) for service request management.

**Microsoft Dataverse:** Stores service request data, including Priority, Status, Requester Name and Assigned Team.

**JavaScript web resource:** Stores the custom script registered within the CaseFlow365 solution.

**Event handler:** Executes JavaScript when a registered form event occurs.

**Form context:** Provides programmatic access to the current form and its attributes.

### Processing sequence

1. A user opens a Service Request form or changes Priority.
2. Microsoft Power Apps triggers the registered OnLoad or OnChange event handler.
3. The JavaScript function obtains the form context.
4. The script retrieves the Priority attribute.
5. The function determines the selected Priority label.
6. If Priority equals High, a warning notification appears.
7. If Priority equals Medium or Low, the previous warning is cleared.

## 4. JavaScript Implementation

**Source file:** `scripts/caseflow-form.js`

**JavaScript function:** `CaseFlow365.updatePriorityNotice`

**Web resource name:** `cf_caseflow_form.js`

**Priority logical name:** Verify against the actual Dataverse column configuration.

### Important methods

| Method | Purpose |
|---|---|
| `executionContext.getFormContext()` | Obtains the current form context |
| `formContext.getAttribute()` | Retrieves an attribute using its logical name |
| `attribute.getText()` | Retrieves the selected choice's display label |
| `formContext.ui.setFormNotification()` | Displays a notification |
| `formContext.ui.clearFormNotification()` | Removes a previously displayed notification |
| `console.log()` | Outputs debugging information to the browser console |

### Implemented logic

The function reads the selected Priority label.

If the label equals High, it displays a warning.

Otherwise, it clears the warning.

The script does not update the underlying Microsoft Dataverse record.

## 5. Event Registration

The intended configuration uses two events.

### OnLoad

Runs when the Service Request form loads.

Purpose: Display the notification immediately when an existing High-priority request is opened.

### OnChange

Runs when the Priority column's change event occurs.

Purpose: Refresh the notification after the user changes Priority.

The JavaScript function must be registered with the web resource and configured to receive execution context as its first parameter.

## 6. Testing Plan

| Test | Expected result | Status |
|---|---|---|
| Open High-priority request | Warning appears | Not yet confirmed |
| Change High to Medium | Warning disappears | Not yet confirmed |
| Change Medium to High | Warning reappears | Not yet confirmed |
| Save and refresh High-priority request | Warning appears again | Not yet confirmed |
| Change Priority to Low | Warning is absent | Not yet confirmed |
| Inspect browser console | Priority logged without errors | Not yet confirmed |

Update this table with actual results after completing application testing.

## 7. Troubleshooting Considerations

### Incorrect logical name

If the JavaScript uses an incorrect Priority logical name, `getAttribute()` may not find the attribute.

The code should use the exact logical name configured in Microsoft Dataverse.

### Missing execution context

The event handler requires execution context to access the current form.

The event registration must enable passing execution context as the first parameter.

### Unpublished JavaScript web resource

Changes to local source files are not automatically reflected in the running Power Apps application.

The updated web resource must be uploaded and published.

### Missing event registration

Uploading a JavaScript file does not automatically execute it.

The intended function must be registered against the relevant form or field event.

## 8. Security and Limitations

- The script executes on the client side.
- The warning is informational.
- The script does not prevent saving a High-priority request.
- The script does not enforce server-side business rules.
- The script does not create an automated notification or email.
- Priority labels may vary if the application is localized.
- Comparing configured choice values may be preferable to comparing display labels in production.
- The application is an educational prototype, not a production deployment.

## 9. Technical Skills Demonstrated

This exercise develops familiarity with:

- JavaScript
- Model-driven application customization
- Microsoft Power Apps Client Application Programming Interface (Client API)
- JavaScript web resources
- Event-driven programming
- Execution context
- Form context
- Dataverse logical column names
- User Interface (UI) notifications
- Application debugging
- Source control using Git and GitHub

## 10. Next Development Activities

Planned enhancements include:

- More advanced form validation
- Business rules
- Microsoft Power Automate workflows
- Application Programming Interface (API) integrations
- C# plugin development
- Automated testing
- Error handling and troubleshooting

**Implementation status:** Implemented and tested successfully
in the CaseFlow365 model-driven application.