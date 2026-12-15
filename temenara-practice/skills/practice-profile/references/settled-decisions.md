# Settled decisions

A practice's settled decisions live in the "Decisions already made" section of the practitioner's settings file, not in the plugin. Once a decision is recorded there, do not ask it again. If one looks wrong for the task in hand, say so and ask, rather than quietly doing it differently. Figures stay out: the books are the source.

## How a decision is recorded

- One line per decision, in plain English, with the date it was made: "Cash basis (decided 2027-01-04)".
- Only with the practitioner's yes to the exact wording. Show the line before adding it.
- No client names, contact details, bank details or personal figures. Codes only.
- A changed decision replaces the old line, and the old line moves to a "Superseded" list underneath with the date. Nothing is deleted.

## Questions setup asks, so they are settled early

### Books and money

- Which accounting system holds the books, and is any older system retired (read-only history)?
- Cash or accruals basis? Registered for VAT, GST/HST or sales tax? [CONFIRM] with the accountant or the official source, never decided by Claude.
- Financial year end.
- Are payments matched to invoices (never added as new income)?
- Does the practitioner approve every posting? (The plugin's default is yes.)
- Is there a second trade or business that shares the books? If so, how is it kept separate?
- Where do personal figures live? They never go into shared files, plugin files, memory or chat summaries.

### Invoicing and email

- Per session, weekly or monthly invoicing, and on which day? Payment terms and accepted methods?
- Payment reminders: whether, when and how gently. Every reminder is held if a matching payment is waiting.
- Missed and late-cancelled sessions: the stated policy, or "ask each time".
- Which addresses send invoices, client emails and practice notices, and where replies go.
- One email per client; never mix clients in To, CC or BCC. A couple gets one email to both partners only when both have agreed.

### Clients and privacy

- The client code scheme (default IND-001, CPL-001-A/B). Real names never become codes.
- Where real names live (one or two systems only).
- Where clinical notes live. They are never connected to Claude.
- Which intake and health forms exist. Claude never reads the answers; the record shows only that a form was received.
- Retention period for client records, set from the professional body's guidance and the data law for the country. [CONFIRM] with the official source.

### Tax

- UK: Self Assessment, and whether Making Tax Digital for Income Tax applies (see the tax-mtd-self-assessment skill and gov.uk). Who files: the practitioner or an accountant.
- Elsewhere: FLAG. The plugin has no tax module for the country yet; the practitioner's accountant or the official tax authority is the source.
- Submitting returns and paying tax are always the practitioner's own actions.

## Defaults the plugin ships with

These hold until the practitioner records a different decision in the settings file:

- Every send, posting, status change and booking needs a yes to that exact action.
- Archive, void or mark inactive; never delete.
- Codes and initials everywhere except the client record system, the accounting system and the approved email itself.
- No standing approvals and no scheduled routines.
