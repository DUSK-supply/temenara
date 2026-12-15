# Connectors

The systems Temenara can work with, what each is for, and how the plugin's guard treats it. The rules themselves are in `config/tool-policy.json`; the choices per purpose, with a note on each option, are in `config/connector-routing.json`. Your own choices are saved in your settings file during setup.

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

Options: Intuit QuickBooks (directory), Xero (directory), FreshBooks (directory), FreeAgent (check first), Sage Accounting (check first).

Guard: reads silent; postings, sends, voids and contact changes follow the accounting_writes switch (ask by default); deletes, bill payments, transfers, payroll and lending refused.

## Payments

Card payments, payouts and fees (for the books).

Options: Stripe (check first), Square (check first), GoCardless (check first), The accounting system's own payments (through another route).

Guard: payout and balance reads silent; reads touching customers ask; payments, refunds, transfers, charges and subscriptions refused.

## Scheduling

Sessions, availability, consultation times.

Options: Google Calendar (directory), Microsoft 365 (Outlook calendar) (directory), Calendly (directory), Cal.com (check first), Acuity Scheduling (check first).

Guard: reads silent; event and link changes ask (outward_actions); deletes refused.

## Email

Client email: templates and sends.

Options: Resend (check first), Gmail (directory), Microsoft 365 (Outlook) (directory), Brevo (directory).

Guard: template and log reads silent; reading client messages asks; every send asks (outward_actions) and gets the email review; removals refused.

## Mailbox

The practice inbox.

Options: Gmail (directory), Microsoft 365 (Outlook) (directory), Titan Email (directory), Zoho Mail (check first).

Guard: reading messages asks; sending and drafting ask; deleting refused.

## Documents

Practice documents, policies, templates, exports.

Options: Local folder (built in), Google Drive (directory), Microsoft 365 (OneDrive, SharePoint) (directory), Dropbox (directory), Box (directory), Claude Docs and Artifacts (directory).

Guard: reads silent except protected folders; writes ask; deletes refused; clinical and restricted folders refused.

## Records

Enquiries and wait list, clients, sessions mirror, renewals, policies, change log, knowledge base.

Options: Notion (directory), Local folder (markdown or spreadsheet) (built in), Microsoft 365 or Google Drive spreadsheets (directory), Practice management system (for example SimplePractice, Jane, WriteUpp, Cliniko, Halaxy) (check first).

Guard: reads silent; writes follow notion_writes or outward_actions (ask by default); deletes refused.

## Video

Online sessions: meetings and registration links.

Options: Zoom (directory), Microsoft Teams (Microsoft 365) (directory), Google Meet (via Google Calendar) (directory), Doxy.me (not connected).

Guard: meeting reads silent; create and update ask; recordings, transcripts, notes, summaries and chat refused.

## Forms

Intake and contact forms (structure only).

Options: Tally (check first), Jotform (directory), Typeform (check first), Google Forms (check first).

Guard: form structure and counts silent; reading answers refused; building or publishing asks.

## Tax

Tax deadlines, obligations and readiness (UK module only; FLAG elsewhere).

Options: Accounting system's MTD feature (QuickBooks, Xero, FreeAgent, Sage) (through another route), aligned-tax (check first), flonancial (check first), Official pages (gov.uk, irs.gov, canada.ca, ato.gov.au) (built in).

Guard: reads silent; drafts and preparation ask; submissions and declarations refused for every tax connector.

## Legal

Legislation and official guidance (no legal advice).

Options: uk-legal (check first), Official pages via WebFetch (legislation.gov.uk, ico.org.uk, hhs.gov, priv.gc.ca, oaic.gov.au) (built in), LegalZoom (directory).

Guard: silent (read-only); anything that books, buys or sends asks.

## Compliance

Data protection, renewals, policies, requests and incidents.

Options: Records route (Notion or local) (through another route), Professional body and regulator pages via WebFetch (built in), Jotform Sign (directory).

Guard: reads silent; changes ask; deletes refused.

## Resources

Worksheets and handouts for clients.

Options: Client Resources (check first), Documents route (Drive, OneDrive, Dropbox, Box, local) (through another route), Notion knowledge base (directory).

Guard: silent; sharing a bundle or link only after the practitioner confirms the list.

## Domain

Website, DNS, email authentication.

Options: Public pages via WebFetch (built in), Cloudflare (check first), Squarespace (directory), Domain registrar's own server (check first).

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
