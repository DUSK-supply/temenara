# API and data: MCP tools, REST surface, schema, entitlements

Status: design for build tickets. Author: split-architecture thread (Opus). Date: 15 Dec 2026.
Read with `architecture.md` (why) and `product-ladder.md` (who gets what). Names are proposals; the build ticket may rename if it records the change.

## 0. Rules for every tool and endpoint

1. **IDs and initials only.** No client names, contact details, notes or health content in any request or response (`architecture.md` section 8). Input schemas reject unknown fields and any field named like `name`, `email_client`, `notes`. A tool that needs a person uses `client_id` (`IND-000`, `CPL-000-A`).
2. Tool names are `temenara_<area>_<verb>`, snake case, under 64 characters. Descriptions start "Use when" and say what the tool does not do.
3. Every tool declares annotations: `readOnlyHint` true for reads, `destructiveHint` false everywhere (nothing is deleted; archive, void), `idempotentHint` where true.
4. Inputs validated with Zod, outputs typed, errors as structured results (`plan_required`, `not_found`, `invalid_input`, `rate_limited`), never stack traces.
5. Every tool checks entitlement on every call, not only at listing time.
6. Write tools take an `idempotency_key`. Reads paginate with a cursor.
7. No tool sends email, messages or invoices. Sending stays in the user's own connectors behind the send guard.

## 1. MCP tool catalogue by plan

Plan column: **G** guest or no token, **S** starter, **P** practice. A plan includes the ones above it.

| Tool | Plan | What it does | Backing |
|---|---|---|---|
| `temenara_plan_status` | G | Returns plan, trial end, upgrade URL, what is unlocked, how to refresh | entitlements |
| `temenara_directory_bodies` | G | Lists professional bodies by country with official site URLs (the D-12 registry) | registry in D1, static JSON in R2 |
| `temenara_directory_sources` | G | Official policy, ethics, complaints URLs for one body, with source and check dates | registry |
| `temenara_reference_get` | S | Versioned reference data: UK tax year dates and thresholds, MTD calendar, ICO fee tiers, bank holidays, with source URL and date | reference tables |
| `temenara_profile_get` | S | Reads the saved practice profile (fees, rooms, hours, bodies, settings) | D1 `profiles` |
| `temenara_profile_put` | S | Saves a profile version; schema checked; refuses fields that look like client data | D1 |
| `temenara_reminders_set` | S | Creates a dated reminder (renewal, CPD, ICO fee, policy review). Date and label only | D1 + Cron |
| `temenara_reminders_list` | S | Lists reminders and what is overdue | D1 |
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
| `temenara_cpd_ledger_add` | P | Adds a CPD or supervision entry (date, hours, type, body) | D1 |
| `temenara_cpd_ledger_report` | P | Totals against each body's requirement with source | D1 + reference |
| `temenara_waitlist_score` | P | Scores waiting list entries (by ID) against a slot description; returns ranked IDs | pure compute |
| `temenara_capacity_scan` | P | Counts free time over a long window from supplied slot data | pure compute |
| `temenara_renewals_scan` | P | Lists renewals and compliance dates across bodies in a window | D1 + reference |
| `temenara_dashboard_manifest` | P | Returns the manifest library JSON for the Practice Tools dashboard | static + D1 |
| `temenara_invoice_status_list` | P (app phase) | Invoice and payment status by client ID, from the app | tenant D1 |
| `temenara_app_link` | P | Returns a signed link to the matching page in the web app | none |

Counts: guest 3, starter 6 more, practice 15 more at launch of the server, two more in the app phase. About 25 tools is acceptable; practice sees all, starter about 9.

MCP prompts (slash-like workflows, Claude Code first, others [U]): `temenara_month_end`, `temenara_mtd_quarter`, `temenara_legal_refresh`, `temenara_weekly_brief`. Each is a short instruction that names the tools and the plugin skill to use. They carry no secret logic.

MCP resources (reference text, versioned): `temenara://reference/uk-tax-dates`, `temenara://reference/mtd-calendar`, `temenara://legal/<body>/<doc>`. Resources for a body the account has not unlocked return `plan_required`.

Rate limits (per account, per minute, proposal): public 30, starter 60, practice 120; fetch runs one per body per day. Return `rate_limited` with retry seconds.

## 2. REST API (app and site; not for Claude)

Base `https://temenara.dusklabs.app/api/v1`. JSON, `application/problem+json` errors, cursor pagination (`?cursor=&limit=`), `Idempotency-Key` header on every POST, ETag on profile reads. Auth: WorkOS session cookie for the app; bearer token for the same OAuth tokens the MCP uses where a client needs it. Versioned in the path; breaking changes only in a new version.

| Area | Endpoints |
|---|---|
| Account | `GET /me`, `PATCH /me`, `DELETE /me` (request erasure, 30-day hold) |
| Plan | `GET /plan`, `POST /billing/checkout` (returns Stripe URL), `POST /billing/portal` |
| Profile | `GET /profile`, `PUT /profile` (versioned), `GET /profile/versions` |
| Legal | `GET /bodies`, `GET /legal/documents`, `GET /legal/documents/{id}`, `POST /legal/fetch`, `GET /legal/diffs` |
| Reminders and CPD | `GET/POST /reminders`, `GET/POST /cpd`, `GET /cpd/report` |
| Clients (app phase) | `GET/POST /clients`, `GET/PATCH /clients/{id}`, `POST /clients/{id}/archive`; never DELETE |
| Waiting list, invoices, payments | `GET/POST /waitlist`, `GET /invoices`, `GET /payments` (status only) |
| Compliance | `GET /compliance/findings`, `POST /compliance/audits` |
| Webhooks | `POST /webhooks/stripe` (signature verified, no auth cookie) |
| OAuth | `/.well-known/oauth-authorization-server`, `/.well-known/oauth-protected-resource`, `/authorize`, `/oauth/token`, `/oauth/register` |

Delete semantics: "nothing is deleted in this practice" holds. Records are archived or voided. Account erasure is the only hard delete, runs after a 30-day hold, and produces an export first.

## 3. Entitlement model

```
plan:        guest | starter | practice_trial | practice | practice_past_due | practice_cancelled
capability:  string key, e.g. mcp.legal.fetch, mcp.mtd.check, mcp.reconcile, app.clients
matrix:      plan -> set<capability>     (single file in packages/entitlements)
limits:      plan -> { legal_bodies: 1 | N, reminders: 25 | unlimited, fetches_per_day, rate_per_minute }
can(plan, capability) -> boolean
effectivePlan(subscription, now) -> plan
```

`effectivePlan` rules, tested table-first:
- Active subscription: `practice`. Trial within 14 days: `practice_trial`.
- `past_due`: `practice_past_due` for 7 days (Stripe retries), same rights, banner message. Then `starter`.
- Cancelled: rights until `current_period_end`, then `practice_cancelled` (read-only access to own data and export for 30 days), then `starter`.
- Refund or dispute lost: immediate `starter`, data retained 30 days.
- No account: `guest`.

The token carries `account_id` and last known `plan`. The Worker re-reads `entitlements` from D1 with a 60-second in-memory cache and uses the fresher value. A downgrade therefore takes effect within a minute without waiting for token expiry.

Limits at Starter: one legal body stored, 25 reminders, reference reads, profile sync. Limits are on server-held features only, never on safety skills.

## 4. Database outline: control DB (D1)

Names and types are a first cut. Migrations numbered, forward-only, each with a rollback note. Indexes named. All timestamps UTC ISO text. IDs ULID text.

| Table | Key columns | Notes |
|---|---|---|
| `accounts` | id, workos_user_id (unique), email, created_at, status, erasure_requested_at | One per person |
| `practices` | id, account_id, name, country, tenant_db_id (null until app), created_at | A practice (later several per account for Plus) |
| `subscriptions` | id, account_id, stripe_customer_id, stripe_subscription_id (unique), status, price_key, current_period_end, trial_end, cancel_at_period_end | Mirrors Stripe |
| `entitlements` | account_id (pk), plan, valid_until, grace_until, source_event_id, updated_at | Written only by the entitlement writer |
| `stripe_events` | id (Stripe event id, pk), type, received_at, processed_at, status, payload_hash | Idempotency. Insert first, then process. No card data |
| `profiles` | practice_id, version, json (encrypted), schema_version, created_at | Append-only versions, latest wins |
| `bodies` | id, country, name, short_name, kind (accrediting, regulator, tax), site_url | The D-12 registry |
| `body_sources` | id, body_id, kind (ethics, conduct, complaints, compliance), url, last_checked, status | Official URLs only |
| `legal_documents` | id, body_source_id, version, r2_key, content_hash, fetched_at, recheck_at, status (retrieved or not_retrieved) | Content in R2 |
| `legal_diffs` | id, document_id, from_version, to_version, summary_r2_key, created_at | |
| `account_bodies` | practice_id, body_id, chosen_at | Starter limit enforced here |
| `reminders` | id, practice_id, kind, label, due_on, state, last_sent_at | Dates and labels only, no client data |
| `cpd_entries` | id, practice_id, on_date, hours, kind, body_id, note_code | `note_code` is a short code, never free text about clients |
| `reference_sets` | key, version, json, source_url, checked_on | Tax dates, MTD, ICO tiers |
| `audit_log` | id, account_id, actor, action, target, at, request_id | Append only. No content |
| `usage_counters` | account_id, day, tool, calls | Aggregates for limits and pricing review |

Indexes: `accounts(workos_user_id)`, `subscriptions(stripe_subscription_id)`, `entitlements(account_id)`, `legal_documents(body_source_id, version desc)`, `reminders(practice_id, due_on)`, `audit_log(account_id, at)`.

## 5. Tenant DB outline (app phase, D1 per practice, EU jurisdiction)

Created at registration. Sensitive fields are envelope-encrypted before insert and listed as `enc`.

| Table | Key columns |
|---|---|
| `clients` | id (`IND-000`, `CPL-000-A/B`), initials, status (enquiry, waiting, active, break, ended, archived), enc_contact, created_at, archived_at |
| `waitlist` | id, client_id, since, preferences (codes), state |
| `sessions` | id, client_id, on_date, fee_code, status |
| `invoices` | id, client_id, period, amount_pence, status (draft, sent, paid, void), issued_at |
| `payments` | id, invoice_id, amount_pence, on_date, method_code |
| `referrals` | id, client_id, direction, party_code, on_date, enc_note |
| `contracts_consents` | id, client_id, kind, signed_on, document_ref (R2 key) |
| `supervision_log` | id, on_date, hours, supervisor_code |
| `compliance_findings` | id, audit_run, severity, body_source_id, status |

Rules: no hard delete; archive columns; `updated_at` on all; foreign keys on; migrations through the same numbered scheme; a nightly export job to R2 per practice, encrypted, 30-day retention.

## 6. Test strategy (uses `/mattpocock-skills:tdd`, which supersedes superpowers TDD where they overlap)

- **Vertical slices, tests first at the public interface.** Slice 1: `can()` and `effectivePlan()` as pure functions, table-driven (plan x capability, plan x date). No mocks.
- Slice 2: tool visibility and call checks as an integration test over the real handler with fake tokens, asserting the full plan x tool matrix is generated from `packages/entitlements`, not hand-written twice.
- Slice 3: Stripe webhook handler with recorded event fixtures, including duplicate delivery, out-of-order events, and refund. Asserts one entitlement write per event id.
- Slice 4: privacy contract test: every tool input schema rejects extra fields and every tool output is scanned for the forbidden field names.
- Tooling: Vitest with the Workers pool for Cloudflare runtime tests (to confirm in S1), Playwright for site and app smoke. Plugin text keeps the Python validator in `dev-tools/`, now run per plugin folder.
- Gate: nothing ships without the matrix test, the webhook idempotency test and the privacy contract test green.
