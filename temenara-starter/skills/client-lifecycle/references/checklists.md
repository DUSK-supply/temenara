# Lifecycle checklists

Tick each step only after the practitioner's yes for that step. Search before creating anything, to avoid duplicates. Use codes in any notes.

## New client

1. **Code.** The next unused IND-xxx, or CPL-xxx with -A (lead: invoices and emails) and -B (partner). Check the highest code in both Clients and Enquiries. Never reuse a code.
2. **Notion Clients**, one row per person, from the "New individual client" or "New couple partner" template:
   Client Name, Client code, Initials, Calendar label (exactly as it will appear in the calendar), Status (Initial consultation until the first ongoing session, then Active), Therapy type, Fee code and Fee (£), Frequency, Regular slot (for example "Tue 18:30"), Room, Format, Start date, Email, Phone, Primary billing contact (ticked on -A), Partner (set on both rows), Payment terms (the payment terms in the settings) and Payment method (Card (QuickBooks Payments) or Direct Debit), Enquiry, Agreement status Not sent.
3. **QuickBooks.** A customer to the standard in `customer-taxonomy-and-runbook.md`: display name is the person's own name, Company is the code without A/B, Notes from the template, 07 numbers in Mobile, the payment terms in the settings and the payment method. A couple's -B partner is a sub-customer of -A. Search contacts first. Language and the six custom fields are by hand or via their QuickBooks assistant. Signed contract and consents are uploaded to the customer by the practitioner.
4. **Resend.** A contact with the code, type, status and calendar initials properties, added to the "Current clients" segment.
5. **Contract.** One per couple, with a signing email to each partner (planned through QuickBooks Contracts for the January launch [CONFIRM]). Agreement status Sent, then Signed. Tick Consents recorded when the practitioner confirms.
6. **Forms.** the details form (details) and the health form (health and emergency), through Tally once built. Tick the details form received and the health form received only. Never open health form answers.
7. **Calendar.** the practitioner (or Claude, with their yes) turns the consultation event into the recurring session, titled with the calendar label, with the room as the location, or "Online (Zoom)". The daily sync picks it up.
8. **Zoom (online clients).** A recurring meeting with registration. The client's registration link goes to them (online-session-link, through the email-client skill). The host link stays in the calendar only.
9. **Client Records.** Start their documents page: admin only (contract, consents). Clinical notes stay in the clinical notes app.
10. **Invoicing.** The monthly-invoicing skill's client mapping table needs a row (calendar label, code, QuickBooks lead id, partner sub-customer id, rate). That skill is the practitioner's own: propose the change to them rather than editing it.
11. **Enquiries.** Client code, Client relation, Status Became client. The Available sessions row goes to Taken.

## Break

1. Clients Status On break; Review due set to the expected return date.
2. Recurring calendar events paused by the practitioner, or changed by Claude with their yes. Never deleted.
3. Nothing to invoice for weeks without sessions.
4. On return: Status Active, and check the Regular slot is still free.

## Ending

1. The practitioner confirms the final session date.
2. Clients Status Ending; after the last session, Past (or Closed when they close the record), with End date.
3. Calendar: the recurring series ends after the last session (end the recurrence; never delete past events).
4. Final invoice: included in the next monthly run. Flag any late cancellations or missed sessions for their decision.
5. QuickBooks: switch any recurring template to Unscheduled, ask the practitioner to delete it, then make the customer (and sub-customer) inactive with their approval. Never delete.
5b. Resend: remove the contact from "Current clients" (the contact itself stays).
6. Zoom (online): leave the recurring meeting in place unless the practitioner ends it.
7. Retention review: the date their retention policy gives [CONFIRM the period in the Policy register].
8. Available sessions: add the freed regular slot (Status Available) and run the waiting-list matching.
9. Invoicing mapping: propose marking the client as finished in the monthly-invoicing skill.

## Returning client

1. Reuse the existing code and records; never create a second code.
2. Clients Status Active; update Regular slot, Frequency and Fee code.
3. Re-add the contact to "Current clients".
4. Check with the practitioner whether the contract and consents need renewing [CONFIRM].
5. Calendar and Zoom as for a new client.
