---
name: client-comms
description: "Use when a message to a client, enquirer or the client list is needed and the route is not yet clear, and as the final check before any client email is sent: 'email a client', 'let them know', 'reply to the enquiry', 'the session has moved', 'chase a payment', 'is this ready to send'. Routes to email-client or practice-voice. Does not send anything without the practitioner's yes."
---

# Client communications

This skill chooses the route and holds the send gate. Branded emails are built by the **email-client** skill and invoices by the **monthly-invoicing** skill, both in this plugin. The send gate text is kept in `${CLAUDE_PLUGIN_ROOT}/skills/email-client/references/send-gate.md`; the copy below must stay identical.

## Worksheets

When an email carries a printable worksheet from the Client Resources catalogue, use the client-resources skill for the search, links and bundle, then run the send gate as usual.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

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
