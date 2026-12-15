# Connectors

The systems Temenara can work with, what each is for, and how the plugin's guard treats it. The rules themselves are in `config/tool-policy.json`; the choices per purpose are in `config/connector-routing.json`. Your own choices are saved in your settings file during setup.

## How the plugin connects

The plugin uses connectors you have already signed in to in Claude (Settings, then Connectors, or the directory). It ships **no `.mcp.json`** and asks for no passwords, API keys or tokens. There is one sign-in per system, made by you in the vendor's own window.

**Read-only by default.** Reading is allowed. Anything that sends, posts, books or changes a record needs your yes to that exact action. Deleting, paying or moving money, and submitting anything to a tax authority, are refused whatever is asked.

In the guard column:

- **Silent**: no extra prompt from the plugin; the app's own permission checks still apply.
- **Asks**: you confirm that exact call in the app (or, with a switch set to `remind`, Claude is told your yes is still needed).
- **Refused**: never done by Claude.

"Directory" means the connector was listed in the Claude directory on 15 December 2026. Others are vendor or community servers: check they are available, and suitable for health information under your data law, before connecting them.

If the connector you chose is not available, the plugin tells you and offers the others for the same purpose. If none is connected, the skills ask you for an export or the figures instead.

## Finance

Books, invoices, customers, bank feed, reconciliation, reports, tax-period figures.

| Option | Availability | Notes |
| --- | --- | --- |
| Intuit QuickBooks | Directory | The current QuickBooks connector (earlier called QuickBooks Labs). The older connector is retiring in January 2027. |
| Xero | Directory | Directory connector reads reports and figures; writes need a write-capable Xero server. |
| FreshBooks | Directory | Reports and records; read-mostly. |
| FreeAgent | Check first | Popular with UK sole traders. |
| Sage Accounting | Check first | |

Guard: reads silent; postings, sends, voids and contact changes follow the accounting_writes switch (ask by default); deletes, bill payments, transfers, payroll and lending refused.

## Payments

Card payments, payouts and fees (for the books).

| Option | Availability | Notes |
| --- | --- | --- |
| Stripe | Check first | |
| Square | Check first | |
| GoCardless | Check first | Direct Debit (UK and EU). |
| The accounting system's own payments | Through another route | |

Guard: payout and balance reads silent; reads touching customers ask; payments, refunds, transfers, charges and subscriptions refused.

## Scheduling

Sessions, availability, consultation times.

| Option | Availability | Notes |
| --- | --- | --- |
| Google Calendar | Directory | |
| Microsoft 365 (Outlook calendar) | Directory | Search and availability; read-only. |
| Calendly | Directory | |
| Cal.com | Check first | |
| Acuity Scheduling | Check first | |

Guard: reads silent; event and link changes ask (outward_actions); deletes refused.

## Email

Client email: templates and sends.

| Option | Availability | Notes |
| --- | --- | --- |
| Resend | Check first | Branded templates through the email-client skill. |
| Gmail | Directory | Drafts and sends from the practice mailbox. |
| Microsoft 365 (Outlook) | Directory | Search only in the directory connector; sending needs another route. |
| Brevo | Directory | Practice notices to consenting current clients only; never marketing. |

Guard: template and log reads silent; reading client messages asks; every send asks (outward_actions) and gets the email review; removals refused.

## Mailbox

The practice inbox.

| Option | Availability | Notes |
| --- | --- | --- |
| Gmail | Directory | |
| Microsoft 365 (Outlook) | Directory | |
| Titan Email | Directory | |
| Zoho Mail | Check first | |

Guard: reading messages asks; sending and drafting ask; deleting refused.

## Documents

Practice documents, policies, templates, exports.

| Option | Availability | Notes |
| --- | --- | --- |
| Local folder | Built in | |
| Google Drive | Directory | |
| Microsoft 365 (OneDrive, SharePoint) | Directory | |
| Dropbox | Directory | |
| Box | Directory | |
| Claude Docs and Artifacts | Directory | Sharing write-ups. |

Guard: reads silent except protected folders; writes ask; deletes refused; clinical and restricted folders refused.

## Records

Enquiries and wait list, clients, sessions mirror, renewals, policies, change log, knowledge base.

| Option | Availability | Notes |
| --- | --- | --- |
| Notion | Directory | |
| Local folder (markdown or spreadsheet) | Built in | |
| Microsoft 365 or Google Drive spreadsheets | Directory | |
| Practice management system (for example SimplePractice, Jane, WriteUpp, Cliniko, Halaxy) | Check first | Appointments, invoices and codes only; clinical notes and intake answers refused. |

Guard: reads silent; writes follow notion_writes or outward_actions (ask by default); deletes refused.

## Video

Online sessions: meetings and registration links.

| Option | Availability | Notes |
| --- | --- | --- |
| Zoom | Directory | |
| Microsoft Teams (Microsoft 365) | Directory | Availability only. |
| Google Meet (via Google Calendar) | Directory | |
| Doxy.me | Not connected | |

Guard: meeting reads silent; create and update ask; recordings, transcripts, notes, summaries and chat refused.

## Forms

Intake and contact forms (structure only).

| Option | Availability | Notes |
| --- | --- | --- |
| Tally | Check first | |
| Jotform | Directory | |
| Typeform | Check first | |
| Google Forms | Check first | |

Guard: form structure and counts silent; reading answers refused; building or publishing asks.

## Tax

Tax deadlines, obligations and readiness (UK module only; FLAG elsewhere).

| Option | Availability | Notes |
| --- | --- | --- |
| Accounting system's MTD feature (QuickBooks, Xero, FreeAgent, Sage) | Through another route | UK: one product per tax period. |
| aligned-tax | Check first | UK MTD obligations. |
| flonancial | Check first | UK MTD deadlines and drafts. |
| Official pages (gov.uk, irs.gov, canada.ca, ato.gov.au) | Built in | |

Guard: reads silent; drafts and preparation ask; submissions and declarations refused for every tax connector.

## Legal

Legislation and official guidance (no legal advice).

| Option | Availability | Notes |
| --- | --- | --- |
| uk-legal | Check first | UK legislation and HMRC manuals. |
| Official pages via WebFetch (legislation.gov.uk, ico.org.uk, hhs.gov, priv.gc.ca, oaic.gov.au) | Built in | |
| LegalZoom | Directory | US: referral to an attorney only. |

Guard: silent (read-only); anything that books, buys or sends asks.

## Compliance

Data protection, renewals, policies, requests and incidents.

| Option | Availability | Notes |
| --- | --- | --- |
| Records route (Notion or local) | Through another route | |
| Professional body and regulator pages via WebFetch | Built in | |
| Jotform Sign | Directory | Agreements; sending for signature asks. |

Guard: reads silent; changes ask; deletes refused.

## Resources

Worksheets and handouts for clients.

| Option | Availability | Notes |
| --- | --- | --- |
| Client Resources | Check first | Worksheet catalogue and bundle links, if installed. |
| Documents route (Drive, OneDrive, Dropbox, Box, local) | Through another route | |
| Notion knowledge base | Directory | |

Guard: silent; sharing a bundle or link only after the practitioner confirms the list.

## Domain

Website, DNS, email authentication.

| Option | Availability | Notes |
| --- | --- | --- |
| Public pages via WebFetch | Built in | |
| Cloudflare | Check first | |
| Squarespace | Directory | |
| Domain registrar's own server | Check first | |

Guard: read-only; any write is refused or asks; the practitioner or their web person makes changes.

## Always refused

| Area | Why |
| --- | --- |
| Clinical notes, intake and health form answers, supervision records, session recordings and transcripts | Clinical material. Claude never opens them, in any system, folder or browser tab |
| Deleting anything | Archive, void or mark inactive instead, with your yes |
| Paying, refunding, transferring or charging money | Money stays with you |
| Submitting to a tax authority (HMRC, IRS, CRA, ATO or any other) | Submissions are yours alone |
| Online banking, tax authority accounts and practice-management client portals in the browser | They hold money, submissions and client records |

## Not connected, on purpose

Clinical notes apps, online banking and tax authority accounts are never connected. The bank is seen only through the accounting system's bank feed, if you use one.
