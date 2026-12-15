---
name: contact-standards
description: This skill should be used whenever a QuickBooks customer or supplier contact, a Notion Clients row's payment details or a client calendar label is created, changed, checked or cleaned up in the practitioner's practice. Trigger phrases include "customer contact", "QuickBooks customers", "clean up contacts", "supplier", "payment terms", "payment method", "client ID", "calendar label", "audit contacts", "contacts match Notion", "deactivate a customer", "owner funds", "personal card". It applies the one contact taxonomy so Notion, QuickBooks and the calendar always agree.
---

# Contact standards

One taxonomy for clients and suppliers across Notion Clients, QuickBooks and the session calendar. The standard itself is in `skills/client-lifecycle/references/customer-taxonomy-and-runbook.md` (read it first) and its machine-readable twin `config/contact-standard.json`. This skill is how to apply and check it.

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

## Before any contact change

1. Search before creating (contacts_search by code, display name and Notes text). Display names are unique across customers, suppliers and employees.
2. Show the practitioner the complete list of proposed changes, one row per contact (code and QuickBooks id, never names), with exclusions listed separately. Wait for their yes to that exact list, then change only those records.
3. Read the record again for a fresh sync_token before each update; use the latest token after each write.
4. Work in small batches (ten at most for deactivations) and re-read afterwards.

## Customers (clients)

Apply section 2 of the taxonomy: display name is the person's own name, Company is the code without A/B, Notes follow the template, 07 numbers go in Mobile, payment method and the payment terms in the settings are set with contacts_update (`customer.payment_method.id`, `customer.sales_term.id`). Clients on Direct Debit keep that method. Couples: A is the customer, B is a sub-customer. Never leave the code in the print-on-cheque name.

Language and the six custom fields cannot be read or set with these tools. Say so, and give the practitioner either a prompt for their QuickBooks assistant (posted in chat; never written to a file) or a by-hand list. Never claim they are done.

## Suppliers

Apply section 5: one supplier per business or professional, categories as listed, owner spending to Owner drawings, personal-card business charges as a journal entry to Owner funds introduced, payouts matched not booked, transfers as Transfers, a supervisor also recorded in Notion. Create a supplier only after any same-named customer is inactive.

## Ending and clean-up

Past clients become inactive, never deleted. A customer on a recurring template: set the template to Unscheduled, ask the practitioner to delete it themselves, then deactivate. Deactivating needs `confirm: true` after their approval of that exact list.

## Checking

Run `/contacts-audit`, or hand the read to the contacts-auditor agent. Report counts, differences by code, and what could not be verified. See `references/audit-checks.md`.

## Before you write a contact

Before creating or updating an accounting contact, run the contact-create guard in `../practice-guardrails/references/guardrails.md` (section 3): no clinical wording, no code as the display name, no other person's details in Notes, and the record matches the contact standard. Show the standardised record and write it only after the practitioner's yes. Nothing enforces this automatically, so do not skip it. Never delete; deactivate with approval.

## Companion tools

Intuit QuickBooks contacts tools, Notion Clients, Google Calendar labels. Agent: contacts-auditor.
