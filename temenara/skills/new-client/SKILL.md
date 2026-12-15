---
name: new-client
description: "Use when setting up a new client or couple, with a step-by-step walk-through and approval at each step. Hand over to client-lifecycle for the full set-up checklist. Does not create contacts without confirming."
argument-hint: "<code or enquiry reference, e.g. 'CPL-019' or 'enquiry received 3 Dec'>"
---

# New client

Use the client-lifecycle skill's new-client checklist and the contact taxonomy (`skills/client-lifecycle/references/customer-taxonomy-and-runbook.md`) for: $ARGUMENTS

1. Read the Enquiries row and confirm the details with the practitioner (type, fee code, frequency, regular slot, room or online, payment method and terms).
2. Go through the checklist one step at a time. For each step, show exactly what will be created or changed, wait for their yes, do it once, and log Notion changes in the Change Log.
3. Notion Clients first (with Payment terms and Payment method), then the QuickBooks customer to the standard (display name, Company, Notes, Mobile, the payment terms in the settings, payment method), then calendar, Resend and the rest. Run the contact-standards check on the new records at the end.
4. Language and the six QuickBooks custom fields cannot be set with these tools: finish with a by-hand list or a prompt for their QuickBooks assistant, posted in chat.
5. Never open health form answers or anything clinical. Use the code in chat.
6. Finish with a short list of what was done and what remains (for example the contract signature, and uploading the signed contract and consents to the QuickBooks customer).
