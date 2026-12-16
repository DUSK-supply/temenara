# Connectors

The systems Temenara can work with, what each is for, and how the plugin's guard treats it. The rules themselves are in `config/tool-policy.json`; the choices per purpose, with a note on each option, are in `config/connector-routing.json`. Your own choices are saved in your settings file during setup.

## How the plugin connects

There are two kinds of connector.

1. **Your own tools** (calendar, email, notes, accounting and so on). You add each one in Claude from the vendor's own connector (Settings, then Connectors, or the directory) and sign in once in the vendor's window. The plugin asks for no passwords, API keys or tokens and stores none. Skills name a category, such as your connected `[calendar connector]`, never a vendor. Which vendors fit each category is listed in `config/connector-routing.json`.
2. **The Temenara connector**, declared in this plugin's `.mcp.json`. It is optional. It gives plan status, reference data, official legal sources and, on the Practice plan, extra tools. Without it every Starter skill still works. It stores no client or practice data. Temenara sends nothing until you connect it, and then only the IDs, dates and amounts a tool needs.

**Read-only by default.** Reading is allowed. Anything that sends, posts, books or changes a record needs your yes to that exact action. Deleting, paying or moving money, and submitting anything to a tax authority, are refused whatever is asked.

In the guard column:

- **Silent**: no extra prompt from the plugin; the app's own permission checks still apply.
- **Asks**: you confirm that exact call in the app (or, with a switch set to `remind`, Claude is told your yes is still needed).
- **Refused**: never done by Claude.

If the connector you chose is not available, the plugin tells you and offers the others for the same purpose. If none is connected, the skills ask you for an export or the figures instead. Check any connector is suitable for health-related information under your data law before you connect it.

## Finance

Books, invoices, customers, bank feed, reconciliation, reports, tax-period figures.

Vendors: see `config/connector-routing.json` for this category.

Guard: reads silent; postings, sends, voids and contact changes follow the accounting_writes switch (ask by default); deletes, bill payments, transfers, payroll and lending refused.

## Payments

Card payments, payouts and fees (for the books).

Vendors: see `config/connector-routing.json` for this category.

Guard: payout and balance reads silent; reads touching customers ask; payments, refunds, transfers, charges and subscriptions refused.

## Scheduling

Sessions, availability, consultation times.

Vendors: see `config/connector-routing.json` for this category.

Guard: reads silent; event and link changes ask (outward_actions); deletes refused.

## Email

Client email: templates and sends.

Vendors: see `config/connector-routing.json` for this category.

Guard: template and log reads silent; reading client messages asks; every send asks (outward_actions) and gets the email review; removals refused.

## Mailbox

The practice inbox.

Vendors: see `config/connector-routing.json` for this category.

Guard: reading messages asks; sending and drafting ask; deleting refused.

## Documents

Practice documents, policies, templates, exports.

Vendors: see `config/connector-routing.json` for this category.

Guard: reads silent except protected folders; writes ask; deletes refused; clinical and restricted folders refused.

## Records

Enquiries and wait list, clients, sessions mirror, renewals, policies, change log, knowledge base.

Vendors: see `config/connector-routing.json` for this category.

Guard: reads silent; writes follow notion_writes or outward_actions (ask by default); deletes refused.

## Video

Online sessions: meetings and registration links.

Vendors: see `config/connector-routing.json` for this category.

Guard: meeting reads silent; create and update ask; recordings, transcripts, notes, summaries and chat refused.

## Forms

Intake and contact forms (structure only).

Vendors: see `config/connector-routing.json` for this category.

Guard: form structure and counts silent; reading answers refused; building or publishing asks.

## Tax

Tax deadlines, obligations and readiness (UK module only; FLAG elsewhere).

Vendors: see `config/connector-routing.json` for this category.

Guard: reads silent; drafts and preparation ask; submissions and declarations refused for every tax connector.

## Legal

Legislation and official guidance (no legal advice).

Vendors: see `config/connector-routing.json` for this category.

Guard: silent (read-only); anything that books, buys or sends asks.

## Compliance

Data protection, renewals, policies, requests and incidents.

Vendors: see `config/connector-routing.json` for this category.

Guard: reads silent; changes ask; deletes refused.

## Resources

Worksheets and handouts for clients.

Vendors: see `config/connector-routing.json` for this category.

Guard: silent; sharing a bundle or link only after the practitioner confirms the list.

## Domain

Website, DNS, email authentication.

Vendors: see `config/connector-routing.json` for this category.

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
