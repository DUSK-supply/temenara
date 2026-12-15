---
name: monthly-invoicing
description: "This skill should be used to draft the practice's client invoices for a period (usually the month just ended) in the accounting system from the session calendar, ready for the practitioner's review - \"monthly invoicing\", month-end billing, \"draft the invoices\", or a scheduled invoice-drafting run. It never sends."
argument-hint: "[period, e.g. 'last month' or 'November'; default the month just ended]"
---

# Monthly invoicing

Draft one invoice per client for the sessions in a period, ready for the practitioner to review. **This skill never sends invoices.** Sending is a separate step that needs the practitioner's yes to each invoice. Companion skills: contact-standards (customer records), finance-summaries (month end), email-client (payment reminders).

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

## Sources

- **Calendar (source of truth for sessions):** the session calendar named in the settings, through the scheduling connector (find it by name, for example `list_calendars`). If it cannot be read, stop and report.
- **Accounting:** the system in the settings' `accounting` field. Tool names below are QuickBooks' (`transactions_search`, `transactions_create`); with Xero, FreeAgent, Sage or FreshBooks use that connector's equivalent. If the connector cannot create draft invoices, prepare the summary table and the practitioner enters the invoices themselves.
- **Fees and billing rules:** the settings file's Fees table and billing line. If a session does not fit a fee code, ask.
- **Who is invoiced:** the client record system's fields (Client code, Calendar label, Fee code, accounting customer id, Primary billing contact). Match on these, never on a name search.

## Calendar labels

Read the label convention in the settings (the default is below). Never guess a match.

- `A&B` = a couple. The **first initial is the lead** (the partner who is emailed and invoiced), unless the client record says otherwise.
- `A.B` = an individual.
- `(RR)` = reduced rate. `IC` = initial consultation.
- Brackets around one partner, for example `A&(B)`, mean that partner was seen individually.
- A video link in an event description is the practitioner's host link: never put it on an invoice or send it.

## Steps

1. **Period.** Default to the month just ended. In an interactive run, confirm the dates.
2. **Read the calendar** for the period. Keep only client session events (titles that match a calendar label in the client records). Leave out everything else without listing it: personal events, supervision the practitioner receives, CPD, admin blocks, travel.
3. **Breaks.** Events inside a break recorded in the settings are not sessions: don't bill them.
4. **Match labels** to clients through the client records. New or ambiguous labels go on the "needs you" list.
5. **Apply the billing rules** (below) to every session, and flag anything unusual.
6. **Check for duplicates.** Search existing invoices dated in or after the period for the same client. Never draft a second invoice for the same sessions.
7. **Summarise** per client: code, session dates, count, fee code, rate, total. Interactive: show this table and wait for a yes before drafting. Unattended: draft only clients whose every session is clear, and list the rest.
8. **Draft invoices** (QuickBooks: `transactions_create`, type Invoice), one per billing contact, continuing the existing invoice numbering.
9. **Verify:** the sum of the drafts matches the summary, and each billing contact has an email address on record.
10. **Report** (format below). Stop there. Do not send anything, and do not mark anything as sent.

## Billing rules

- **Rates** come from the settings' Fees table and each client's Fee code. A rate not in the table: ask.
- **Individual or couple:** `&` means a couple session, `A.B` an individual. For `A&(B)`-style entries, bill the individual session at the individual rate and the plain couple sessions at the couple rate, both on the lead's invoice. Check every entry; don't assume the whole period is one kind.
- **Missed or late-cancelled sessions:** follow the policy in the settings. If it says "ask each time", or there is none, **always ask** before charging. Unattended: list the session, don't charge it.
- **Sessions the practitioner cancelled** (illness, holiday, a break) are not charged. Note any gap in the report.
- **Initial consultations** paid in advance through a booking link are not invoiced. Invoice one only if the practitioner confirms it wasn't paid. A new client needs a customer record first (contact-standards skill), created only with a yes.
- **Tentative entries** ("TBC", "*"): ask which sessions took place. Unattended: list them, don't charge.

## Invoice format

- Customer: the **billing contact** (the -A partner for a couple, unless the client record says otherwise). Never invoice a partner's contact-only record.
- Terms and due date: the payment terms in the settings.
- Online card payment: on only if the settings list card payments.
- One line per session, with the service date, quantity 1, the fee code's item and rate.
- Customer message: copy it exactly from the most recent sent invoice (it may hold bank-transfer details, which are deliberately never stored in this plugin). If it cannot be read, stop and ask.

## After the invoices are approved

- Invoices go to the billing contact's email on the accounting record only. Send only after the practitioner approves each one, from the address the settings name for invoices.
- Payment reminders are a separate routine or the email-client skill's payment-reminder template. Don't send reminders from this skill.

## Unattended (scheduled) runs

No one is there to answer questions, so:

- Draft only for clients whose sessions are all clearly matched and billable under the rules above.
- Never create customer records, and never charge missed sessions, tentative entries, initial consultations or new rates.
- Never send anything.
- If the calendar can't be read, draft nothing and report that the practitioner needs to say "monthly invoicing" in Claude to run it with them.
- End with the report, sent as a message or notification so the practitioner sees it next time they open Claude.

## Report format

```text
Monthly invoicing — <period>
Drafted: <n> invoices, <first no.>–<last no.>, total <currency><x> (not sent)
Needs you: <list by code: what and why>
Not charged: <for example a break>
Next: review the drafts in the accounting system, then say "send invoices" to approve sending.
```
