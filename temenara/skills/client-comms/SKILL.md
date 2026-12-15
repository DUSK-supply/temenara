---
name: client-comms
description: This skill should be used whenever a message to a client, enquirer or the client list is needed in the practitioner's practice and the route is not yet clear, and as the final check before any client email is sent. Trigger phrases include "email a client", "send this to", "let them know", "reply to the enquiry", "the session has moved", "send the Zoom link", "practice update", "holiday notice", "chase a payment" and "is this ready to send".
---

# Client communications

This skill chooses the route and holds the send gate. Branded emails are built by the **email-client** skill and invoices by the **monthly-invoicing** skill, both in this plugin. The send gate text is kept in `${CLAUDE_PLUGIN_ROOT}/skills/email-client/references/send-gate.md`; the copy below must stay identical.

## Worksheets

When an email carries a printable worksheet from the Client Resources catalogue, use the client-resources skill for the search, links and bundle, then run the send gate as usual.

## Practice boundaries (apply throughout)

- **Setup first.** Practice facts come from the practitioner's settings file (`.claude/temenara.local.md`; see the practice-profile skill). If it is missing or `setup_complete` is not true, stop and offer `/temenara:setup`.
- **Approval of the exact action.** Prepare and show first. Send, book, post, publish or change a status only after the practitioner has approved that exact action. Standing approvals cover only their named scheduled routines (see the practice-guardrails skill).
- **Money and tax stay with the practitioner.** Never pay, refund or move money, and never submit anything to a tax authority (HMRC, IRS, CRA, ATO or any other).
- **Nothing is deleted.** Archive, void or mark inactive instead, with their approval. If a connector or the app refuses or asks, accept that; never work round it with another tool, the shell or a direct API call to a practice system.
- **Codes, initials and aggregates.** Real names and contact details stay in the client record system named in the settings, the accounting system and the approved email itself. Chat, notes, files, task names, summaries and memory use client codes (the scheme in the settings, for example IND-001 or CPL-001-A/B) or calendar initials.
- **No clinical material.** Never open clinical notes, health or intake form answers, supervision records, session recordings or transcripts, or form answers (Tally or similar), and never write about why someone is in therapy.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).
- **No tax or legal advice.** Point to the official source (gov.uk, irs.gov, canada.ca, ato.gov.au or the professional body) and mark anything unconfirmed [CONFIRM].
- **Voice.** Warm, plain and unhurried, with no sales language or pressure (practice-voice skill). Unconfirmed details stay as [PLACEHOLDER] fields.

## Which route

| Need | Route |
| --- | --- |
| Any one-to-one email to a client or enquirer: session reminder, change or cancellation, Zoom link, resources, consultation confirmation, waiting-list emails, a one-off note, a one-off payment chase | email-client skill |
| Monthly invoices | monthly-invoicing skill drafts them; each is sent only after the practitioner approves it |
| Payment reminders on the 16th, 21st and 28th | The scheduled routine (a one-off chase goes through email-client, payment-reminder) |
| Practice news, holiday closures, announcements to all clients | email-client skill, as a Resend broadcast to the "Current clients" segment from updates@ |
| A reply within a mailbox thread | A draft shown to the practitioner; sending needs their yes like any other send |
| Anything with risk wording | risk-language-stop skill; nothing is drafted |

Both skills are part of this plugin. Never improvise a branded email outside the email-client skill.

## Templates (Resend by default)

- From contact@: session-reminder, online-session-link, session-change, session-cancellation, session-resources, in-person-initial-consultation, consultation-online, enquiry-received, waitlist-added, waitlist-offer, waitlist-checkin.
- From invoices@: monthly-invoice, payment-reminder, payment-past-due, payment-final-reminder.
- From updates@: client-message, practice-update, holiday-closure, announcement.

Live templates win: call list-templates or get-template before building. The email-client skill's table names the in-person consultation template "consultation-confirmation", but the live alias is "in-person-initial-consultation". Use the live alias, and mention the mismatch so the skill can be corrected.

## The send gate (before every send)

Show the practitioner one summary and check every line:

1. **Recipients.** The lead's QuickBooks email (or the enquirer's, from Notion Enquiries). For a couple, both partners only if both addresses are on record. One client or couple per email; never mix clients in To, CC or BCC.
2. **Sender and reply-to** match the template (above); replies go to contact@.
3. **Every variable filled.** Subject complete, no [PLACEHOLDER] left, no reliance on a template fallback.
4. **No internal language** in client-facing text: no client codes, calendar labels, item codes or notes.
5. **Zoom.** Only the client's registration link; never the practitioner's host link from the calendar (zoom.us/j/…).
6. **Dates.** In the future at send time, outside any practice break, in house style ("4:15pm · Friday 4 December").
7. **Content.** Nothing clinical; practice-voice wording; gentle about money.
8. **Attachments.** The calendar invite where expected; nothing else unless the practitioner added it.
9. **Idempotency key and tag** set, following the email-client conventions.
10. **The practitioner's explicit "send"** for this exact version.

For a second pair of eyes, run the send-gate-reviewer agent on the prepared payload. Before any send, check the payload yourself (placeholders, host links, number of recipients, client codes, risk words) and show it for the practitioner's approval of the exact send.

## Tests

Tests go only to the test recipients named in the email-client skill, with "[TEST]" at the start of the subject. Never to a client.

## After sending

Report what went, to whom (first name or code) and when. Update Notion only if the practitioner asked (for example Enquiries "Last contacted"). If a message bounces (get-email status), tell the practitioner and don't resend to the same address.

## Companion tools

email-client (builds every branded email), monthly-invoicing, practice-voice, risk-language-stop. Agent: send-gate-reviewer.
