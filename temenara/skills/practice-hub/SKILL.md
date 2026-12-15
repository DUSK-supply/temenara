---
name: practice-hub
description: This skill should be used first for any professional-practice task in the practice when it is not obvious which tool fits - admin, books, tax, email, Notion, compliance, policies, SOPs, runbooks, automations, website, research or planning. It routes the request to the right Temenara skill, agent or command, and to the installed companion skills and connectors that skill calls on. Trigger phrases include "where do I start", "which tool", "help me with the practice", "can Claude do", "what's the best way to", "set this up" and "run the practice".
argument-hint: "<what you want to get done, in your own words>"
---

# Practice hub (the front door)

Request: $ARGUMENTS

Temenara is the single home for running the practice's business side. Every practice task starts here or in one of the skills this page routes to. Other installed plugins and skills are used **through** the plugin's skills, so the practice's rules, voice and safeguards always apply on top of them.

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

## How to route

1. Read the request. If it mentions suicide, self-harm, abuse or danger about a real person, stop and follow the risk-language-stop skill.
2. Find the row in the table below. If two fit, pick the one closest to the practitioner's goal and say which you chose.
3. Load that skill and follow it. It names the companion skills and connectors to use; the full map is in `references/integration-map.md`.
4. If nothing fits, say so, suggest the nearest skill, and offer to add a runbook for it (sops-and-runbooks skill).

| Goal | Plugin skill (command) | Agent for big reads |
| --- | --- | --- |
| Enquiries, waiting list, matching, consultations | waiting-list (/waitlist-review, /match-slot, /consultation-options) | waitlist-matcher |
| Free time and capacity | capacity-planner (/open-slots) | capacity-scanner |
| New client, break, return, ending | client-lifecycle (/new-client, /ending-client) | contacts-auditor |
| Contacts across Notion, QuickBooks and the calendar | contact-standards (/contacts-audit) | contacts-auditor |
| Any client or enquirer email | email-client (route and send gate in client-comms) | send-gate-reviewer |
| Worksheets and resources | client-resources (/resources) | |
| Monthly invoices | monthly-invoicing | |
| Month-end close and reconciliation | month-end-close (/month-summary) | books-reconciler, month-end-preparer |
| MTD quarterly update, Self Assessment, year-end | tax-mtd-self-assessment (/mtd-check), finance-summaries (/year-end-pack) | month-end-preparer |
| Renewals, CPD, supervision hours | renewals-compliance (/renewals, /cpd-check) | renewals-watcher |
| Ethics, data protection, ICO, DPAs, contracts, policy reviews | ethics-and-compliance (/policy-check) | compliance-auditor, consistency-checker, policy-drift-watcher |
| Monday brief, Friday wrap-up, weekly digest | weekly-rhythm (/monday-brief, /friday-wrapup) | weekly-brief-writer |
| Notion pages, tasks, plans, change log, versions | notion-brain | notion-librarian |
| SOPs, runbooks, process improvement, risk | sops-and-runbooks | |
| Scheduled tasks and loops | automations | any read-only agent |
| Website, domain, DNS, email authentication, accessibility | website-domain-email | website-checker |
| Referrals out | referrals-out (/referral-draft) | |
| Policies, templates, FAQ answers | knowledge-base | consistency-checker |
| Finding anything | practice-search (/find) | |
| Is everything working? | systems-health (/systems-check) | |
| Privacy check before sharing | practice-guardrails (/privacy-check) | privacy-reviewer |
| Changing or extending this plugin | plugin-upkeep | |
| Wording for clients and colleagues | practice-voice | |

## Notion is the brain

The Notion teamspace (named in the settings) is the master record for documents, policies and their versions, the Change Log, compliance, plans, tasks and the session mirror (notion-brain skill). The session calendar named in the settings remains the live diary and QuickBooks the books; Notion mirrors what they hold. When something is decided or changed, it ends up in Notion with a Change Log row.

## Connectors

The plugin uses the connectors already signed in on the practitioner's account; it does not add its own copies. Which connector does what, the primary and fallback for each job, and how each one is used are in `${CLAUDE_PLUGIN_ROOT}/CONNECTORS.md` and `${CLAUDE_PLUGIN_ROOT}/config/connector-routing.json`.

## Additional resources

- `references/integration-map.md`: every installed companion skill and plugin, what it is used for here, and whether it is folded in, called on, or not used.
