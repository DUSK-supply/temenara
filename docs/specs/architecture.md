# Architecture: starter, practice and the Temenara MCP server

Status: design for Dan's approval and Sonnet build tickets. Author: split-architecture thread (Opus). Date: 15 Dec 2026.
Read with `product-ladder.md`, `api-and-data.md`, `monorepo.md`, and `billing-architecture.md` (Paddle, WorkOS, Next.js app, data stance). **Where `billing-architecture.md` and this file differ on auth, billing, apps or stored data, `billing-architecture.md` wins** (updated 15 Dec 2026 after Dan's answers). Facts marked [V] were checked against official docs on 15 Dec 2026 (sources in section 11). Facts marked [U] are unverified and each has a spike ticket in `build-plan.md`.

## 0. Answer

- **Recommend option C-thin: two thin plugins plus one remote MCP server (`temenara-mcp`) on Cloudflare Workers, with plan-based gating done server-side from one entitlement matrix.** Plugins hold instructions only. Bulk references, live data, compute and anything worth paying for sit behind the MCP server, authenticated by MCP OAuth.
- Gating is data, not files. A plugin file cannot be switched off remotely, so no feature flag lives in a plugin. The server decides what each token may list and call, and every refusal is a structured "upgrade" result the skills know how to explain.
- Both plugins work with no account (rung 01). The MCP is an optional connection that adds sync and paid tools. This is also the directory-risk mitigation.
- Cloudflare topology: marketing and docs at `temenara.dusk.solutions/*`, app at `temenara.dusklabs.app/*`, MCP and OAuth under the app host. One account ("Dusk State"). D1 for account, billing and entitlement data only (no client or practice data), R2 for public legal documents, AI Search for the public legal corpus, Queues and Cron Triggers for watchers, Paddle Billing for payments (merchant of record), WorkOS AuthKit for identity and as the MCP's OAuth server.
- Two Dan-brief ideas need correcting. (1) **Corrected 16 Dec 2026: skills over MCP is now in public beta, so a server can serve skills.** A server still cannot push agents into a plugin, and a plugin file still cannot be switched off remotely. Section 12 has the correction, the evidence and the decision. (2) A stateless Worker cannot push `list_changed` to a connected client, so "refresh after upgrade" means reconnect or start a new session. Section 5.

## 1. What a plugin can and cannot do

Verified or inferred from `/channel_private/plugin-rules.md` and `research/anthropic-plugin-rules.md`:
- Plugins ship Markdown, JSON, YAML and images only. No hooks, no scripts, no local-command MCP server for a non-Verified organisation. [V]
- A plugin can declare a **remote** MCP server in `.mcp.json` or `mcpServers` in `plugin.json`. A fixed URL works in Chat, Cowork and Claude Code. A URL containing `${user_config.*}` is ignored in Chat and, without a default, in Cowork. [V, research S7]
- Cowork does not prompt for `userConfig`. Sensitive `userConfig` values are not substituted into skill text. So credentials never go in `userConfig` for us. [V]
- Agents are ignored in claude.ai Chat. Skills work. [V]
- The MCP specification lets a server vary the tool list **by the authorization presented on the request** but not per connection or as a side effect of other requests. `listChanged` notifications exist, and in the 2026-07-28 version they go to clients that open a `subscriptions/listen` stream. [V, MCP spec 2026-07-28 "Tools"]
- Whether Claude Chat and Cowork honour `list_changed`, show MCP prompts as commands, or allow resource attachment is [U]. Claude Code documents MCP prompts, resources and OAuth. [V, code.claude.com/docs/en/mcp]

Consequence (corrected 16 Dec 2026): plugin skills and agents are static files. A server can additionally serve **skills** over MCP (beta, section 12) and can serve tools, prompts and resources. **Agents cannot be served over MCP**, so agent text gated by plan still travels as a brief returned by a tool.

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

Variant considered and rejected: "fat MCP" that serves all skill text so plugins are empty shells. It breaks rung 01 (no account, no skills), makes review harder, fails offline and leans entirely on a beta that is unsupported in claude.ai project threads, scheduled tasks and `claude -p`. Keep the same-for-everyone skills in plugins. **Updated 16 Dec 2026:** a hybrid is now possible and recommended, where only account-dependent or fast-changing Practice playbooks are served over MCP, each with a tool twin. See section 12.

## 3. Components

```
 Claude (Chat, Cowork, Code)
   |  plugins: temenara-starter, temenara-practice (instructions only)
   |  connector: https://temenara.dusklabs.app/mcp  (OAuth 2.1, PKCE)
   v
 Cloudflare account "Dusk State"
   temenara.dusk.solutions/*   apps/site   marketing, docs, pricing, legal pages, checkout links
   temenara.dusklabs.app/*     apps/web    Next.js on OpenNext: pricing, checkout, account, /api/webhook, /api/entitlements, later the app
   temenara.dusklabs.app/mcp   services/mcp     MCP resource server (stateless createMcpHandler)
   WorkOS AuthKit (hosted)     OAuth 2.1 authorization server for the MCP; no services/mcp-auth Worker
   Queues + Cron Triggers      watchers: legal fetch, drift diff, reminders, entitlement sweeps
   D1 control DB               users, customers, subscriptions, transactions, entitlements, webhook events, trials, discount grants, registry, audit
   R2 (EU jurisdiction)        fetched legal documents, exports
   AI Search                   public legal corpus instance
   Paddle Billing              subscriptions, customer portal, webhooks (merchant of record)
   WorkOS AuthKit              sign-in for site and app, and OAuth for the MCP
```

**Superseded (15 Dec 2026): WorkOS AuthKit is the authorization server and `services/mcp` only verifies its JWTs, see `billing-architecture.md` sections 0 and 3.** The paragraph below stays as the fallback if spike S2 shows Claude Chat or Cowork cannot complete AuthKit's MCP OAuth.

MCP auth (fallback design). Cloudflare's `@cloudflare/workers-oauth-provider` implements both roles on Workers: an authorization server (`OAuthAuthorizationServer`) that signs users in and issues tokens, and a resource server (`OAuthResourceServer` around `createMcpHandler`) that validates each token over a Service Binding. Props passed in `completeAuthorization()` are encrypted and handed to the MCP server with every request. It supports client ID metadata documents and optional dynamic client registration. [V] This is where `plan`, `account_id` and `scopes` ride. Worker names and the exact storage binding are confirmed in spike S1.

Why stateless: `createMcpHandler` needs no Durable Object, scales to zero, and each request carries its own token. The price is no server push (section 5).

Watchers. Cron Triggers enqueue work; Queue consumers fetch and diff. Durable Objects or the Agents SDK are only needed if a per-user long-running agent appears later. Not v1.

Analytics. Cloudflare Basin (pipelines to an analytics store) may carry append-only aggregate product events, never client data. Not verified here [U]; ticket S6 decides, default is plain Workers Analytics Engine or D1 counters.

## 4. How the plugins and the MCP fit together

- `temenara-starter` declares the remote MCP with a fixed URL and no secrets. If the user does not connect, every skill carries a "works without the connector" path and uses the practice profile held in their Project or Notion.
- `temenara-practice` declares the same server. Its skills check `plan_status` first. If the user is not on Practice they get one short explanation and the link, not an error.
- Cross-plugin: practice skills call starter skills by name (`practice-profile`, `practice-guardrails`). If missing, they say "install temenara-starter". Declared plugin dependencies: [U], ticket S0.3.
- Two submissions to the directory, one per folder, each with its own README and LICENSE.

## 5. Gating design (the "simple and seamless" part)

One source of truth: `packages/billing` (subpath `@temenara/billing/entitlements`) exports the plan-to-capability matrix and `can(plan, capability)`. It generates (a) MCP tool visibility and call checks, (b) the pricing table on the site, (c) the "what you have" table in each plugin README, via a `dev-tools/` generator run before release. No flag exists in two places.

Plans: `guest`, `starter`, `practice_trial`, `practice`, `practice_past_due` (7-day grace), `practice_cancelled` (read-only 30 days, then `starter`).

Listing rule (MCP spec permits variation by authorization [V]):
- `guest` token or no token: public tools only (`directory_*`, `plan_status`).
- `starter`: public plus starter tools.
- `practice`: all.
- Paid tools are **hidden** from `tools/list` for lower plans, to keep the tool list short and honest. Calling a hidden tool by name returns a structured result `{ "error": "plan_required", "required": "practice", "upgrade_url": "https://temenara.dusklabs.app/upgrade", "message": "..." }`. Skills render that as one plain sentence.
- Why hide rather than show locked stubs: fewer tokens in every conversation, no clutter, and a list that does not depend on how well a client refreshes. The upgrade nudge lives in the skills, where it is written in practitioner language.

Refresh after upgrade (this is the correction to the brief):
1. The Paddle webhook updates `entitlements` in D1 (idempotent on `event_id`). Plan is always resolved from D1 by `effectivePlan()`, never trusted from a token claim.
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

**Rewritten 15 Dec 2026 after Dan's answer 3: Temenara stores no client data and no practice contents.** Full text and the "free UK storage" answer are in `billing-architecture.md` section 9. Summary:

- Held: account identity (email, WorkOS id), plan, billing references (Paddle ids, never card data), trials, discount eligibility, webhook events, public legal documents and diffs, reference tables, audit log (who, what, when, no content), usage counters.
- Not held: client names, contact details, session notes, health information, the practice profile, reminders, CPD logs, invoices. Client references are IDs (IND-000, CPL-000-A/B) and initials inside the user's own tools. Optional connections to the user's own Notion, accounting, cloud storage or database run under their account through connectors they authorise; Temenara never holds those tokens.
- Compute tools are stateless: the skill passes IDs, dates and amounts, the server returns a result and keeps nothing. Request bodies are never logged.
- The per-practice D1 database, field-level envelope encryption, blind indexes and `packages/crypto` are **removed from the plan**. If paying users later justify storing data, add a region choice (EU, US, Canada, Australia) with one database per region, and do the ICO, UK GDPR, DPA, DPIA and per-country checks then. Residency wording stays honest: D1 and R2 offer an `eu` jurisdiction and location hints, not a UK-only guarantee (confirm in spike S7).
- Roles: for account and billing data DUSK is a controller; Paddle is merchant of record for payments. Needs a privacy notice, the ICO fee check, a sub-processor list (Cloudflare, Paddle, WorkOS) and solicitor review before taking money. Not legal advice.

## 9. Billing and identity

**Rewritten 15 Dec 2026: Paddle Billing and WorkOS, see `billing-architecture.md`.**

- Paddle Billing: one product, monthly and annual prices, a founding discount and a trainee discount. Webhooks verified by signature on the raw body, stored by `event_id` (unique) in the same D1 batch as the handler's writes, so retries are idempotent. The entitlement writer is the only code that changes `entitlements`. Checkout success pages never grant anything; only the verified webhook does.
- WorkOS AuthKit gives sign-in for the site and app and issues the tokens the MCP verifies, so a person has one account everywhere (SP-10). The canonical user id is the WorkOS user id.
- The checkout transaction is created on the server with the user id in `custom_data`, so a browser cannot attach a payment to another account.

## 10. Cloudflare resource map

| Concern | Choice | Why |
|---|---|---|
| Compute | Workers (Paid), one Worker per deployable, Service Bindings between them | Matches Dan's stack; auth server and MCP separated as in Cloudflare's pattern [V] |
| Control data | D1 | Small relational data, Dan's production store elsewhere |
| Documents and exports | R2, `eu` jurisdiction | Cheap, no egress fee [V via pricing summaries] |
| Search | AI Search: one public legal-corpus instance | Workers binding available; 5,000 instances default on Paid; billing began 1 Dec 2026 [V] |
| Jobs | Cron Triggers + Queues | Watchers and reminders without Durable Objects |
| Secrets | Workers secrets | Paddle, WorkOS |
| Analytics | Decide in S6 (Basin vs Analytics Engine) | Basin not verified |
| Frontends | Astro static site (`apps/site`); Next.js on OpenNext for the app (`apps/web`) | Marketing stays static; the app needs AuthKit's Next.js SDK and Paddle's starter kit pattern |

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

## 12. Correction: skills over MCP (16 Dec 2026)

**What was wrong.** Sections 0 and 1 said MCP cannot deliver skills. That was true before Anthropic released Skills over MCP in public beta (announced 24 Nov 2026). It is not true now for skills. It remains true for agents.

**What is verified** (full list with sources and dates in `plugin-completion.md` section 1, items R14 to R22):
- A server declares `resources` and the `io.modelcontextprotocol/skills` extension in `server/discover` (protocol 2026-07-28), answers `skills/list` and `skills/get`, and serves files by `resources/read` under `skill://<name>/...` with a SHA-256 digest and size per file. Results carry `ttlMs` and `cacheScope`. Names appear as `<server>:<skill>`, and plugin servers get a `plugin_<plugin>_` prefix.
- Works in Claude Code 2.1.331 or later and in Chat in the unified Claude experience. Off by default for Team and Enterprise until an admin turns it on. Not supported in `claude -p`, Agent SDK, GitHub Actions, scheduled tasks, claude.ai project threads, Desktop connectors outside cloud sessions, or HIPAA and zero-retention organisations. Anthropic scans each new version, which can take minutes, and a changed file revokes saved approvals.
- `allowed-tools`, `!` lines, `@` references and `${CLAUDE_*}` substitution do nothing in an MCP skill.
- The extension covers skills only. There is no MCP primitive for agents.
- Anthropic's own guidance: put a skill in the plugin when it is the same for every user, serve it from the server when it depends on the user's account, and never put the same skill in both.

**Still unverified** (spikes in `build-plan.md`): whether Chat, Cowork and Code each show a per-user, plan-filtered `skills/list`; whether a tools or skills `list_changed` is honoured (still treated as not relied on, section 5); and the exact egress range for the WAF rule.

**Decision D-SK1 (default for Dan, owner: Coordinator then Dan if critical)**

| Option | What | Verdict |
|---|---|---|
| A | All 51 skills stay in the plugins. MCP serves tools, resources and prompts only (the earlier design) | Safe, weak paywall, no update path without a plugin release |
| B | Hybrid. Same-for-everyone skills (all Starter, safety, setup, guards) stay in plugins. Plan-gated, account-dependent or fast-changing Practice playbooks (tax and MTD per tax year, per-body compliance checklists, legal fetch procedure per body, agent briefs) are served as MCP skills **and** returned by a tool twin (`temenara_playbook_get`), with a short router skill of a different name left in the plugin | **Recommended.** Keeps every surface working, protects the paid text, updates without reinstalling |
| C | Serve all Practice skills over MCP, leave the Practice plugin as commands and agent shells | Strongest paywall, but unusable wherever skills do not load, and fully dependent on a beta |

Default if no answer: B, and **do not serve any skill over MCP until spike S5 shows a per-user list works in Code and in Chat**. Until then the tool twin is the only route and nothing is lost. Free and paid ladder, prices and agent tiers in `product-ladder.md` are unchanged: only the delivery of some Practice text moves.

**Effect on other sections.** Section 3 diagram: add "skills over MCP (beta)" under `services/mcp`. Section 4: Practice plugin may carry router skills that call the twin. Section 6 surfaces table gains a row: **Skills over MCP**: Code yes (2.1.331+), Chat unified experience only, Cowork part of the unified experience, claude.ai Projects no. Section 7: spike S5 now tests skills as well as prompts and resources.

Plan, entitlement and the no-stored-data rules are unchanged: the plan for `skills/list`, `skills/get` and `resources/read` comes from `effectivePlan()` in D1, never from a token claim.
