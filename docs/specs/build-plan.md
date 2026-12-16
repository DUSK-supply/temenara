# Build plan: starter and practice split

Status: plan for the Coordinator and Dan. Author: split-architecture thread (Opus). Date: 15 Dec 2026.
Read with `product-ladder.md`, `architecture.md`, `api-and-data.md`, `monorepo.md`. Written to `/superpowers:writing-plans` shape: each ticket has an objective, files owned, skills to invoke, a verify check and a model. Test approach follows `/mattpocock-skills:tdd` (vertical slices through the public interface).

## 0. Answer and order

1. **R: restructure first.** Split `temenara/` into `temenara-starter/` and `temenara-practice/` (R1). Nothing else touches plugin paths until R1 is committed.
2. **S and M in parallel with R.** Spikes S1 to S7 prove the MCP, OAuth and surface behaviour before anything depends on them. M1 scaffolds the workspace and the entitlement package. Both are disjoint from R.
3. **Then B (backend), W (web) and P (plugin text) in parallel**, each on its own files.
4. **L: launch gates** need Dan: portal Validate for both plugins, legal documents reviewed, billing in test mode proven, then approval. Nobody submits, publishes, deploys to production or turns on live Paddle without Dan's approval.

**Superseded by `billing-build-plan.md` (15 Dec 2026):** M2 (entitlements, now M2c in `packages/billing`), B1 (auth server, now S2 and X2: WorkOS AuthKit is the OAuth server), B4 (billing, now M3 and M4 inside `apps/web` with Paddle), W4 (app shell, now `apps/web`), and the stored-data parts of B3, B7 and A1 to A6 (Temenara stores no client or practice data). Where this file and `billing-build-plan.md` differ, the billing plan wins.

The pending core-plus-studio packaging decision is superseded by the split. Phase 3 text work (setup family, legal fetch, practice tools) continues but is re-homed (section 5).

## 1. Roadmap (Now, Next, Later)

| Horizon | Outcome | Tickets |
|---|---|---|
| Now | Two valid plugin folders, a proven MCP and OAuth path, workspace and entitlement matrix | R1 to R4, S1 to S7, M1 |
| Next | Working server with free and paid tools in test mode, marketing site and docs live on preview, plugin Phase 3 text built | B1 to B7, W1 to W5, P1 to P5 |
| Later | Private Practice app (clients, waitlist, invoices, MTD submissions, CPD, drift), live billing, directory submission of both plugins | A1 onwards (section 6), L1 to L5 |

Dependencies that need Dan (collected in section 7): Cloudflare connector authorised in the build thread, Paddle and WorkOS accounts, solicitor, decisions SP-01 to SP-10.

## 2. Phase R: restructure plugins (Sonnet, serial then parallel)

| Ticket | Objective | Files owned | Not to touch | Verify |
|---|---|---|---|---|
| R1 Split plugin into two folders | `git mv` skills, agents and config per `product-ladder.md` sections 2 to 4 into `temenara-starter/` and `temenara-practice/`; move `plugin-upkeep` to `_to_delete/plugin-upkeep/` and list it; leave duplicates as is | `temenara/**`, new `temenara-starter/**`, `temenara-practice/**` | `docs/`, `dev-tools/`, `.github/`, `.claude-plugin/marketplace.json` | `git status` shows renames only; file counts per folder match the ladder (37 plus 3 agents, 13 plus 12 agents) |
| R2 Validator and CI per folder | Update `dev-tools/**` and `.github/workflows/checks.yml` to run on both folders, per-folder size and file limits, forbidden names, README at least 40 words, LICENSE present | `dev-tools/**`, `.github/**` | plugin folders | Validator output for both folders: 0 fail, 0 warn |
| R3 Manifests, READMEs, marketplace | Two `plugin.json` (name, displayName, version, description, author, icon), two READMEs (what it does, what plan, no enforcement claim), LICENSE and NOTICE in each, marketplace lists both | both `.claude-plugin/**`, both READMEs, `LICENSE`, `NOTICE`, root `.claude-plugin/marketplace.json` | skills, agents | Validator plus `claude plugin validate --strict` where available |
| R4 Plan and upgrade skills, cross-references | New starter skills `plan` and `upgrade`; one "Practice adds" line on starter skills with a paid sibling; practice skills say "install temenara-starter" when starter skills are missing; no claim of enforcement | starter and practice `skills/**` (text lines only) | agents, config | Validator; skill-reviewer; grep shows no `hooks`, no enforcement claims |
| G-R Gate | `plugin-dev:plugin-validator` on both folders, `/legal-builder-hub:skills-qa` on `plan` and `upgrade` | none | | Evidence pasted in handoff |

Invoke: `/plugin-dev:plugin-structure`, `/ultrapowers-dev:plugin-development`, `/plugin-dev:skill-development`.
R1 to R3 can run as one thread if sequential; R2 can start once R1 is committed.

## 3. Phase S: spikes (Opus design, Sonnet build, throwaway code kept outside plugin folders)

Every spike lives in `services/_spikes/` or a scratch branch and ends with a short findings note. No spike is shipped.

| Ticket | Question | Done when |
|---|---|---|
| S1 OAuth MCP skeleton | Can `@cloudflare/workers-oauth-provider` plus `createMcpHandler` serve two tools gated by a plan prop on a test Worker? Which storage bindings does the provider need? Does the Workers Vitest pool run it? | Local `wrangler dev` request lists 1 or 2 tools by plan; Vitest test passes |
| S2 Plugin connects | Declare the server in a throwaway plugin; install in Claude Code, Cowork and Chat; sign in; list tools; call a gated tool | Table of surface x outcome |
| S3 Portal Validate | Does a plugin with a declared `.mcp.json` (and alternatively `mcpServers` in `plugin.json`) pass the portal Validate button? | Screenshot or text of the result. Dan presses the button |
| S4 List refresh | After changing a test account's plan, does a new session list new tools? Does an open session? Does `list_changed` arrive anywhere? | Table of surface x outcome. Decides the wording in `plan` skill |
| S5 Prompts and resources | Do MCP prompts and resources show up in Cowork and Chat? | Table. Decides whether `temenara_*` prompts are worth shipping |
| S6 Analytics store | Basin vs Workers Analytics Engine vs D1 counters for aggregate events | One-paragraph recommendation with doc links |
| S7 Data location and keys | Confirm D1 and R2 jurisdiction options on official docs, Cloudflare data location statements | Cited findings; updates `architecture.md` section 8 |

Needs Cloudflare access in the thread (connector authorised by Dan) and Wrangler on the device. Skills: `/mcp-server-dev:build-mcp-server`, `/anthropic-skills:mcp-builder`, `/cloudflare:workers-best-practices`, `/cloudflare:cloudflare-app-bootstrap`, `/ultrapowers-dev:tool-calling`, `/ultrapowers-dev:api-design`.

Branch rule: spike results change the design, not the other way round. If S2 or S3 fail, fall back as in `architecture.md` section 6, and ask the Coordinator before changing the plan.

## 4. Phase M and B: workspace and server

| Ticket | Objective | Files owned | Depends | Verify |
|---|---|---|---|---|
| M1 Workspace scaffold | Root `package.json`, `pnpm-workspace.yaml`, `turbo.json`, `tsconfig.base.json`, `biome.json`, `ci.yml`, empty package folders | root config, `packages/config/**`, `.github/workflows/ci.yml` | none | `pnpm install`, `turbo run typecheck lint test` green on empty workspace |
| M2 Entitlements package (TDD slice 1) | `plan`, `capability`, matrix, limits, `can`, `effectivePlan`; table-driven tests first | `packages/entitlements/**` | M1 | Matrix test generates tool and pricing tables; coverage of every plan x capability |
| M3 Schemas and registry | Zod schemas for tools, profile, reference data; `registry` of bodies and official URLs from `legal-sources-registry.md` | `packages/schemas/**`, `packages/registry/**` | M1 | Typecheck; schema rejects client-like fields |
| B1 Auth server | OAuth authorization server, `/authorize` with WorkOS AuthKit, consent, props with `account_id` and `plan` | `services/mcp-auth/**` | S1, M2 | Local OAuth flow with an MCP client; token validates over Service Binding |
| B2 MCP skeleton and public tools | `temenara_plan_status`, `temenara_directory_*`; handler, annotations, structured errors, rate limit | `services/mcp/**` | S1, M2, M3 | Matrix integration test (TDD slice 2) green |
| B3 Starter tools | reference get, one-body legal doc (profile and reminder tools removed, `billing-architecture.md` section 9) | `services/mcp/**`, `packages/db/**` | B2 | Tool tests; privacy contract test (slice 4) |
| B4 Billing and entitlements (superseded by M3 and M4 in `billing-build-plan.md`) | Paddle sandbox catalogue, checkout, customer portal, webhook route in `apps/web`, entitlement writer | `services/billing/**` | M2 | Webhook fixtures: duplicate, out of order, refund, past due (slice 3) |
| B5 Legal registry, fetch, diffs, AI Search | Queue consumer fetches official pages, stores Markdown and hash, diffs versions, indexes in AI Search; failures stored as "not retrieved" | `services/jobs/**`, `services/mcp/**` (legal tools), `packages/db/**` | B3 | Fetch of 3 UK bodies in preview; each file has source URL, date, re-check date |
| B6 Practice compute tools | `mtd_calendar`, `mtd_check`, `year_end_pack_build`, `reconcile_match`, `waitlist_score`, `capacity_scan`, `renewals_scan`, `cpd_ledger_*` | `services/mcp/**` | B3 | Pure-function tests with fixtures of aggregates only |
| B7 Watchers | Cron Triggers, drift check and legal fetch jobs (no reminder emails: reminders live in the user's own tools) | `services/jobs/**` | B5, B6 | Dry run in preview; no client data in logs |
| G-B Gate | `/engineering:testing-strategy` review, `/superpowers:verification-before-completion`, security review of auth and webhook paths | none | B1 to B7 | Matrix, idempotency and privacy tests green; Dan reviews |

Same-file rule: `services/mcp/**` is owned by one ticket at a time. B2, B3, B5 and B6 run in that order, or split tool files by area (`tools/public`, `tools/starter`, `tools/legal`, `tools/practice`) and give each ticket its own folder so B3, B5 and B6 can run in parallel after B2. Default: split by folder in B2.

Skills: `/mcp-server-dev:build-mcp-server`, `/anthropic-skills:mcp-builder`, `/ultrapowers-dev:api-design`, `/ultrapowers-dev:database-design`, `/ultrapowers-dev:tool-calling`, `/ultrapowers-dev:auth-security`, `/ultrapowers-dev:resilience`, `/cloudflare:workers-best-practices`, `/cloudflare:agents-sdk` (only if stateful), `/mattpocock-skills:codebase-design`, `/mattpocock-skills:improve-codebase-architecture`.

## 5. Phase P: plugin text re-homed (Sonnet)

Existing Phase 3 designs are kept and re-homed by the split.

| Ticket | From | Goes to | Notes |
|---|---|---|---|
| P1 Setup interview and project recommendation (T11, T12) | `setup-family.md` | starter | Unchanged. Adds one question: "Do you want to connect your Temenara account?" and the Starter sign-in steps |
| P2 Legal sources directory (T13 part) | `legal-sources-registry.md`, `legal-fetch.md` | starter: directory and manual single fetch; practice: `legal-fetch` skill and agent using `temenara_legal_*` tools | Registry data also served by `temenara_directory_*` |
| P3 Prompt builder family | `practice-tools.md` core part | starter | `prompt-builder`, `suggest-tools`, `tools-help` |
| P4 Practice Tools dashboard and design family | `practice-tools.md` studio part | practice | `practice-tools`, `design-references`, `design-agent`, `design` |
| P5 Practice skill twins | `product-ladder.md` section 3 | practice | Each paid agent gets a skill twin that works in Chat |
| G-P | `plugin-dev:skill-reviewer` and `/legal-builder-hub:skills-qa` on every new or changed skill | | |

Update `practice-tools.md` section 9 and `size-budget.md` with a one-line pointer to this plan; the Coordinator re-uploads changed specs.

## 6. Phase W and A: web (parallel, Sonnet, disjoint folders)

Dan asked for these to run in simultaneous threads once the plugin sat in its own folder. Start them after M1.

| Ticket | Objective | Files owned | Skills |
|---|---|---|---|
| W1 Marketing site and pricing | Astro site on `temenara.dusk.solutions/*`: home, features by plan, pricing from `packages/billing`, how it works, safety and privacy page | `apps/site/**` (except legal and docs) | `/website-design:landing-page`, `/uxkin:no-ui-slop`, `/ultrapowers-dev:web-design-guidelines`, `/ultrapowers-dev:frontend-design`, `/frontend-design:frontend-design`, `/website-design:web-design-system` |
| W2 Docs | Install, connect, plans, troubleshooting, per-skill reference generated from plugin frontmatter | `apps/site/src/docs/**` | `/engineering:documentation`, `/anthropic-skills:doc-coauthoring` |
| W3 Legal pages | Privacy notice, terms of service, cookie notice, DPA draft, sub-processor list, security page. **Drafts only, for solicitor review**; no live publish | `apps/site/src/legal/**` | `/privacy-legal:pia-generation` for the DPIA, `/legal:compliance-check` |
| W4 App shell | Astro on `temenara.dusklabs.app/*`: sign-in via WorkOS, account, billing portal link, plan page, profile view | `apps/app/**` | `/dashboard-design:build`, `/dashboard-design:dashboard-layout`, `/dashboard-design:data-display`, `/design-skills:journey-mapping` |
| W5 Brand tokens | `packages/ui` from `temenara-brand-package` and `@dusk-design/*` | `packages/ui/**` | `/design-superpowers:ds-consumer`, `/design-skills:design-systems` |
| A1 to A6 Private Practice app (Later) | Clients (encrypted), waitlist, invoices and payments status, MTD quarterly submissions, accrediting body frameworks, CPD and supervision log, policy drift and audit views, mobile view | `apps/app/**`, `services/*` per slice, tenant DB migrations | `/mobile-app-design:ios-screens`, `/liquid-glass:liquid-glass` for native shells if wanted, `/ultrapowers-dev:database-design` |

Each app slice is a vertical slice (schema, API, UI, test) in the order: clients, waitlist, invoices and payments, CPD, legal and drift, MTD. MTD submission to HMRC needs its own design thread (recognised software requirements, credentials, API access) and is not scoped here.

## 7. Phase L: launch gates and what needs Dan

| Gate | Evidence |
|---|---|
| L1 Plugins | Both folders: local validator 0 fail, 0 warn, plugin-validator clean, portal Validate pressed by Dan and clean |
| L2 Server | G-B green, security review done, preview environment tested from Claude Code, Cowork and Chat |
| L3 Billing | Paddle sandbox end to end; then live mode only on Dan's go |
| L4 Legal and privacy | Solicitor has reviewed privacy notice, terms, DPA; DPIA done; ICO registration and fee paid; sub-processor list published |
| L5 Release checklist | Version, changelog, README accuracy, brand assets, marketplace copy, rollback plan; Dan approves; then submit both plugins |

Dan's actions, in order of when they block work:
1. Answer SP-01 to SP-10 (`product-ladder.md` section 8), or accept the defaults.
2. Authorise the Cloudflare connector for the build thread and confirm the "Dusk State" account has the two zones (`dusk.solutions`, `dusklabs.app`).
3. Press portal Validate when a gate asks (S3, L1).
4. Create or confirm the Paddle sandbox account and a WorkOS project (test mode first). Details in `billing-build-plan.md` section 5.
5. Book solicitor and decide the DPA route.
6. Run `/add` or `/turborepo` in a local thread if those skills are needed there.

## 8. Parallelism map

```
R1 -> R3 -> R4 -> G-R
 \-> R2
S1..S7  (parallel with R)        M1 -> M2, M3
S1+M2 -> B1, B2 -> B3 -> B5, B6 (split folders) -> B7 -> G-B
M1 -> W1, W2, W3, W4, W5        (disjoint folders)
R4+S2 -> P1..P5 -> G-P          (plugin text, after R1)
G-R, G-B, G-P, W-gates, L4 -> L1 -> L5 (Dan)
```

Shared files with one owner at a time: both `plugin.json`, both READMEs, root `.claude-plugin/marketplace.json` (R3), `packages/billing/src/entitlements*` (M2c in `billing-build-plan.md`, then read-only for others, changes go through M2's owner), `services/mcp/**` (by folder), root `package.json` and `turbo.json` (M1).

## 9. Risks and fallbacks

| Risk | Fallback |
|---|---|
| Portal rejects a plugin that declares an MCP server | Ship plugins without the declaration; skills tell the user to add the Temenara connector by URL; connector listed separately |
| Chat or Cowork does not refresh tools after upgrade | Skills tell the user to start a new chat; the `plan_status` tool is always visible |
| OAuth inside a plugin does not work in a surface | Document Claude Code as the primary surface for the paid server tools; keep the practice skills useful without the server |
| Paid text copied since it is Apache-2.0 | Value is server data and the app; keep licence as decided (SP-04) |
| Legal and privacy obligations not ready | MCP stays at IDs only, app does not store client data until L4 |
| Cost surprises (AI Search billing began 1 Dec 2026, Workers usage) | Spend limit on Workers, per-account rate limits, review at B5 gate |
| Basin unverified | S6 decides; default Workers Analytics Engine or D1 counters |
