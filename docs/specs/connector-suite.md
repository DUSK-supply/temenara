# Connector suite: how practitioners connect their own platforms and apps

Status: stage 1 for Coordinator review. Date: 16 Dec 2026. Read with `plugin-completion.md` (research log R1 to R29, cited here as R-numbers), `architecture.md` section 12, `billing-architecture.md` section 9 (no stored data), and `temenara-starter/config/connector-routing.json` (the vendor list, dated 15 Dec 2026).
Tags: VERIFIED, UNVERIFIED, DECISION NEEDED as in the other spec.

## 0. Answer

1. **There are two kinds of connector in this product.** (a) The **Temenara connector**: our own remote MCP server (`services/mcp`), one surface, three tool groups (public, starter, practice) by plan. (b) **Practice connectors**: the user's own calendar, email, notes, accounting and so on, which the user adds in Claude from the vendor's official connector (bring your own, BYO).
2. **Default (D-CN1): BYO only in v1.** Temenara builds no hosted connector to a third-party platform. Reasons: a hosted bridge must hold the user's OAuth token for that vendor, which contradicts "Temenara holds no tokens and stores no practice data" (`billing-architecture.md` section 9); the directory requires a server to call its own APIs or ones it legitimately proxies, and rejects connectors that transfer money (R23); and the vendor's official connector already carries the vendor's own review, scopes and consent screen.
3. **Skills reference categories, not vendors** (`calendar`, `email`, `accounting` and so on). Each category has a small capability contract (section 4). The vendor list stays in `config/connector-routing.json`, which is the only file edited when a vendor changes.
4. **The Temenara connector is the only surface we submit to the connectors directory** and the only one that must satisfy the tool-annotation, OAuth and data-handling rules (R23, R24). Its tool groups are annotated and tested as in `plugin-completion.md` and the MCP milestones.

## 1. Evidence

| Fact | Status | Source (read 16 Dec 2026) |
|---|---|---|
| Plugins can reference remote MCP servers; a fixed-URL server is listed under Connectors in Chat and Cowork and loads in Code | VERIFIED | claude.com/docs/plugins/platform-support (R8) |
| A directory connector must be a remote HTTPS MCP server with OAuth 2.0 where it acts on a user's account; skills are not a standalone submission and must ride in a plugin | VERIFIED | claude.com/docs/connectors/building/submission (R23, R28) |
| A server must call its own first-party APIs or ones it legitimately proxies; connectors that transfer money are not accepted | VERIFIED | claude.com/docs/connectors/building/review-criteria (R23) |
| Catch-all tools fail review: read and write operations live in separate tools | VERIFIED | same page (R23) |
| Whether each vendor in `connector-routing.json` currently offers an official connector, and what scopes it asks for | UNVERIFIED by this thread. The file marks 11 of 15 routes "directory" as of 15 Dec 2026 from an earlier thread. Re-check each in the Claude directory before README claims | `connector-routing.json` |
| Users can add any remote MCP server as a custom connector (Team and Enterprise may restrict) | VERIFIED in outline (submission page mentions custom connectors); admin restrictions UNVERIFIED in detail | R23 page |

## 2. Categories and supported list

Auth column: how the user signs in. All official vendor connectors use OAuth where the vendor offers it; where a vendor offers only an API key, the user pastes it into the vendor connector's own dialog, never into a Temenara file (report 06). Scopes are the minimum Temenara skills need, stated as a request to the vendor connector, not as something Temenara enforces. Read versus write follows `config/tool-policy.json` (reads silent, writes ask, deletes and money refused). Plan is the lowest plan whose skills use the category.

| Category | Job | Vendors (from routing file, 15 Dec 2026, UNVERIFIED availability) | Auth | Minimum scopes (generic) | Read tools used | Write tools used (always asked) | Plan | Decision |
|---|---|---|---|---|---|---|---|---|
| calendar | Sessions, availability, consultation times | Google Calendar, Microsoft 365 calendar, Calendly, Cal.com, Acuity | OAuth (vendor) | read events, free and busy; create event | list events, free and busy | create or update event | Starter | BYO |
| email | Draft and send client email | Gmail, Microsoft 365 mail, Resend, Brevo | OAuth, or API key in vendor dialog | create draft, send | list templates, read sent log | create draft, send (send gate) | Starter | BYO; every send asks |
| mailbox | Read the practice inbox on request | Gmail, Microsoft 365, Titan, Zoho | OAuth | read messages (asked per item) | search, read | none | Starter | BYO; reading client messages asks |
| documents | Policies, templates, exports | Local folder, Google Drive, OneDrive and SharePoint, Dropbox, Box | OAuth | read files in chosen folders; create files | list, read | create or update (asks) | Starter | BYO; protected folders refused |
| notes and records | Wait list, client codes, renewals, knowledge base, change log | Notion, local folder, Sheets or Excel | OAuth | read and write chosen pages | query, read | create or update row (asks) | Starter | BYO |
| practice management | Optional mirror of diary and clients | SimplePractice, Jane, WriteUpp, Cliniko, Halaxy | Vendor-specific | read appointments | read only if a connector exists | none by default | Practice | BYO if the vendor offers one, else none (section 3) |
| accounting | Invoices, contacts, reports, bank feed | QuickBooks, Xero, FreshBooks, FreeAgent, Sage | OAuth | read reports and contacts; create draft invoice | reports, invoices | draft invoice, contact create (contact guard) | Practice | BYO; deletes, bill payments and transfers refused |
| payments | Card payouts and fees, for the books | Stripe, Square, GoCardless | OAuth or API key in vendor dialog | read payouts and balance | payouts, balance | none | Practice | BYO read only; refunds, charges, subscriptions refused. A Temenara-hosted payments tool is not built (R23) |
| video | Meeting links and registrations | Zoom, Microsoft Teams, Google Meet via calendar, Doxy.me (links pasted) | OAuth | create meeting | meeting list | create or update meeting (asks) | Starter | BYO; recordings and transcripts refused |
| forms and scheduling | Intake and contact form structure, booking pages | Tally, Jotform, Typeform, Google Forms; Calendly, Cal.com | OAuth or API key in vendor dialog | read form structure and counts | structure, counts | build or publish form (asks) | Starter | BYO; reading answers refused |
| tax | Deadlines and readiness (UK module) | Accounting system MTD feature; third-party tax modules; official pages | OAuth (vendor) or none | read obligations | obligations | none | Practice | BYO; submissions to any tax authority refused |
| legal and compliance sources | Official policy and ethics pages | Official pages, Temenara reference tools | none (public) | none | fetch, search | none | Starter (one body), Practice (all) | **Temenara-hosted**, public data, read-only |
| domain | Website, DNS, deliverability checks | Public pages, Cloudflare, Squarespace | OAuth or none | read | read | none | Practice | BYO |
| **Temenara connector** | Plan, reference data, legal documents, compute, playbooks | `services/mcp` | OAuth 2.1 via WorkOS AuthKit | `temenara:read` and per-plan capabilities from D1 | all read tools | commit tools with elicitation (section 5) | Guest, Starter, Practice | **Hosted by Temenara** |

Rows are guidance for skills. They do not make Temenara responsible for any vendor's connector.

## 3. BYO versus Temenara-hosted: the decision per connector (D-CN1)

Options:

| | A. BYO only (recommended) | B. Hosted bridges for vendors with no official connector | C. Hosted bridges for everything |
|---|---|---|---|
| Token held by Temenara | No | Yes, encrypted, per user | Yes |
| Fits no-stored-data answer | Yes | No: reverses `billing-architecture.md` section 9; needs a DPIA, sub-processor entries, a UK GDPR review, a region choice | No |
| Directory review | One connector to pass | One per bridge, each with tool design, OAuth and privacy rules | Many |
| Vendor changes | The vendor's problem | Ours | Ours |
| User effort | Add each connector once in Claude | Sign in once to Temenara | Same |
| Gap | Vendors with no official connector (several practice management systems, FreeAgent, Sage per the routing file) stay manual: the skill asks for an export or figures | Closed | Closed |

Recommendation: **A**. Trade-off: practitioners on a vendor with no connector get a manual path (export or pasted figures), which the skills already support ("If none is connected, the skills ask you for an export or the figures instead", `CONNECTORS.md`). Revisit B only if several paying users ask for the same missing vendor, and then do the privacy work first. **Default if Dan does not answer: A.**

If B is chosen later, each bridge is its own directory-compliant surface or a clearly separate tool group with `title`, `readOnlyHint` or `destructiveHint`, names of 64 characters or fewer, descriptions that describe, separate read and write tools, idempotency keys, and an audit log without client content. Those rules are already written into `api-and-data.md` section 0 and are tested for the Temenara connector now.

## 4. What each category exposes to skills

A skill names a category and a capability, never a vendor tool name. Capabilities map to vendor tool names by pattern in `config/tool-policy.json` and `connector-routing.json`. Skills do not need changing when a vendor is swapped.

| Category | Capabilities skills may rely on | Skills that use it (starter or practice) |
|---|---|---|
| calendar | `calendar.list_events`, `calendar.free_busy`, `calendar.create_event`, `calendar.update_event` | open-slots, capacity-planner, match-slot, consultation-options, weekly-rhythm, monday-brief |
| email | `email.list_templates`, `email.create_draft`, `email.send` | email-client, client-comms, referral-draft, send-gate-reviewer |
| mailbox | `mailbox.search`, `mailbox.read` | practice-search, find |
| documents | `documents.list`, `documents.read`, `documents.create` | client-resources, resources, policy-check |
| notes and records | `records.query`, `records.create_row`, `records.update_row`, `records.read_page` | waiting-list, new-client, client-lifecycle, notion-brain, cpd-check, renewals, knowledge-base |
| practice management | `pm.list_appointments` | capacity-planner (optional) |
| accounting | `accounting.reports`, `accounting.list_invoices`, `accounting.create_draft_invoice`, `accounting.find_contact`, `accounting.create_contact` | monthly-invoicing, month-end-close, finance-summaries, contacts-audit, contact-standards, month-summary |
| payments | `payments.list_payouts`, `payments.balance` | month-end-close |
| video | `video.create_meeting` | new-client, consultation-options |
| forms and scheduling | `forms.list_forms`, `forms.read_structure` | new-client, website-domain-email |
| tax | `tax.obligations` | tax-mtd-self-assessment, mtd-check, year-end-pack |
| legal and compliance sources | `legal.sources`, `legal.document`, `legal.search`, `legal.diff` (Temenara tools `temenara_directory_*`, `temenara_legal_*`) | legal-fetch, ethics-and-compliance, policy-drift-watcher, compliance-auditor |
| domain | `domain.dns_read` | website-domain-email, website-checker |

Edit list for the build milestone (not started): rewrite `temenara-starter/CONNECTORS.md` by category; add `temenara-practice/CONNECTORS.md`; in `email-client`, calendar skills and the finance skills, replace any vendor name in the body with the category name and "your connected `[category]` connector"; add one "works without this connector" line where missing. No script changes.

## 5. The Temenara connector: tool groups and server-side actions

- Public group (guest): `temenara_plan_status`, `temenara_directory_bodies`, `temenara_directory_sources`, `temenara_agent_brief` (guest agents are not served).
- Starter group: `temenara_reference_get`, `temenara_legal_doc_get`, `temenara_playbook_get` (starter playbooks, if any).
- Practice group: the 15 tools in `api-and-data.md` section 1, plus `temenara_playbook_get` for Practice playbooks.
- "Server-side tool calls" in the brief are read as: **server-side compute and server-side gating**. None calls a third-party API for the user (D-CN1). The only outward effects the server has are fetching public official pages for legal documents and writing its own D1 and R2 rows. Because there is no outbound send, the send gate stays in skills and in the user's own email connector.
- Where a Temenara tool does change something of the user's (for example saving the chosen legal body, `account_bodies`), it is a separate commit tool with `destructiveHint: true`, an `idempotency_key`, and an elicitation step that asks the user to confirm (R26). Each write writes one audit row: user id, tool, time, request id, no content.
- Hidden-tools rule stays: paid tools are absent from `tools/list` for lower plans and return `plan_required` if called by name (already decided).

## 6. Open items and decisions

| ID | Item | Default |
|---|---|---|
| D-CN1 | BYO only versus hosted bridges (section 3) | BYO only |
| D-CN2 | Re-check every vendor row against the Claude directory and vendor docs before any README claim | Do it at M-CN1, mark each row with date |
| D-CN3 | Whether to submit `services/mcp` as a connector at all, in addition to the plugins (R28 says to submit the server anyway when a plugin points at it) | Yes, after the plugins pass |
| U-CN1 | Whether Chat and Cowork show a plugin-declared server under Connectors without extra steps (R8 says yes, once connected) | Spike S2 |
| U-CN2 | Behaviour of elicitation on each surface | Spike S5 |
