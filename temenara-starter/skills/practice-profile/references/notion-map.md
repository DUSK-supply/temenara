# Notion layout (recommended)

The practice-setup skill can build this layout in a teamspace the practitioner names (default "Practice HQ"), or map an existing one onto it. Page and database ids are never stored in the plugin: find each database by name with a Notion search scoped to the teamspace, and, if the practitioner agrees, list the ids in the settings file's Systems section. The Notion connector acts as the practitioner and can open locked pages: a reason for more care, not less.

## Sidebar pages

| Page | Holds |
| --- | --- |
| Practice Manager | Clients, Sessions, Payments, and the Enquiries & wait list page |
| Professional | Credentials, Renewals & deadlines ("Coming up" view), CPD & supervision log, Professional goals, Development actions |
| Legal & compliance | Policy register, Requests & incidents, Clinical will (a pointer only; its wording stays in the practitioner's own documents) |
| Finance & bookkeeping | Monthly figures, Fee schedule, Tax year pages, "Open invoices" and "Tax dates" views |
| Knowledge base | Documentation, practice handbook, referral network |
| Archive | Retired templates and pages (archive, never delete) |

## Databases

Clients, Sessions, Payments, Enquiries & wait list, Available sessions, Client Records (admin documents per client; open only for a named client task), Credentials, Renewals & deadlines, CPD & supervision log, Professional goals, Development actions, Policy register, Requests & incidents, Monthly figures, Change Log.

## Key fields and options

- **Clients**: Client Name (title; the real name, one of only two places a name may be written), Client code, Initials, Calendar label, Status (Initial consultation, Active, On break, Ending, Past, Closed), Therapy type (the services in the settings), Fee code (the codes in the settings file's Fees table), Fee (£), Frequency (Weekly, Fortnightly, Monthly, As agreed), Regular slot, Room, Format (In person, Online, Mixed), Partner (set on both partners), Primary billing contact (ticked on -A), Agreement status (Not sent, Sent, Signed), Form A received, Form B received (a tick only; the answers never go in Notion), Consents recorded, Start date, End date, Review due, Retention review, Enquiry, Sessions, Invoices, Client Records, Email, Phone, Notes (short admin notes only). Page templates: "New individual client", "New couple partner".
- **Sessions**: Session (title: the calendar label), Date, Status (Scheduled, Attended, Cancelled in time, Cancelled late (charged), Missed (charged), Cancelled by practice, Removed from calendar (check)), Session type (Individual, Couple, Psychosexual, Initial Consultation, Supervision, Review), Room, Format, Fee (£), Chargeable, Needs check, Check note (codes and initials only), Calendar event ID (stops duplicates), Source, Clients, Invoice, Payment status (rollup), Duration.
- **Payments** (a mirror; the accounting system is the source): Invoice number (title), Client (the billing contact), Invoice date, Due date, Amount (£), Status (Draft, Sent, Part paid, Paid, Overdue, Void), Paid date, Method, Reminder stage (None, First, Second, Final), Sessions covered, the accounting system link, Notes.
- **Enquiries & wait list**: Name (title; the real name), Client code, Status (New, Replied, On wait list, Consultation offered, Consultation booked, Consultation pending, Slot offered, Became client, Referred on, Withdrawn), Enquiry type (the services in the settings), Format (In person, Online, Either), Fee band (Standard, Reduced), Preferred days (the working days in the settings), Preferred times (Morning, Afternoon, Evening), Source, Date received, Date added to wait list, Days waiting (formula), Waited too long (formula: 4 weeks or more), Last contacted, Days since contact (formula), Next action, Next action date, Consultation date, Consultation paid, Matched session, Client, Email, Phone, Preferred contact, Notes (admin only; never what someone is struggling with).
- **Available sessions**: Slot (title), Day (the working days in the settings), Time, Room, Suits (Individual, Couple, Either), Available from, Status (Available, Held, Taken), Matched enquiry, Notes.
- **Credentials**: Credential (title), Type, Awarding or professional body, Number / reference (left for the practitioner), Completed / Issued, Renewal Due, State (Planned, In progress, Current, Renew soon, Expired), Verified?, Hours / Credits, Evidence, Attention (formula), Notes.
- **Renewals & deadlines**: Obligation (title), Category (Membership, Accreditation, Insurance, Data protection, Tax & MTD, Policy review, Supervision & CPD, Subscription & domain, Training), Due date, Remind from, Recurrence, Status (Upcoming, In progress, Complete, Not required), Owner, Evidence, Notes.
- **CPD & supervision log**: Activity (title), Type (Supervision, Consultation, CE / Course, Reading, Reflection, Peer Learning), Date, Hours, CPD year (2025/26, 2026/27, 2027/28; matches the professional body's membership year [CONFIRM]), Theme, Supervisor / provider, Key Takeaway (their own learning only, never a client), Status, Follow-up Needed, Next Review, Certificate.
- **Policy register**: Policy (title), Category (Client terms, Clinical practice, Data protection, Professional, Website), Audience, Status (Draft, Review, Active, Superseded), Effective date, Review date, Folder location, Current file, Link, Summary, Change notes, Owner. The wording lives in the practitioner's documents; Claude never writes policy wording.
- **Requests & incidents**: Request or incident (title), Type (Subject access request, Erasure request, Other data-rights request, Data breach, Complaint, Other), Date received, Respond by (formula: one month for data-rights requests, 72 hours for a breach, otherwise the Next step date), Status (Open, Reviewing, Waiting, Closed), Priority, Client code (never a name), Confidential, Reported to ICO, Next step date, Summary, Resolution, Evidence, Owner.
- **Monthly figures**: Entry (title), Month (first day of the month, or the tax-year start where it falls mid-month), Month label (for example "2026-11 Nov"), the accounting system account (select), the accounting system account id, Type (Income, Expense), Trade (Therapy practice, plus a second trade only if the settings name one), Tax year, Amount (£) (always positive), Signed amount (formula), Source, Note.
- **Change Log**: one row per change made in Practice HQ. Fetch it for its fields before adding a row.

The Owner fields take the practitioner's own Notion user.

## Saved views

Useful views to create (names only; ids are looked up at run time): Needs checking (Sessions), Wait list (Enquiries), Consultations (Enquiries), Open invoices (Payments), Coming up (Renewals & deadlines), Tax dates (Renewals & deadlines), All months (Monthly figures).

To read a view: query the data source in view mode with `view_url` = `https://app.notion.com/p/<database page id>?v=<view id without dashes>`.

## Reading without exhausting the quota

On plans below Business, SQL queries and rows-mode reads share a small quota that refills after about 30 minutes. Read through saved views in view mode wherever possible, and fetch a data source once for its schema. View mode shows formula values (Days waiting, Waited too long, Respond by, Attention) only as references, so work them out from the underlying dates.

## Editing safely (each edit with the practitioner's approval)

- Pages with template buttons (the Enquiries & wait list page among them): use `update_content`, never `replace_content`. Buttons cannot be edited or re-created by tools.
- Moving a linked view within a page is one `update_content` call that adds the tag in the new place and removes it from the old. Inserting the tag on another page makes a copy; removing the original needs the practitioner's yes.
- Several `update_content` inserts at one anchor can land in reverse order. Fetch after big edits. To fix, replace one `old_str` covering the whole region with the whole region in the right order.
- Moving database rows drops their properties. `create-view` with `parent_page_id` appends the view at the page end.
- Mentions are written `<mention url="..."/>`. Select option names cannot contain commas. Formula filters are not supported in the view language.
- Archive, never delete. Describe template promo blocks on an archive page under Archive > Template extras before removing them, and move whole template databases with `move-pages` so their samples stay intact.
- Log every change in the Change Log, with what changed and how to undo it.
- Real names only in Clients and Enquiries; code and initials everywhere else. Never write clinical detail anywhere in Notion.

## Clients: payment fields

Clients has two select properties that mirror the accounting system: **Payment terms** (the terms in the settings, for example Net 14, Due on receipt, Paid in advance) and **Payment method** (the methods in the settings, for example Card, Direct Debit, Bank transfer, Cash). Set on every Active client; keep them in step with the accounting system customer.
