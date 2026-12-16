# API and data: MCP tools, REST surface, schema, entitlements

Status: design for build tickets. Author: split-architecture thread (Opus). Date: 15 Dec 2026.
Read with `architecture.md` (why), `billing-architecture.md` (Paddle, WorkOS, stored-data stance, D1 billing schema) and `product-ladder.md` (who gets what).
**Updated 15 Dec 2026:** Temenara stores no client or practice data, billing is Paddle, and WorkOS AuthKit is the OAuth server. Tools and tables that stored practice data are removed below. Names are proposals; the build ticket may rename if it records the change.

## 0. Rules for every tool and endpoint

1. **IDs and initials only, and nothing kept.** No client names, contact details, notes or health content in any request or response, and the server stores none of what it is sent (`billing-architecture.md` section 9). Compute tools are stateless. Input schemas reject unknown fields and any field named like `name`, `email_client`, `notes`. A tool that needs a person uses `client_id` (`IND-000`, `CPL-000-A`).
2. Tool names are `temenara_<area>_<verb>`, snake case, under 64 characters. Descriptions **describe** what the tool returns or does and what it does not do (for example "Returns the official ethics URLs for one body. Does not fetch or summarise them."). They never tell Claude how to behave or what to call next, because the directory rejects instructing descriptions (`plugin-completion.md` R23). The scaffold's "Use when" openings are rewritten in milestone X6. Every tool also has a `title`.
3. Every tool declares annotations: `readOnlyHint: true` on reads and `destructiveHint: true` on any tool that modifies state, which the directory requires (`plugin-completion.md` R23). Read tools and write tools are separate tools, never one tool that does both. Nothing is hard-deleted (archive, void), but a state-changing tool still carries `destructiveHint: true`. `idempotentHint` where true. The map of tool to hints lives in source control (`services/mcp/src/hints.ts`, milestone X6) with a test that fails on a missing hint.
4. Inputs validated with Zod, outputs typed, errors as structured results (`plan_required`, `not_found`, `invalid_input`, `rate_limited`), never stack traces.
5. Every tool checks entitlement on every call, not only at listing time.
6. Write tools take an `idempotency_key`. Reads paginate with a cursor.
7. No tool sends email, messages or invoices. Sending stays in the user's own connectors behind the send guard.

## 1. MCP tool catalogue by plan

Plan column: **G** guest or no token, **S** starter, **P** practice. A plan includes the ones above it.

| Tool | Plan | What it does | Backing |
|---|---|---|---|
| `temenara_agent_brief` | G (brief returned by plan) | Returns an agent's operating brief if the caller's plan owns it, else `plan_required` with one sentence on what a free sign-in or Practice adds. Guest agents are not served here; they carry their text in the plugin (`product-ladder.md` section 3) | static Markdown bundled in `services/mcp` |
| `temenara_plan_status` | G | Returns plan, trial end, upgrade URL, what is unlocked, how to refresh | entitlements |
| `temenara_directory_bodies` | G | Lists professional bodies by country with official site URLs (the D-12 registry) | registry in D1, static JSON in R2 |
| `temenara_directory_sources` | G | Official policy, ethics, complaints URLs for one body, with source and check dates | registry |
| `temenara_reference_get` | S | Versioned reference data: UK tax year dates and thresholds, MTD calendar, ICO fee tiers, bank holidays, with source URL and date | reference tables |
| `temenara_legal_doc_get` | S | Returns one stored document for the **one** body the account has chosen, with source URL, fetched date, re-check date | R2 + D1 |
| `temenara_legal_fetch_run` | P | Fetches official pages for chosen bodies, converts to Markdown, stores with hash, source, dates. Marks failures "not retrieved, fetch manually" | Queue + R2 |
| `temenara_legal_doc_search` | P | Semantic search across stored legal documents with citations to source and date | AI Search |
| `temenara_legal_diff` | P | Compares two versions of a document, returns changed clauses | R2 |
| `temenara_policy_drift_check` | P | Compares the practice's active policies (supplied as text or IDs) with current legal documents; returns gaps for the practitioner to judge | AI Search + diff |
| `temenara_compliance_audit_run` | P | Read-only sweep against a stored checklist per body; returns findings, not advice | D1 + R2 |
| `temenara_mtd_calendar` | P | Next quarterly update dates, deadlines, and what is due | reference |
| `temenara_mtd_check` | P | Takes cumulative aggregate figures per quarter, returns arithmetic and consistency checks and flags | pure compute |
| `temenara_year_end_pack_build` | P | Takes aggregate year figures per trade, returns the pack structure and gaps | pure compute |
| `temenara_reconcile_match` | P | Takes transaction lines (amount, date, reference stripped of names) and open invoice IDs, returns match suggestions with confidence | pure compute |
| `temenara_cpd_ledger_report` | P | Takes the caller's CPD entries (date, hours, type, body) and returns totals against each body's requirement with source. Stateless | reference |
| `temenara_waitlist_score` | P | Scores waiting list entries (by ID) against a slot description; returns ranked IDs | pure compute |
| `temenara_capacity_scan` | P | Counts free time over a long window from supplied slot data | pure compute |
| `temenara_renewals_scan` | P | Takes the caller's renewal dates and returns what is due in a window, with each body's rules. Stateless | reference |
| `temenara_dashboard_manifest` | P | Returns the manifest library JSON for the Practice Tools dashboard | static + D1 |
| `temenara_app_link` | P | Returns a signed link to the matching page in the web app | none |

Counts: guest 4, starter 2 more (6 visible), practice 15 more (21 visible), plus `temenara_playbook_get` per D-SK1 (22 visible on Practice). Removed on 15 Dec 2026 because Temenara stores no practice data: `temenara_profile_get`, `temenara_profile_put`, `temenara_reminders_set`, `temenara_reminders_list`, `temenara_cpd_ledger_add`, `temenara_invoice_status_list`. Reminders and logs live in the user's own Claude Project, Notion or calendar.

**Skills over MCP (added 16 Dec 2026, decision D-SK1 in `architecture.md` section 12).** `services/mcp` declares `resources` and `io.modelcontextprotocol/skills` in `server/discover` and answers `skills/list`, `skills/get` and `resources/read` for the served playbooks. Rules: names are lower case with single hyphens and match the last folder of the URI; every file is listed once with `sha256:` digest and byte size; `resultType: "complete"`, an integer `ttlMs` and `cacheScope: "private"` on every result (listings differ by plan); no `"dynamic"` resources; no `allowed-tools`, `!` or `@` in the text. Entitlement is re-checked on `skills/get` and `resources/read`, not only on list. A served skill has a twin: **`temenara_playbook_get`** (Starter or Practice by playbook; read-only; input `playbook_id`; returns the same Markdown and its digest, or `plan_required`), so surfaces that cannot load skills still work. Playbook ids, plan and capability keys (`mcp.playbook.<id>`) live in the entitlement matrix like every other capability. Agents are not served as skills; `temenara_agent_brief` keeps returning briefs.

MCP prompts (slash-like workflows, Claude Code first, others [U]): `temenara_month_end`, `temenara_mtd_quarter`, `temenara_legal_refresh`, `temenara_weekly_brief`. Each is a short instruction that names the tools and the plugin skill to use. They carry no secret logic.

MCP resources (reference text, versioned): `temenara://reference/uk-tax-dates`, `temenara://reference/mtd-calendar`, `temenara://legal/<body>/<doc>`. Resources for a body the account has not unlocked return `plan_required`.

Rate limits (per account, per minute, proposal): public 30, starter 60, practice 120; fetch runs one per body per day. Return `rate_limited` with retry seconds.

## 2. REST API (app and site; not for Claude)

Billing and account routes live at `https://temenara.dusklabs.app/api/*` exactly as named in `billing-build-plan.md`; `/api/entitlements` carries `version: 1` in its body. Any later broad REST surface would use `/api/v1`. JSON, `application/problem+json` errors, cursor pagination (`?cursor=&limit=`), `Idempotency-Key` header on every POST, ETag on profile reads. Auth: WorkOS session cookie for the app; bearer token for the same OAuth tokens the MCP uses where a client needs it. Versioned in the path; breaking changes only in a new version.

| Area | Endpoints |
|---|---|
| Account | `GET /me`, `PATCH /me`, `DELETE /me` (request erasure, 30-day hold) |
| Plan and billing | `GET /api/entitlements` (Bearer WorkOS token, D1 only), `POST /api/checkout/transaction` (server creates the Paddle transaction), `POST /api/billing/portal` (Paddle customer portal link), `POST /api/trial/start` |
| Legal | `GET /bodies`, `GET /legal/documents`, `GET /legal/documents/{id}`, `POST /legal/fetch`, `GET /legal/diffs` |
| Clients | Not planned. Temenara stores no client data (`billing-architecture.md` section 9). Any future client view reads the user's own connected tools |
| Compliance | `GET /compliance/findings`, `POST /compliance/audits` |
| Webhooks | `POST /api/webhook` (Paddle signature verified on the raw body, no auth cookie) |
| OAuth | Served by WorkOS AuthKit. `services/mcp` serves only `/.well-known/oauth-protected-resource` |

Delete semantics: "nothing is deleted in this practice" holds. Records are archived or voided. Account erasure is the only hard delete, runs after a 30-day hold, and produces an export first.

## 3. Entitlement model

```
plan:        guest | starter | practice_trial | practice | practice_past_due | practice_cancelled
capability:  string key, e.g. mcp.legal.fetch, mcp.mtd.check, mcp.reconcile, app.clients
matrix:      plan -> set<capability>     (single module, `@temenara/billing/entitlements`)
limits:      plan -> { legal_bodies: 1 | N, reminders: 25 | unlimited, fetches_per_day, rate_per_minute }
can(plan, capability) -> boolean
effectivePlan(subscription, now) -> plan
```

`effectivePlan` rules, tested table-first:
- Active subscription: `practice`. Trial within 14 days: `practice_trial`.
- `past_due`: `practice_past_due` for 7 days (Paddle retries the payment), same rights, banner message. Then `starter`.
- Cancelled: rights until `current_period_end`, then `practice_cancelled` (read-only access to own data and export for 30 days), then `starter`.
- Refund or dispute lost: immediate `starter`, data retained 30 days.
- No account: `guest`.

The token carries `account_id` and last known `plan`. The Worker re-reads `entitlements` from D1 with a 60-second in-memory cache and uses the fresher value. A downgrade therefore takes effect within a minute without waiting for token expiry.

Limits at Starter: one legal body stored, reference reads, three core agent briefs. Limits are on server-held features only, never on safety skills.

## 4. Database outline: control DB (D1)

**Rewritten 15 Dec 2026.** Account, billing and entitlement tables (`users`, `customers`, `subscriptions`, `transactions`, `entitlements`, `webhook_events`, `trials`, `discount_grants`) are specified in `billing-architecture.md` section 10 and built by tickets M2a and M4a. They replace `accounts`, `practices`, `subscriptions`, `entitlements`, `stripe_events`, `profiles`, `reminders` and `cpd_entries` from the first draft.

Names and types below are a first cut for the MCP-owned public data. Migrations are numbered, forward-only, each with a rollback note, owned by `packages/db`. All timestamps UTC ISO text. IDs ULID text.

| Table | Key columns | Notes |
|---|---|---|
| `bodies` | id, country, name, short_name, kind (accrediting, regulator, tax), site_url | The D-12 registry |
| `body_sources` | id, body_id, kind (ethics, conduct, complaints, compliance), url, last_checked, status | Official URLs only |
| `legal_documents` | id, body_source_id, version, r2_key, content_hash, fetched_at, recheck_at, status (retrieved or not_retrieved) | Public content in R2 |
| `legal_diffs` | id, document_id, from_version, to_version, summary_r2_key, created_at | |
| `account_bodies` | user_id, body_id, chosen_at | Starter limit of one body enforced here. A preference, no client data |
| `reference_sets` | key, version, json, source_url, checked_on | Tax dates, MTD, ICO tiers |
| `audit_log` | id, user_id, actor, action, target, at, request_id | Append only. No content |
| `usage_counters` | user_id, day, tool, calls | Aggregates for limits and pricing review |

Indexes: `legal_documents(body_source_id, version desc)`, `audit_log(user_id, at)`, `account_bodies(user_id)`.

## 5. Tenant DB outline: removed

Removed 15 Dec 2026. Dan's decision: Temenara stores no client data, so there is no per-practice database, no client roster tables, no envelope encryption. User data lives in the user's own tools through connectors they authorise. If paying users later justify storing data, a region-aware design starts again from `billing-architecture.md` section 9.

## 6. Test strategy (uses `/mattpocock-skills:tdd`, which supersedes superpowers TDD where they overlap)

- **Vertical slices, tests first at the public interface.** Slice 1: `can()` and `effectivePlan()` as pure functions, table-driven (plan x capability, plan x date). No mocks.
- Slice 2: tool visibility and call checks as an integration test over the real handler with fake tokens, asserting the full plan x tool matrix is generated from `packages/entitlements`, not hand-written twice.
- Slice 3: Paddle webhook handler (`billing-build-plan.md` M4a) with recorded event fixtures, including bad and stale signatures, duplicate delivery, out-of-order events, orphans and refunds. Asserts one entitlement write per event id.
- Slice 4: privacy contract test: every tool input schema rejects extra fields and every tool output is scanned for the forbidden field names.
- Tooling: Vitest with the Workers pool for Cloudflare runtime tests (to confirm in S1), Playwright for site and app smoke. Plugin text keeps the Python validator in `dev-tools/`, now run per plugin folder.
- Gate: nothing ships without the matrix test, the webhook idempotency test and the privacy contract test green.
