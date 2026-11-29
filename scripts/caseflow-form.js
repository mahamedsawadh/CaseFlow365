
"use strict";

// CaseFlow365 - Day 4
// Model-driven application: Priority notification

// Replace the value with the actual logical name
var CASEFLOW_PRIORITY_COLUMN = "cf_priority";

// Namespace for our custom functions.
window.CaseFlow365 = window.CaseFlow365 || {};

window.CaseFlow365.updatePriorityNotice = function(executionContext) {

    // Step 1: Get the current form.
    const formContext = executionContext.getFormContext();

    // Step 2: Access the Priority attribute.
    const priorityAttribute =
        formContext.getAttribute(CASEFLOW_PRIORITY_COLUMN);

    // Step 3: Check that the field exists on the form.
    if (!priorityAttribute) {
        console.error(
            "CaseFlow365: Priority field not found."
        );
        return;
    }

    // Step 4: Read the selected choice label.
    const priority = priorityAttribute.getText();

    // Step 5: Clear our previous notification.
    formContext.ui.clearFormNotification(
        "caseflow_priority_notice"
    );

    // Step 6: Display a notice for High priority.
    if (priority === "High") {
        formContext.ui.setFormNotification(
            "High-priority request: review promptly according to organizational procedures.",
            "WARNING",
            "caseflow_priority_notice"
        );
    }

    // Step 7: Write diagnostic output.
    console.log("CaseFlow365 Priority:", priority);
};
