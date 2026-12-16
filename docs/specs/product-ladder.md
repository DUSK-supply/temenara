# Product ladder: temenara-starter and temenara-practice

Status: design for Dan's approval. Author: split-architecture thread (Opus). Date: 15 Dec 2026. Branch `claude/t01-move-plugin-into-temenara`.
Read with `architecture.md` (how gating works), `api-and-data.md` (tools by plan), `build-plan.md` (tickets).
Brainstorming was self-directed from Dan's brief of 15 Dec 2026 (the starter and practice split). Every call below is reversible and is listed as a decision in section 8.
**Update, 15 Dec 2026 (billing thread):** Dan approved the pricing in section 7 and the agent split in principle, with tiers of his own wording (section 3). Billing is Paddle Billing, not Stripe (`billing-architecture.md`). Temenara stores no client data and no practice profile (`billing-architecture.md` section 9), so profile sync and server-held reminders are removed from Starter.

## 0. Answer

- Three rungs, one capability matrix. **01 Guest** (plugin installed, no account), **02 Starter** (free account, `temenara-starter`), **03 Practice** (paid, adds `temenara-practice` and unlocks the Temenara MCP server's full tool set).
- **Free is wide, paid is deep.** Starter keeps 37 of the 51 skills and 5 of the 15 agents (2 for a guest, 3 more once signed in; section 3): everything a practitioner needs to run the front door of a practice (profile, waiting list, diary reads, client comms with the send guard, referrals, CPD hours, Monday and Friday briefs, basic money summary). Practice adds the work that is slow, risky or legally heavy: tax and MTD, reconciliation, month end, legal sources and drift watching, compliance audits, automations, dashboards, and 12 agents.
- Where the value sits: **Practice value comes from data and compute behind the MCP server** (legal registry and diffs, MTD calendars and cumulative checks, reconciliation matching, scheduled watchers), plus the later Private Practice app. The Practice plugin's own text is thin on purpose, so nothing of value lives in a file anyone can copy.
- Size problem solved by the split: starter about 330 KiB, practice about 160 KiB before Phase 3 additions (section 6). The pending core-plus-studio card is superseded.
- Price (APPROVED by Dan, 15 Dec 2026, section 7): Starter £0. Practice **£14 a month or £140 a year**, founding rate £9 a month for life for the first 100 practices, 14-day trial with no card, 50% trainee discount. Billing through Paddle, mapped in `billing-architecture.md` section 4.

## 1. The ladder

| Rung | Who | How they get it | What works |
|---|---|---|---|
| 01 Guest | Installed the plugin, no account | Install `temenara-starter` from the directory | All 37 starter skills and the 2 guest agents (`send-gate-reviewer`, `privacy-reviewer`) using the practice profile kept in their own Claude Project or Notion. Public MCP tools only: bodies directory (official URLs), plan info. |
| 02 Starter | Registered, free | Sign in to the Temenara connector (OAuth) | Everything in 01, plus the 3 core agents' briefs (`setup-researcher`, `weekly-brief-writer`, `notion-librarian`), versioned reference data (tax dates, ICO tiers, bank holidays), and one professional body's public legal sources fetched and kept. Nothing about the practice or its clients is stored by Temenara; the profile, reminders and CPD log stay in the user's own Claude Project, Notion or calendar. |
| 03 Practice | Paid (Paddle) | Upgrade on the site or app, then refresh the connector | Everything in 02, plus `temenara-practice` skills and all 15 agents, full MCP tool set, all legal bodies, drift watching, MTD and tax tools, reconciliation, compliance audits, scheduled routines, dashboards, and the web app when it ships. |

Upgrade path is deliberately obvious, never nagging. Each starter skill that has a Practice sibling ends with one plain line: "Practice plan adds <thing>. `/temenara-starter:plan` shows what you have." No countdowns, no locked-feature clutter in the tool list (see `architecture.md` section 5).

Principles
1. **Free must stand alone.** A sole practitioner who never pays still gets a better week: waiting list, diary, comms, referrals, CPD hours and a Monday brief.
2. **Safety is never paid.** Risk language stop, the send guard, privacy check and contact standards are free. Charging for safeguarding or data-protection behaviour is wrong.
3. **Paid = time saved on hard, recurring, high-stakes work.** Tax, month end, legal currency, audits.
4. **Nothing about clients or the practice is stored by Temenara at any rung.** Client references are IDs (IND-000, CPL-000-A/B) and initials inside the user's own tools. Optional connections to the user's own Notion, accounting, cloud storage or database run under their account, and Temenara holds no tokens. See `billing-architecture.md` section 9.

## 2. Skills: all 51 assigned

S = starter, P = practice, R = retire. KiB are measured bytes (excluding `.DS_Store`). Reason column is the value argument.

| Skill | Plan | Why |
|---|---|---|
| setup, practice-setup, practice-profile | S | Front door. Setup family design: `setup-family.md` |
| practice-hub, practice-help | S | Routing and discovery |
| practice-guardrails, risk-language-stop, privacy-check, contact-standards | S | Safety is free |
| practice-voice | S | Tone for client words |
| waiting-list, waitlist-review, match-slot | S | Core daily value. Manual matching free; the matcher agent is paid |
| open-slots, consultation-options, capacity-planner | S | Diary reads. Long-window scanning is paid (capacity-scanner agent) |
| new-client, client-lifecycle, ending-client | S | Walk-throughs with approval at each step |
| client-comms, email-client, client-resources, resources | S | Largest single value for solo practitioners (email-client is 91 KiB) |
| referral-draft, referrals-out | S | Referral wording and trusted network |
| find, practice-search, knowledge-base, notion-brain | S | Search and the master record |
| monday-brief, friday-wrapup, weekly-rhythm | S | Counts and aggregates only |
| cpd-check, renewals, policy-check | S | Hours, dates, review dates. Deep compliance is paid |
| month-summary | S | Cash-basis money summary. The taster for finance |
| systems-check | S | Quick read-only health check |
| monthly-invoicing | P | Drafts invoices from the session calendar; money admin |
| month-end-close, finance-summaries, contacts-audit | P | Reconciliation, month end, accounting hygiene |
| tax-mtd-self-assessment, mtd-check, year-end-pack | P | Tax and Making Tax Digital |
| ethics-and-compliance, renewals-compliance | P | Full ethics framework, complaints, accreditation, ICO fee |
| sops-and-runbooks, automations, systems-health | P | Routines and operations |
| website-domain-email | P | Website, DNS, deliverability |
| plugin-upkeep | R | Maintainer skill, not a user feature. Fold into docs and `dev-tools/` |

Counts: S 37, P 13, R 1 = 51. Measured: starter skills 266 KiB, practice skills 91 KiB, retire 5.8 KiB.

Observed duplicates to settle in the restructure ticket (no behaviour change, only merge routing): `find` and `practice-search`, `client-resources` and `resources`, `month-summary` and `finance-summaries`, `renewals` and `renewals-compliance` (stub plus full). Keep both names as thin pointers if links depend on them.

## 3. Agents: all 15 assigned, three tiers (Dan, 15 Dec 2026)

Dan's rule: a guest (plugin installed, no sign-in) gets 1 to 2 core agents; a free signed-in user gets the core agents and skills; the paid plan gets all agents.

**How "free signed in" can unlock agents.** A plugin cannot be gated by sign-in: its files are the same for everyone, and an MCP server cannot push agents or skills into a plugin (`architecture.md` section 1). The only real lever is what the server returns. So:
- **Guest agents (2)** carry their full instructions in the plugin file. They need no server and no account. They are safety agents, so they stay free.
- **Core agents (3) and Practice agents (10)** ship as thin shells in the plugin: name, "Use when" description, and one rule: "Call `temenara_agent_brief` with this agent's id, follow the brief it returns, and if it returns `plan_required`, say in one sentence what a free sign-in or the Practice plan adds." The working brief (checklists, steps, wording) is served by the MCP only to the plan that owns it. A guest who invokes a core agent gets the sign-in explanation; a Starter user who invokes a Practice agent gets the upgrade explanation.
- Skills stay in the plugin as text, because a text file cannot be withheld. What a signed-in or paid user gets on top of the skills is server-side: briefs, reference data, legal documents, compute tools. Claude Chat ignores agents, so every gated agent has a skill twin that calls the same `temenara_agent_brief` tool and works on all three surfaces.
- This also answers the copying risk in section 9: the valuable text sits behind the server, not in an Apache-2.0 file.

| Agent | Tier | Why |
|---|---|---|
| send-gate-reviewer | Guest | Reviews a prepared email before sending. Safety is free |
| privacy-reviewer | Guest | Checks a draft or file for client-identifying content. Safety is free |
| setup-researcher | Core (signed in) | Helps the setup interview find the user's bodies and sources |
| weekly-brief-writer | Core (signed in) | Monday and Friday briefs from counts the user supplies. The daily habit that earns the upgrade |
| notion-librarian | Core (signed in) | Notion health. Connects to the user's own Notion |
| policy-drift-watcher | Practice | Backed by MCP legal diffs |
| waitlist-matcher | Practice | Pro-only per Dan |
| renewals-watcher | Practice | Pro-only per Dan. MCP renewals scan |
| capacity-scanner | Practice | Pro-only per Dan |
| books-reconciler | Practice | Pro-only per Dan. MCP matching |
| compliance-auditor | Practice | Pro-only per Dan |
| month-end-preparer | Practice | Pro-only per Dan |
| contacts-auditor | Practice | Notion, accounting and calendar agreement |
| consistency-checker | Practice | Website against practice facts |
| website-checker | Practice | DNS and deliverability |

Counts: Guest 2, Starter 5 (2 + 3), Practice 15. Dan's earlier three-agent exception (SP-03) is replaced by these tiers (decision B-11, below). The same tiers drive the MCP: `temenara_agent_brief` returns a brief only when `can(plan, "mcp.agent_brief.<agent-id>")`, and the tool list stays the same for everyone, so a guest never sees a different list from a signed-in user.

Alternative considered, not recommended: ship full agent text for core agents in the plugin so everyone has them. Simpler, but then "free signed in" unlocks nothing for agents and Dan's tier split is cosmetic.

## 4. Configs, references and new Phase 3 items

| Item | Plan | Reason |
|---|---|---|
| `config/risk-terms.json`, `protected-paths.json`, `contact-standard.json`, `session-rules.md`, `settings.json` | S | Safety and shape of the profile |
| `config/connector-routing.json`, `tool-policy.json` | S (trimmed) | Connector guidance. Size cuts from `size-budget.md` still apply |
| Setup interview, project recommendation (13.2, 13.4) | S | Front door |
| `legal-sources` registry of official URLs (D-12) | S | Directory only. Free |
| Legal fetch, versioning, diffs, drift watching (13.1) | P | One body fetched free on a registered account; all bodies and diffs paid |
| `prompt-builder`, `suggest-tools`, `tools-help` (13.3 text route) | S | Feature people asked for |
| `practice-tools` dashboard, `design-references`, `design-agent`, `design` command | P | Dashboards are a paid feature |
| New `plan` skill and `upgrade` skill | S | Show plan, explain Practice, link to checkout. Never claims enforcement |

## 5. Highest-value routines (what Practice customers will feel)

Ranked by time saved per month for a solo practitioner, from the skill inventory and Dan's feature list:

1. Month end and reconciliation (month-end-preparer, books-reconciler, month-end-close).
2. MTD quarterly update and year-end pack (tax-mtd-self-assessment, mtd-check, year-end-pack), with a server-held MTD calendar and cumulative checks.
3. Legal currency: legal sources, policy drift watcher, compliance auditor. Highest anxiety, lowest enjoyment, strongest reason to pay.
4. Renewals and CPD ledger across bodies (renewals-watcher, ICO fee, supervision log).
5. Monthly invoicing drafts.
6. Waiting list matching and capacity scanning.
7. Scheduled routines (automations) and the Practice Tools dashboard.

Starter deliberately includes cheap versions of 4 and 6 (lists and manual matching) so users meet the value before the paid version removes the manual work.

## 6. Packaging and size

| Package | Skills | Agents | Config | Docs | Estimate |
|---|---|---|---|---|---|
| temenara-starter | 37, 266 KiB | 3, 11.5 KiB | about 40 KiB | README, LICENSE, SECURITY about 25 KiB | about 345 KiB |
| temenara-practice | 13, 91 KiB | 12, 47 KiB | about 8 KiB | README, LICENSE about 22 KiB | about 170 KiB |
| New Phase 3 text | setup and prompt-builder family to starter (about 28 KiB); legal-fetch skill (about 26 KiB) and design family (about 32 KiB) to practice | | | | starter about 375, practice about 230 |

Both stay well under 500 KiB, so the size-budget cuts become optional hygiene rather than a gate. Each folder is submitted separately and carries its own LICENSE and README (blocking rules in `plugin-rules.md`). Practice cannot read starter files, so it calls starter skills by name (`practice-profile`, `practice-guardrails`) and says "install temenara-starter" when they are missing. Whether the manifest supports a declared dependency is unverified: build ticket S0.3 checks it.

## 7. Pricing (APPROVED by Dan, 15 Dec 2026)

Market evidence, checked 15 Dec 2026 (public pricing pages, may change):
- Jane App UK: £29, £44 and £55 a month for one practitioner (Balance limited to 20 appointments a month). Source: trybloom.co.uk and evagrow.ai summaries of jane.app UK pricing.
- Private Practice Software (UK): from £16.80 a month. Source: privatepracticesoftware.co.uk.
- Cliniko: from about US$45 a month. Source: getapp.co.uk.
- SimplePractice (US): US$49 to $99 a month. Source: simplepractice.com/pricing.
- These are full booking and notes systems. Temenara is a Claude add-on and does not replace them, so it should price below the cheapest of them. The practitioner also pays for Claude.

| Plan | Price | Notes |
|---|---|---|
| Starter | £0 | Registered free account |
| Practice monthly | **£14 a month** | Including VAT if registered |
| Practice annual | **£140 a year** | Two months free |
| Founding rate | £9 a month for life, first 100 practices | Funds early feedback; cap stated publicly |
| Trial | 14 days of Practice, no card | Falls back to Starter, nothing deleted |
| Trainee discount | 50% with proof of training place | BACP and UKCP trainees are a large, loyal group. Manual proof, applied by the server as a Paddle discount |
| Later: Practice Plus | about £24 a month | Second practitioner or admin seat, group practice. Not v1 |

Paddle mapping, trial design, per-price payout estimates and the founding cap are in `billing-architecture.md` sections 4 and 7. Paddle is merchant of record, so it collects and remits VAT; its published fee is 5% + 50p per transaction, which takes about £1.20 from a £14 payment (estimate, see that section).

Why £14: less than half of Jane's cheapest plan, about the price of one reasonable hourly slot, and one avoided accountant hour a quarter repays it. Rough unit economics (estimate, not measured): Workers Paid base is US$5 a month plus usage and the MCP is stateless, so fixed cost is low and break-even is in the tens of paying practices, not hundreds. Re-check once the bill exists.

Fair-upgrade rules: annual refund within 30 days; downgrade keeps all data readable for 30 days with export; price lock for founders; no per-seat surprises.

## 8. Decisions for Dan (all with a default)

| ID | Decision | Recommendation | Default if no answer |
|---|---|---|---|
| SP-01 | Plugin names `temenara-starter`, `temenara-practice`; repo and marketplace stay `temenara` | Accept | Proceed |
| SP-02 | Pricing in section 7 | **Approved by Dan, 15 Dec 2026.** Review after 10 paying users | Prices live in `packages/billing` plan config; Paddle ids come from environment config |
| SP-03 | Agent tiers: Guest 2, signed-in free 5, paid 15 (Dan's own wording, 15 Dec 2026) | **Approved in principle.** List in section 3 is a proposal; mechanism is B-11 | Tiers as in section 3 |
| SP-04 | Licences: plugins Apache-2.0 (as now), MCP server and app proprietary | Accept | Same |
| SP-05 | Temenara stores no client or practice data (Dan, 15 Dec 2026). Account and billing data make DUSK a controller now: privacy notice, ICO fee check, sub-processor list (Cloudflare, Paddle, WorkOS). A DPA and DPIA are needed before any client-identifying data is ever stored | Accept | Store nothing; solicitor and ICO check before taking money |
| SP-06 | Residency wording: "stored in the EU jurisdiction on Cloudflare, processed at the edge". D1 and R2 have an EU jurisdiction, not UK-only | Accept honest wording | Use it |
| SP-07 | Spend: Workers Paid already, Paddle fees (5% + 50p per transaction), identity provider, domain, solicitor, Cloudflare AI Search (billing began 1 Dec 2026) | Approve in principle | No spend until a ticket names it |
| SP-08 | Plan name "Practice" (Dan wrote "pro"). Brand positioning is Dan's | "Practice" matches the plugin | Practice |
| SP-09 | 14-day no-card trial | Accept | Accept |
| SP-10 | Identity provider for site, app and MCP: WorkOS AuthKit, also the OAuth server for the MCP | WorkOS | WorkOS |
| B-11 | Agent tiers delivered as thin shells plus server-served briefs (section 3), with guest agents in full text | Accept | Shells plus briefs |

## 9. Risks

- Practice plugin text is copyable (Apache-2.0). Mitigation: value is in server data and compute, the app and the registry, not in prompts.
- A directory reviewer may query a plugin that points at an OAuth MCP server. Mitigation: both plugins work with no account, and the first spike runs the portal Validate button on a plugin that includes the MCP declaration (`architecture.md` section 7).
- Free tier too generous: watch conversion; Starter's cap is on server-held features (one legal body, no drift diffs, no MTD tools), not on safety or daily admin.
