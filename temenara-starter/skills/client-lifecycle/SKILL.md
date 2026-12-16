---
name: client-lifecycle
description: "Use when someone becomes a client, goes on a break, comes back or finishes therapy: 'new client', 'set up the new couple', 'onboarding', 'final session', 'closing a client', 'returning client'. Runs the set-up and ending checklists across Notion, the accounting system, email, calendar and Zoom, each step with the practitioner's approval. Does not decide clinical matters."
---

# Client lifecycle

Checklists, not automation. Each step that changes a system is prepared, shown and done only after the practitioner's yes, and Notion changes are logged in the Change Log. Use codes in chat; names go only into the systems where they belong.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## New client (/new-client)

Start from the Enquiries row when the person decides to go ahead (usually from Consultation pending). In order:

1. Client code (the next unused CPL-xxx or IND-xxx).
2. Notion Clients rows from the page templates (two rows for a couple, Partner set on both, -A as billing contact), including Payment terms and Payment method.
3. QuickBooks customer for the lead (display name, Company, Notes, Mobile, the payment terms in the settings, payment method), plus a partner sub-customer for a couple, to the contact taxonomy.
4. Resend contact and the "Current clients" segment.
5. Contract, consents, and Forms A and B (ticks only).
6. Calendar: the consultation event becomes the recurring session, titled with the calendar label.
7. For online clients: a recurring Zoom meeting with registration, and the registration link sent to the client.
8. A Client Records page (admin documents only).
9. The monthly-invoicing mapping row.
10. Enquiries row to Became client; the Available sessions slot to Taken.

The full checklist with field-level detail is in `references/checklists.md`.

## Break

Clients Status On break, with the expected return in Review due. The practitioner pauses the recurring calendar events (Claude can prepare the change; never deletes). No invoices for weeks with no sessions.

## Ending (/ending-client)

The practitioner confirms the final session. Then, step by step with their approval: Clients Status Ending, then Past after the last session, with End date; the final invoice covers sessions to the end; the recurring calendar series stops after the last session (end the recurrence; never delete past events); Zoom stays as it is unless the practitioner ends the meeting; the QuickBooks customers are made inactive after any recurring template is switched off (never deleted); the contact leaves the "Current clients" segment (the contact itself stays); Retention review set by their retention policy; the freed slot added to Available sessions and matched with the waiting-list skill.

The words of an ending are the practitioner's. Claude may draft a short admin note (final invoice, practical arrangements) with [PLACEHOLDER] fields.

## Returning client

Reuse the existing code and records. Set Status back to Active, update Regular slot, Frequency and Fee code, re-add the contact to "Current clients", and check the contract and consents are still current [CONFIRM with the practitioner].

## Companion tools

contact-standards, email-client, monthly-invoicing, notion-brain (Clients rows and tasks), Zoom for Claude (registration links; recordings never), Tally (form structure only; answers never read). Agents: contacts-auditor, privacy-reviewer.

## Additional resources

- **`references/customer-taxonomy-and-runbook.md`**: the client code, QuickBooks customer, Notion, calendar and supplier standard, the runbook and tool quirks. Read it before touching any contact.
- **`references/checklists.md`**: the full new-client, break, ending and returning-client checklists, with each field and system.
