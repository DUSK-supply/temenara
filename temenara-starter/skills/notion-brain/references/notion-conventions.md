# Notion conventions for the Notion teamspace

## Page titles and naming

- Plain titles that say what the page is: "Cancellation policy", "Runbook: monthly invoicing", "SOP: new client set-up".
- No client names outside Clients and Enquiries. Use codes (CPL-xxx-A/B, IND-xxx), initials or topics.
- Dates in titles as "11 December 2026" (day month year) when a page is dated; YYYY-MM for monthly pages.

## Document and policy versions

Each controlled document (policy, client-facing template, SOP, runbook, FAQ answer) carries these properties or, for plain pages, a header block:

| Field | Meaning |
| --- | --- |
| Version | 1.0 for the first approved version; 1.1 for wording fixes; 2.0 for a change of substance |
| Status | Draft, Review, Active, Superseded |
| Effective date | When the version took effect |
| Review date | Next planned review (policies yearly unless a body requires otherwise) |
| Owner | The practitioner |
| Change notes | One line per version: what changed and why |
| Current file | Link to the live file or page |

Rules:

1. A new version starts as Draft. Claude writes drafts when the practitioner asks and when the monthly policy drift check finds a policy out of date (ethics-and-compliance skill); only the practitioner approves a version.
2. The practitioner approves, then the new version becomes Active and the old one Superseded, moved to Archive with its dates. Nothing is overwritten without the previous version kept.
3. Every status change gets a Change Log row and, for a policy, a Policy register update.
4. Client-facing changes (fees, terms, FAQs, the website) are checked for consistency with the consistency-checker agent before they go Active.

## Change Log row

Fetch the Change Log data source for its exact fields. A row records: date, area, page or record changed, what changed (one line, no client names), why, who asked (the practitioner or a routine), and a link. One row per change; a batch of identical changes can share one row with a count.

## Privacy tiers (Document library)

- **Internal**: the practitioner only. Default for everything.
- **Client-only**: shared with a client on purpose (for example a signed agreement template). Sharing changes need the practitioner's yes.
- **Public**: on the website. Publishing needs the practitioner's yes.

Nothing is made Client-only or Public without the practitioner's yes.

## Decisions

Settled decisions go in the Decision Log (date, decision, who decided, source, affected pages). When a decision changes a skill in this plugin, note it for plugin-upkeep.

## Tasks

Title verb first ("Renew indemnity insurance", "File Zoho DPA"), never a client name. Link the source page. Close tasks by status, never by deleting.
