# Temenara MCP: manual test plan

Status: milestone M-MCP1. Date: 16 Dec 2026. The connector submission's "Test and launch" step asks you to confirm every tool was run in Claude as a custom connector (`plugin-completion.md` R23). Tick each row with date, surface and result. Until the server is deployed and OAuth is wired (X2, X3), the tools return mock data and every mock result carries `mock: true` except `temenara_agent_brief`.

## 1. Setup

1. Local: `pnpm --filter @temenara/mcp dev`, then `npx @modelcontextprotocol/inspector` against `http://localhost:8787/mcp` with header `x-temenara-dev-plan: <plan>` and `x-temenara-dev-account: acc_dev` (dev auth mode only).
2. Claude: add the deployed URL as a custom connector in Claude (Chat or Cowork) and in Claude Code with `claude mcp add --transport http temenara <url>`. Sign in through OAuth once it is wired.
3. Run each plan: no token (guest), Starter account, Practice trial account, Practice account.

## 2. Tools (21 in the catalogue)

Visible: G guest, S starter, P practice. A lower plan must not see the tool in `tools/list` and must get a structured `plan_required` result if the name is called directly.

| # | Tool | Plan | Input to send | Expected |
|---|---|---|---|---|
| 1 | `temenara_plan_status` | G | `{}` | plan name, unlocked list, upgrade URL, refresh hint |
| 2 | `temenara_directory_bodies` | G | `{"country":"GB"}` | list of bodies with official site URLs |
| 3 | `temenara_directory_sources` | G | `{"body":"bacp"}` | official source URLs with check dates |
| 4 | `temenara_agent_brief` | G | `{"agent_id":"weekly-brief-writer"}` | guest: `plan_required`. Starter and up: brief text and sha256. Also try `books-reconciler` (Starter: `plan_required`, Practice: brief) and `send-gate-reviewer` (all plans: `not_found`) |
| 5 | `temenara_reference_get` | S | `{"key":"uk-tax-dates"}` | reference record (mock until reference data lands) |
| 6 | `temenara_legal_doc_get` | S | `{"body":"bacp","kind":"ethics"}` | `not_retrieved` message until B5 |
| 7 | `temenara_legal_fetch_run` | P | `{"bodies":["bacp"],"idempotency_key":"key-fetch-001"}` | queued run; repeat call echoes the key. Missing key: `invalid_input`. This tool is annotated destructive, so Claude should ask before running it |
| 8 | `temenara_legal_doc_search` | P | `{"query":"record keeping"}` | results list (empty mock) |
| 9 | `temenara_legal_diff` | P | `{"document_id":"doc_mock_001","from_version":1,"to_version":2}` | diff record (mock) |
| 10 | `temenara_policy_drift_check` | P | `{"body":"bacp","policy_ids":["privacy-notice"]}` | gaps list (mock) |
| 11 | `temenara_compliance_audit_run` | P | `{"body":"bacp"}` | findings list (mock) |
| 12 | `temenara_mtd_calendar` | P | `{}` | quarter dates (mock) |
| 13 | `temenara_mtd_check` | P | `{"quarters":[{"quarter":1,"income_pence":100000,"expenses_pence":20000}]}` | arithmetic result and flags |
| 14 | `temenara_year_end_pack_build` | P | `{"tax_year":"2026-27","trades":[{"trade_id":"main","income_pence":100000,"expenses_pence":20000}]}` | pack structure and gaps |
| 15 | `temenara_reconcile_match` | P | `{"lines":[{"line_id":"L1","amount_pence":6000,"on_date":"2027-01-05","reference_code":"INV-001"}],"open_invoice_ids":["INV-001"]}` | match suggestions |
| 16 | `temenara_cpd_ledger_report` | P | `{"body":"bacp","entries":[{"on_date":"2027-01-10","hours":2,"kind":"cpd"}]}` | `total_hours` 2 |
| 17 | `temenara_waitlist_score` | P | `{"slot":{"weekday":2,"start":"10:00","minutes":50},"client_ids":["IND-001","CPL-002-A"]}` | ranked IDs |
| 18 | `temenara_capacity_scan` | P | `{"from":"2027-01-01","to":"2027-03-31","slots":[{"on_date":"2027-01-05","start":"10:00","minutes":50,"state":"free"}]}` | `free_minutes` 50 |
| 19 | `temenara_renewals_scan` | P | `{"from":"2027-01-01","to":"2027-12-31","items":[{"kind":"renewal","body":"bacp","due_on":"2027-03-01"}]}` | the one item returned |
| 20 | `temenara_dashboard_manifest` | P | `{}` | manifest groups (mock) |
| 21 | `temenara_app_link` | P | `{"page":"dashboard"}` | URL under the app host, `signed: false` |

Removed from the first scaffold because Temenara stores no client or practice data: `temenara_profile_get`, `temenara_profile_put`, `temenara_reminders_set`, `temenara_reminders_list`, `temenara_cpd_ledger_add`, `temenara_invoice_status_list`.

## 3. Cross-cutting checks

| Check | Expected |
|---|---|
| Guest `tools/list` | 4 tools (rows 1 to 4) |
| Starter `tools/list` | 6 tools (rows 1 to 6) |
| Practice `tools/list` | all 21 |
| Hidden tool called by name | `isError` with `error.code = plan_required` and an upgrade URL, no tool output |
| Unknown field in any input | `invalid_input`, no execution |
| A field named like client data (`client_name`, `notes`) | `invalid_input` |
| Unknown plan from a bad token | HTTP 403 for list and call |
| Every tool in the Claude tool picker | has a human-readable title; read tools read-only; row 7 destructive |
| Directory descriptions | none says "Use when" or tells Claude what to do next |
| Resources: `temenara://directory/bodies`, `temenara://directory/bodies/bacp` (guest), `temenara://legal/bacp/ethics` (Starter) | JSON; the legal one says not retrieved |
| OAuth (after X2): no token | 401 with `WWW-Authenticate` and `resource_metadata` |
| OAuth (after X2): discovery, registration or token endpoints | each answers within 10 seconds, refresh within 30, from Anthropic's published egress range |
| Plan change (after X3) | new chat or reconnect shows the new tool list; a stale token never widens access |

## 4. Not tested here

Skills over MCP (spike S5), prompts, rate limiting (X5), real legal fetch (B5), WorkOS AuthKit OAuth (S2, X2). Each has its own entry in the build plans.
