# Client contact taxonomy and runbook

One standard for every client, so Notion Clients, QuickBooks customers and calendar events always agree. Adapt it to the practice during setup. The machine-readable copy is `config/contact-standard.json`. Use codes in chat; names and contact details live only inside QuickBooks, Notion Clients and Enquiries.

## 1. Client codes

| Case | Code | QuickBooks shape |
| --- | --- | --- |
| Individual | IND-xxx | One customer |
| Couple | CPL-xxx-A (lead, billing contact) and CPL-xxx-B (partner) | A is the main customer, B is a sub-customer of A |
| Individual billed on a couple's invoice | IND-xxx | No customer of their own; the note on the couple's A and B customers names the IND code |
| Two individuals billed together | IND-xxx and IND-yyy | The second is a sub-customer of the first |

Next code: the highest in Notion Clients, Enquiries and QuickBooks plus one. Never reuse a code. Ending a client never frees a code.

## 2. QuickBooks customer standard (every current client)

| Field | Rule |
| --- | --- |
| Display name | The person's own first name and surname |
| Company | The code without A or B (CPL-004, IND-007) |
| Print on cheque name | The person's own name (never a code) |
| Notes | `<code> \| Couple or Individual \| Active \| <slot>, <frequency> \| held in <room> / held online \| <rate> \| RR` (RR only when reduced rate; add "(some sessions online)" or "billed on `<code>` invoice" where true) |
| Mobile | Mobile numbers go in Mobile |
| Payment method | The method in the client record (looked up by name in the accounting system) |
| Terms | The payment terms in the settings |
| Language | English |
| Custom fields | Client ID (code with A/B), Client Type (Couple or Individual), Session Rate (the fee codes in the settings), Custom Session Rate, Session ID (the person's initials), CPL Session ID (couple calendar label, for example R&M) |

Claude can read and set everything except Language and the custom fields: the contacts tools do not show them. Those are set by hand in QuickBooks or by the practitioner's QuickBooks assistant from a prompt pasted in chat (never saved to a file). After a batch, re-read with contacts_search (detail full) and report what could not be verified.

## 3. Notion Clients standard

Properties that mirror QuickBooks: Client code, Initials, Calendar label, Fee code and Fee, Frequency, Regular slot, Room, Format, Primary billing contact, Partner (both rows), **Payment terms** (the payment terms in the settings), **Payment method** (Card (QuickBooks Payments) or Direct Debit), and Notes that start with `QuickBooks <id>`. Fee code follows the settings' Fees table.

## 4. Calendar standard

Event title = Calendar label exactly as stored in Notion Clients. Couple label is the initials pair (for example A&B). A couple's partner who has individual sessions uses their own initials in the form A.Y or R&(M). Individuals use initials (T.K). A reduced-rate couple adds "(RR)". The room is the event location, or "Online (Zoom)". A label ending "(tbc)" stays flagged until the practitioner updates the calendar.

## 5. Supplier standard

- One QuickBooks supplier per business or professional (for example the supervisor, professional bodies, software, directories). Never a supplier for owner spending (streaming, personal subscriptions): those go to Owner drawings.
- Display names are unique across customers, suppliers and employees. To turn a business that is a customer into a supplier, deactivate the customer first, then create the supplier.
- Categories: supervision to Supervision and CPD; professional bodies and directories to Professional memberships; software to Software and subscriptions; card fees are automatic (Bank and payment fees).
- Payouts from payment processors and QuickBooks Payments are never income or expense; they are matched to the system-recorded deposits.
- A charge the practitioner paid personally for the practice (a personal card): journal entry, debit the expense with the supplier on the line, credit Owner funds introduced.
- Transfers between their accounts (for example to the Tax and Reserves savings) are Transfers, never expenses.
- Cash received at a session is a Payment with method Cash, banked to Undeposited Funds, which the practitioner holds as petty cash for cash payments and drawings.
- Professional contacts (the supervisor and similar) also get a Notion record (CPD & supervision log, Renewals & deadlines).

## 6. Runbook: set up, change, end

1. **Set up** (/new-client). Notion rows first (with Payment terms and method), then the QuickBooks customer to the standard in section 2, then calendar, Resend, contract and the rest of the checklist.
2. **Change** (rate, slot, room, frequency). Update Notion, then the QuickBooks Notes and Session Rate, then the calendar. Say which system is changed first and check the others agree afterwards (/contacts-audit).
3. **Ending** (/ending-client). Notion Status Ending then Past. In QuickBooks: set any recurring template to Unscheduled; ask the practitioner to delete the template themselves (Claude never deletes); then deactivate the customers (A and sub-customer) with contacts_deactivate (fresh sync_token, confirm true, small batches of ten at most). Open invoices are settled or written off only on the practitioner's instruction. Inactive records keep their history and can be reactivated.
4. **Returning**. Reactivate the QuickBooks customers with contacts_update active true, then reset Notes, rate and terms.
5. **Audit** (/contacts-audit). Compare Notion, QuickBooks and the calendar for every Active client and list differences. Read-only.

## 7. Tool quirks learned

- Large parallel batches of contacts_deactivate can fail with the worker restarting; keep batches small and check afterwards.
- A customer on a recurring template cannot be deactivated. recurring_update active false is ignored; schedule Unscheduled works. Only recurring_delete frees the customer, which the practitioner does themselves.
- contacts_search needs ids or a filter; summary rows lack custom fields; sync tokens go stale after any edit, so re-read.
- Names are visible in tool output for matching. Never copy them into chat, files, task names, summaries or memory.
