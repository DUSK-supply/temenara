# Architecture: starter, practice and the Temenara MCP server

Status: design for Dan's approval and Sonnet build tickets. Author: split-architecture thread (Opus). Date: 15 Dec 2026.
Read with `product-ladder.md`, `api-and-data.md`, `monorepo.md`. Facts marked [V] were checked against official docs on 15 Dec 2026 (sources in section 11). Facts marked [U] are unverified and each has a spike ticket in `build-plan.md`.

## 0. Answer

- **Recommend option C-thin: two thin plugins plus one remote MCP server (`temenara-mcp`) on Cloudflare Workers, with plan-based gating done server-side from one entitlement matrix.** Plugins hold instructions only. Bulk references, live data, compute and anything worth paying for sit behind the MCP server, authenticated by MCP OAuth.
- Gating is data, not files. A plugin file cannot be switched off remotely, so no feature flag lives in a plugin. The server decides what each token may list and call, and every refusal is a structured "upgrade" result the skills know how to explain.
- Both plugins work with no account (rung 01). The MCP is an optional connection that adds sync and paid tools. This is also the directory-risk mitigation.
- Cloudflare topology: marketing and docs at `temenara.dusk.solutions/*`, app at `temenara.dusklabs.app/*`, MCP and OAuth under the app host. One account ("Dusk State"). D1 for control data, D1 per practice for later client data, R2 for documents, AI Search for the legal corpus, Queues and Cron Triggers for watchers, Stripe for billing, WorkOS for identity.
- Two Dan-brief ideas need correcting. (1) MCP cannot push skills or agents into a plugin. What it can deliver is tools, prompts (slash-command-like workflows in Claude Code) and resources (reference text). (2) A stateless Worker cannot push `list_changed` to a connected client, so "refresh after upgrade" means reconnect or start a new session. Section 5.

## 1. What a plugin can and cannot do

Verified or inferred from `/channel_private/plugin-rules.md` and `research/anthropic-plugin-rules.md`:
- Plugins ship Markdown, JSON, YAML and images only. No hooks, no scripts, no local-command MCP server for a non-Verified organisation. [V]
- A plugin can declare a **remote** MCP server in `.mcp.json` or `mcpServers` in `plugin.json`. A fixed URL works in Chat, Cowork and Claude Code. A URL containing `${user_config.*}` is ignored in Chat and, without a default, in Cowork. [V, research S7]
- Cowork does not prompt for `userConfig`. Sensitive `userConfig` values are not substituted into skill text. So credentials never go in `userConfig` for us. [V]
- Agents are ignored in claude.ai Chat. Skills work. [V]
- The MCP specification lets a server vary the tool list **by the authorization presented on the request** but not per connection or as a side effect of other requests. `listChanged` notifications exist, and in the 2026-07-28 version they go to clients that open a `subscriptions/listen` stream. [V, MCP spec 2026-07-28 "Tools"]
- Whether Claude Chat and Cowork honour `list_changed`, show MCP prompts as commands, or allow resource attachment is [U]. Claude Code documents MCP prompts, resources and OAuth. [V, code.claude.com/docs/en/mcp]

Consequence: skills and agents are static files; **everything dynamic must be a tool, prompt or resource**.

## 2. Options compared

| | A. Two separate plugins, no server | B. One plugin, lite and pro resources | C. Thin plugins plus `temenara-mcp` |
|---|---|---|---|
| Paywall strength | None. Everything is a text file | None. Same | Real. Paid data and compute are server-side |
| Directory risk | Lowest | Lowest | Medium: a reviewer sees an OAuth server. Mitigated: plugins work without it |
| Size | Fine, 500 KiB each | Tight, 500 KiB total (already at 489) | Fine, plugin text shrinks |
| Update path | New plugin version, user must update | Same | Server-side data refreshes without a plugin release |
| Feature flags | None needed, nothing gated | Impossible to enforce | One matrix, server enforced |
| Works offline of our service | Yes | Yes | Yes for rung 01 |
| Build effort | Smallest | Small | Largest, but the app needs the server anyway |
| Fit with Dan's roadmap (app, MTD, drift, CPD) | No | No | Yes |

Recommendation: **C-thin.** A and B cannot charge for anything except by hiding text, which anyone can copy under Apache-2.0, and B is already out of room. C's cost is mostly shared with the Private Practice app, which needs the same accounts, entitlements and data API.

Variant considered and rejected: "fat MCP" that serves skill text as resources so plugins are empty shells. It breaks rung 01 (no account, no skills), makes review harder and fails offline. Keep skills in plugins; keep data, references that change, and compute on the server.

## 3. Components

```
 Claude (Chat, Cowork, Code)
   |  plugins: temenara-starter, temenara-practice (instructions only)
   |  connector: https://temenara.dusklabs.app/mcp  (OAuth 2.1, PKCE)
   v
 Cloudflare account "Dusk State"
   temenara.dusk.solutions/*   apps/site   marketing, docs, pricing, legal pages, checkout links
   temenara.dusklabs.app/*     apps/app    web app (later), billing portal, account
   temenara.dusklabs.app/mcp   services/mcp     MCP resource server (stateless createMcpHandler)
   temenara.dusklabs.app/oauth/*, /authorize    services/mcp-auth  OAuth authorization server
   Queues + Cron Triggers      watchers: legal fetch, drift diff, reminders, entitlement sweeps
   D1 control DB               accounts, subscriptions, entitlements, registry, reminders, audit
   D1 per practice (later)     client roster and logs, encrypted fields
   R2 (EU jurisdiction)        fetched legal documents, exports
   AI Search                   public legal corpus instance; per-tenant instance for uploaded policies
   Stripe                      subscriptions, Customer Portal, webhooks
   WorkOS AuthKit              sign-in for site, app and OAuth /authorize
```

MCP auth. Cloudflare's `@cloudflare/workers-oauth-provider` implements both roles on Workers: an authorization server (`OAuthAuthorizationServer`) that signs users in and issues tokens, and a resource server (`OAuthResourceServer` around `createMcpHandler`) that validates each token over a Service Binding. Props passed in `completeAuthorization()` are encrypted and handed to the MCP server with every request. It supports client ID metadata documents and optional dynamic client registration. [V] This is where `plan`, `account_id` and `scopes` ride. Worker names and the exact storage binding are confirmed in spike S1.

Why stateless: `createMcpHandler` needs no Durable Object, scales to zero, and each request carries its own token. The price is no server push (section 5).

Watchers. Cron Triggers enqueue work; Queue consumers fetch and diff. Durable Objects or the Agents SDK are only needed if a per-user long-running agent appears later. Not v1.

Analytics. Cloudflare Basin (pipelines to an analytics store) may carry append-only aggregate product events, never client data. Not verified here [U]; ticket S6 decides, default is plain Workers Analytics Engine or D1 counters.

## 4. How the plugins and the MCP fit together

- `temenara-starter` declares the remote MCP with a fixed URL and no secrets. If the user does not connect, every skill carries a "works without the connector" path and uses the practice profile held in their Project or Notion.
- `temenara-practice` declares the same server. Its skills check `plan_status` first. If the user is not on Practice they get one short explanation and the link, not an error.
- Cross-plugin: practice skills call starter skills by name (`practice-profile`, `practice-guardrails`). If missing, they say "install temenara-starter". Declared plugin dependencies: [U], ticket S0.3.
- Two submissions to the directory, one per folder, each with its own README and LICENSE.

## 5. Gating design (the "simple and seamless" part)

One source of truth: `packages/entitlements` exports the plan-to-capability matrix and `can(plan, capability)`. It generates (a) MCP tool visibility and call checks, (b) the pricing table on the site, (c) the "what you have" table in each plugin README, via a `dev-tools/` generator run before release. No flag exists in two places.

Plans: `guest`, `starter`, `practice_trial`, `practice`, `practice_past_due` (7-day grace), `practice_cancelled` (read-only 30 days, then `starter`).

Listing rule (MCP spec permits variation by authorization [V]):
- `guest` token or no token: public tools only (`directory_*`, `plan_status`).
- `starter`: public plus starter tools.
- `practice`: all.
- Paid tools are **hidden** from `tools/list` for lower plans, to keep the tool list short and honest. Calling a hidden tool by name returns a structured result `{ "error": "plan_required", "required": "practice", "upgrade_url": "https://temenara.dusklabs.app/upgrade", "message": "..." }`. Skills render that as one plain sentence.
- Why hide rather than show locked stubs: fewer tokens in every conversation, no clutter, and a list that does not depend on how well a client refreshes. The upgrade nudge lives in the skills, where it is written in practitioner language.

Refresh after upgrade (this is the correction to the brief):
1. Stripe webhook updates `entitlements` in D1 (idempotent on `event.id`).
2. The next `tools/list` for a **new session or a re-authenticated connection** shows the new set, because the token's plan prop is re-read from D1 with a 60-second cache.
3. For an already-connected session the user runs `/temenara-starter:plan` (calls `plan_status`) which says "You are on Practice now. Start a new chat or reconnect the Temenara connector to see the new tools." If a client opens a `subscriptions/listen` stream the server also emits `notifications/tools/list_changed`. Not relied on [U].
4. Downgrade or lapse works the same way in reverse, and every call re-checks entitlement, so a stale list can never run a paid tool.

Enforcement is real only at the server. The plugin text never claims to enforce anything.

## 6. Directory compliance check

| Rule (from `plugin-rules.md`, report section 7) | Status |
|---|---|
| No hooks, scripts, package files in plugin folders | Met: both folders stay text. `package.json`, `turbo.json`, `wrangler.jsonc` live outside them |
| Remote MCP only, no local command | Met |
| No secrets in config; headers via `userConfig` | Met by choice: OAuth, no headers, no `userConfig` for credentials |
| Fixed MCP URL (no `${user_config}` in URL) | Met |
| README at least 40 words and LICENSE inside each plugin folder | Met in ticket R4 |
| 500 KiB, 256 KiB per file, 512 files | Met (about 345 and 170 KiB before Phase 3) |
| Stray `.mcp.json` flagged by the report | Risk R1: the report calls out a *stray* file. A declared `.mcp.json` should pass, but the first portal Validate run decides. If it fails, move the declaration into `plugin.json` `mcpServers`, or ship the connector separately and have skills say "add the Temenara connector" |
| Agents `tools:` allowed in own agents; no `hooks`, `mcpServers`, `permissionMode` in agents | Met |
| No claim of enforcement | Met: server enforces, text only explains |

Surfaces:

| Surface | Plugin skills | Agents | Remote MCP tools | MCP prompts and resources |
|---|---|---|---|---|
| Claude Code | Yes | Yes | Yes, OAuth supported [V] | Documented [V] |
| Cowork | Yes | Yes | Fixed-URL server works [V]; OAuth in-plugin [U] | [U] |
| claude.ai Chat | Yes | Ignored [V] | Fixed-URL connector works [V]; list refresh [U] | [U] |

Design response: every paid capability is reachable as a **tool** (works wherever tools work) and has a skill that explains it. Prompts and resources are enhancements, never the only route.

## 7. Spike order (de-risking, details in `build-plan.md`)

S1 minimal Worker with OAuth and two gated tools. S2 declare it in a throwaway plugin and test in Code, Cowork, Chat. S3 run the portal Validate button on that plugin. S4 test list refresh after a plan change. S5 test MCP prompts and resources in each surface. Nothing past Phase 2 is built until S2 and S3 report.

## 8. Data, encryption and residency (UK GDPR)

What the MCP ever holds:
- Account identity (email), plan, billing references (Stripe IDs, never card data).
- Practice profile (fees, rooms, hours, bodies, settings). Business data, not client data.
- Dates and counts for reminders and watchers.
- Public legal documents and their diffs.
- **No client names, contact details, session notes or health information.** Client records are identified by IND-000 or CPL-000-A/B and initials only, as in the project privacy rule. Reconciliation sends amounts, dates and IDs, with narratives stripped on the client side by the skill.

That keeps special-category exposure of the MCP small. When the app later stores a client roster, that data lives in a per-practice D1 database:

- **One D1 database per practice**, created at registration through the Cloudflare API with the `eu` jurisdiction (set at creation, cannot be changed later [V, D1 data location docs via tamimiqbal.com summary; confirm on official page in S7]). Erasure and subject export become "export then drop one database".
- **Field-level envelope encryption**: AES-256-GCM per-practice data key, wrapped by a key-encryption key held in Cloudflare Secrets Store; a blind index (HMAC) for lookup fields. Database encryption at rest by Cloudflare is additional, not the control relied on.
- Honest limit: server-side envelope encryption protects against storage or database leaks, not against a compromised Worker. True end-to-end encryption with client-held keys would block server-side matching and reports. Default: server-side envelope; offer client-held keys only if users ask.
- D1 databases cap at 10 GB each [V, Cloudflare D1 limits via summaries], far above a sole practice. Alternative considered: one Postgres through Hyperdrive in a London region. Rejected as default: adds a vendor, and per-tenant isolation and erasure are simpler with D1. Revisit if analytics across tenants is needed.
- **Residency wording** (decision SP-06): "stored in the EU jurisdiction on Cloudflare and processed at the Cloudflare edge". D1 and R2 offer `eu` and `fedramp` jurisdictions, not a UK-only one, and Workers run globally. UK to EEA transfers are covered by UK adequacy regulations, but confirm with counsel.
- Legal basis and roles: the practitioner is controller, DUSK is processor for stored practice data. Needs a DPA, sub-processor list (Cloudflare, Stripe, WorkOS), DPIA, ICO registration and fee, breach procedure, retention and deletion policy. Solicitor review is Dan's spend (SP-05). Until done, the MCP stays at "IDs only".
- Logs: Workers logs must never contain request bodies for tools that carry profile or client fields. Audit log records who, what, when, never the content.

## 9. Billing and identity

- Stripe Billing with two prices (monthly, annual) and a founding-rate coupon; Checkout and Customer Portal; Stripe Tax if VAT registered. Webhooks verified by signature, stored by `event.id` (unique) before processing, so retries are idempotent.
- Entitlement writer is the only code that changes `entitlements`. Checkout success pages never grant anything; only the verified webhook does.
- WorkOS AuthKit provides sign-in for the site, app and the OAuth `/authorize` page, so a person has one account everywhere (SP-10). The OAuth server's user id is the WorkOS user id.

## 10. Cloudflare resource map

| Concern | Choice | Why |
|---|---|---|
| Compute | Workers (Paid), one Worker per deployable, Service Bindings between them | Matches Dan's stack; auth server and MCP separated as in Cloudflare's pattern [V] |
| Control data | D1 | Small relational data, Dan's production store elsewhere |
| Practice data | D1 per practice | Isolation and erasure |
| Documents and exports | R2, `eu` jurisdiction | Cheap, no egress fee [V via pricing summaries] |
| Search | AI Search: one public legal-corpus instance, one instance per tenant for uploaded policies | Workers binding available; 5,000 instances default on Paid; billing began 1 Dec 2026 [V] |
| Jobs | Cron Triggers + Queues | Watchers and reminders without Durable Objects |
| Secrets | Workers secrets and Secrets Store | KEK, Stripe, WorkOS |
| Analytics | Decide in S6 (Basin vs Analytics Engine) | Basin not verified |
| Frontends | Astro on Workers for site and app shell | Dan's preferred stack, SSR kept explicit |

Skills to use in build tickets: `/cloudflare:workers-best-practices`, `/cloudflare:cloudflare`, `/cloudflare:agents-sdk` (only if a stateful agent appears), `/cloudflare:cloudflare-app-bootstrap`, `/cloudflare:basin`, `/mcp-server-dev:build-mcp-server`, `/anthropic-skills:mcp-builder`.

## 11. Sources (checked 15 Dec 2026)

- Cloudflare, MCP authorization on Workers: developers.cloudflare.com/agents/model-context-protocol/protocol/authorization/ (OAuth provider, `OAuthResourceServer`, `createMcpHandler`).
- Cloudflare, remote MCP guide: developers.cloudflare.com/agents/model-context-protocol/guides/remote-mcp-server/.
- MCP specification 2026-07-28, "Tools": modelcontextprotocol.io/specification/2026-07-28/server/tools (tool set may vary by authorization; `listChanged`).
- Claude Code plugin and MCP docs: code.claude.com/docs/en/plugins/manifest-reference, /plugins/components, /mcp.
- Workers pricing and D1, Hyperdrive limits: developers.cloudflare.com/workers/platform/pricing/.
- AI Search limits and pricing: developers.cloudflare.com/ai-search/platform/limits-pricing/ (5,000 instance default, billing from 1 Dec 2026).
- D1 jurisdictions: developers.cloudflare.com/d1/configuration/data-location/ (read via secondary summary; confirm in S7).
- Anthropic directory rules: `/mnt/project-files/research/anthropic-plugin-rules.md`.
