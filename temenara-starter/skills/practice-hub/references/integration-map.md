# Integration map: companion skills and plugins

Companion skills and plugins that work well alongside this plugin. Each is optional: if one isn't installed, the plugin skill works without it. Check what is installed with the practice-hub skill.

How to read the **Use** column:

- **Folded in**: the method was customised to practice standards and now lives inside the named Temenara skill. Use the plugin skill; the original stays installed as a reference for its core method.
- **Called on**: the plugin skill invokes it by name (with the Skill tool) for that step, and the practice rules still apply on top: codes only, no clinical content, the practitioner's yes before anything outward.
- **Not used**: not part of the plugin's way of working, with the reason.

Whenever a companion skill would send, post, publish, delete, pay or file, Temenara rules win and the practitioner's approval is still needed (practice-guardrails, section 5).

## Email and client communication

| Companion | Use | Where | Notes |
| --- | --- | --- | --- |
| resend:resend | Called on | email-client, website-domain-email | API details: send-email, batch, templates, broadcasts, webhooks, idempotency. |
| resend:email-best-practices | Folded in | website-domain-email | SPF, DKIM and DMARC, bounces, suppressions, list hygiene. |
| resend:react-email | Called on | email-client (template rebuilds only) | Only when the practitioner asks for a template change; the Python generator is the current source. |
| resend:agent-email-inbox | Called on, carefully | automations | Only to design inbound routing for practice inboxes. Never an auto-reply to a client: every reply is a draft for the practitioner. |
| marketing:email-sequence | Called on, carefully | waiting-list, automations | Only for a gentle enquiry or waiting-list check-in sequence in Resend. No sales language, urgency or discounts; every step approved. |
| design:ux-copy | Called on | email-client, website-domain-email | Subject lines, buttons, form labels, error and empty states. |
| howtotalk:howtotalk, nvc, desc, crucial-conversations, difficult-conversations | Folded in | practice-voice (`skills/practice-voice/references/conversation-frameworks.md`) | Only for admin conversations (fees, missed-session charges, late payment, boundaries, complaints acknowledgement, colleague emails). Never for clinical work or anyone in distress. |
| pdf-viewer:open, anthropic-skills:pdf | Called on | client-resources, email-client | Previewing a worksheet before choosing it for a client. |

## Notion, tasks and planning

| Companion | Use | Where | Notes |
| --- | --- | --- | --- |
| Notion create-page, create-database-row, database-query, find, search | Folded in | notion-brain | The Notion teamspace ids, fields and tool lessons apply. |
| Notion create-task, tasks:setup, tasks:plan, tasks:build | Folded in | notion-brain (Tasks & planning) | Tasks are named by code or topic, never by a client's name. |
| Notion notion-planner | Called on | notion-brain | For multi-step practice projects (launches, policy rewrites, the January launch). |
| Notion notion-weekly-project-digest | Called on | weekly-rhythm | Friday wrap-up's "what moved in Notion this week". Counts only. |
| Notion notion-create-my-team-handbook | Folded in | sops-and-runbooks | Practice handbook structure. |
| Notion notion-database-designer | Called on | notion-brain | New trackers only after the practitioner agrees the fields. |
| notion-memory:notion-spec-to-implementation | Called on | plugin-upkeep, notion-brain | Turning an agreed spec page into tasks. |
| productivity:task-management, update, memory-management | Folded in | notion-brain | The practice's task list is Notion, not a TASKS.md file. Memory notes follow project memory rules. |

## Books, tax and money

| Companion | Use | Where | Notes |
| --- | --- | --- | --- |
| finance:close-management, uk-accounting:close-management | Folded in | month-end-close | UK sole-trader, cash-basis version. |
| finance:reconciliation, uk-accounting:reconciliation | Folded in | month-end-close | Bank, Stripe and GoCardless payouts against QuickBooks. Reconciliations are finished only on the practitioner's yes. |
| aligned-tax:aligned-tax-mtd | Called on | tax-mtd-self-assessment | Reading obligations and readiness. Never two products filing one quarter; never submit. |
| uk-accounting:mtd-filing | Called on (reference) | tax-mtd-self-assessment | ITSA rules and checks only. The practitioner submits. |
| small-business:tax-prep | Called on (structure only) | finance-summaries | Its chain (books closed, then pack) is useful; its US federal content is not. |
| intuit-quickbooks:business-health-check | Called on | month-end-close | Read-only briefing; figures stay aggregate. |
| intuit-quickbooks:chase-overdue-invoices | Not used | | The practice uses its own payment-reminder routine and templates. |
| intuit-quickbooks payroll skills | Not used | | No employees. |

## Compliance, legal and privacy

| Companion | Use | Where | Notes |
| --- | --- | --- | --- |
| legal:compliance-check, operations:compliance-tracking | Folded in | ethics-and-compliance | The professional bodies, ICO, UK GDPR, insurance. |
| legal:legal-risk-assessment, operations:risk-assessment | Folded in | sops-and-runbooks (risk register), ethics-and-compliance | Severity by likelihood; business risks only, never client risk. |
| legal:review-contract | Called on | ethics-and-compliance | Supplier terms and processor agreements; questions for the practitioner, not legal advice. |
| legal:legal-response | Called on, carefully | ethics-and-compliance | Drafting acknowledgements of data-rights requests or complaints for the practitioner to edit; nothing sent without them. |
| privacy-legal:dpa-review | Called on | ethics-and-compliance | Each processor's DPA against the practice's needs. |
| privacy-legal:customize | Called on (once) | ethics-and-compliance | Setting that plugin's profile to a UK sole-practitioner therapist. |
| privacy-legal:reg-gap-analysis, policy-monitor | Folded in | ethics-and-compliance | Gap lists and a review rhythm. |
| regulatory-legal:policy-redraft | Called on, only when asked | ethics-and-compliance | Marked-up suggestions only, labelled DRAFT for the practitioner; never applied to a live policy. |
| temenara-starter:privacy-check | Own | practice-guardrails | |
| legal-builder-hub:skills-qa, related-skills-surfacer | Called on | plugin-upkeep | Quality checks for the plugin's own skills. |

## Operations, research and knowledge

| Companion | Use | Where | Notes |
| --- | --- | --- | --- |
| operations:runbook, process-doc, process-optimization | Folded in | sops-and-runbooks | |
| ai-native-os:design-a-loop | Folded in | automations | Loop design: trigger, inputs, checks, output, human gate. |
| ai-native-os:ship-with-confidence-flow | Folded in | plugin-upkeep | Test, review and safety pass before a new version. |
| deep-research (anthropic-skills:deep-research) | Called on | practice-search, ethics-and-compliance | Regulatory or professional research with sources. |
| enterprise-search:search, digest, knowledge-synthesis, source-management | Called on | practice-search, weekly-rhythm | Cross-source search and digests; private sources stay excluded. |
| design:accessibility-review, design-skills:accessibility-audit | Called on | website-domain-email | WCAG checks of the website, forms and email templates. |
| cloudflare:cloudflare | Folded in (read-only) | website-domain-email | Product choice and checks. Changes are made by the practitioner's administrator. |

## Building and maintaining the plugin

| Companion | Use |
| --- | --- |
| plugin-dev:create-plugin, plugin-structure, plugin-settings, hook-development, agent-development, skill-development, command-development, mcp-integration | Called on by plugin-upkeep |
| cowork-plugin-management:cowork-plugin-customizer | Called on by plugin-upkeep |
| skill-creator | Called on by plugin-upkeep for description testing |
