# Billing build plan: Paddle, WorkOS and apps/web (Sonnet tickets)

Status: plan for the Coordinator and Dan. Author: billing-plan thread (Opus). Date: 15 Dec 2026. Branch `claude/t01-move-plugin-into-temenara`.
Design lives in `billing-architecture.md` (read it first). Tool and entitlement model: `api-and-data.md`. MCP scaffold: `services/mcp` (c31db51). Test approach: `/mattpocock-skills:tdd` vertical slices through public interfaces, tests first, no mocks of our own code.
Milestones follow Dan's brief: M1 scaffold and empty Worker, M2 D1 and WorkOS, M3 pricing and inline checkout, M4 webhook and entitlements, M6 docs and CI. M5 (iOS hosted checkout, AASA) is **skipped**: the Apple app is not roadmapped. Milestone numbers are kept so Dan's brief and this plan line up.

## 0. Rules for every ticket

- Model: Sonnet. A ticket that hits an open design question stops and escalates to the Coordinator with a recommendation and a default.
- Gate after each milestone, with real output shown before the next starts: `pnpm typecheck && pnpm lint && pnpm test`. The root currently has `type-check` and `lint` but no `test` task, so M1 adds root `typecheck` (alias of `type-check`) and `test` scripts and a turbo `test` task.
- Lint is Biome (already the repo standard), not ESLint as in the brief. `packages/config` already holds shared presets; Tailwind presets are added there in M1.
- No Vercel, Supabase, Express or Stripe anywhere in code, config, env or docs. Check with a grep gate in CI (M6).
- No secrets in the repo. `.dev.vars.example` carries names with placeholders (`YOUR_PADDLE_API_KEY`). Secrets and deploys are Dan's (section 4).
- Small, reversible commits, one concern each, imperative messages. Commit before handoff. Production deploys, live Paddle and anything external need Dan's go.
- One owner per file. Shared files: root `package.json`, `pnpm-workspace.yaml`, `turbo.json`, `tsconfig.base.json`, `biome.json` (M1 only), `packages/billing/package.json` and `src/index.ts` (M1 only; later tickets add files, not edits to those two). Exports map for `@temenara/billing` is created in M1 with subpaths `./plans`, `./entitlements`, `./config`, `./paddle`, `./webhook`.
- Plugins (`temenara-starter/`, `temenara-practice/`) and `services/mcp` are not touched by M-tickets. MCP changes are the X-tickets in section 3.

## 1. Milestones and tickets

### M1 Scaffold and an empty Worker (one thread, serial)

| | |
|---|---|
| Objective | Create `apps/web` (Next.js, OpenNext, Tailwind, shadcn/ui), empty `packages/{billing,auth,db,ui}`, root scripts and CI, and deploy an empty app to a preview URL |
| Files owned | root `package.json`, `pnpm-workspace.yaml`, `turbo.json`, `tsconfig.base.json`, `biome.json`, `.github/workflows/ci.yml`, `apps/web/**`, `packages/{billing,auth,db,ui}/**` (scaffold only), `packages/config/**` |
| Not to touch | `apps/app/**`, `apps/site/**`, `services/**`, plugin folders, `docs/**` |
| Skills | `/cloudflare:frameworks-on-cloudflare`, `/cloudflare:workers-best-practices`, `/cloudflare:wrangler` (or `/cloudflare:cf-cli` if Dan has migrated), `/ultrapowers-dev:nextjs-patterns`, `/ultrapowers-dev:tailwind-patterns`, `/ultrapowers-dev:typescript-best-practices` |
| Deliverables | `apps/web` on Next.js 16 with `proxy.ts` OR Next.js 15 latest minor with `middleware.ts`, whichever builds on the pinned `@opennextjs/cloudflare` (record the choice and versions in `apps/web/README.md`); `open-next.config.ts` with `defineCloudflareConfig()` and `dangerous.headersAndCookiesPriority` documented but unset until M2 proves the need; `wrangler.jsonc` with `nodejs_compat`, compatibility date `2026-12-01`, assets binding, `preview` and `production` environments, route placeholders for `temenara.dusklabs.app`; scripts `dev`, `build`, `preview`, `deploy`, `db:migrate`; root `typecheck` and `test` scripts and turbo `test` task; package skeletons with the exports map above; `ci.yml` (install frozen, typecheck, lint, test, no deploy) |
| Spikes inside M1 | (a) `@paddle/paddle-node-sdk` imported in a route handler builds and runs under `wrangler dev` with `nodejs_compat`; if not, record it and use `fetch` against `api.paddle.com` in `packages/billing/src/paddle/client.ts`. (b) Worker gzip size, must stay under 10 MiB. (c) Whether `proxy.ts` builds with the pinned adapter |
| Verify | `pnpm install --frozen-lockfile && pnpm typecheck && pnpm lint && pnpm test` green; `pnpm --filter @temenara/web build` green; `pnpm --filter @temenara/web preview` serves `/` locally; `wrangler deploy --dry-run` prints size. Preview deploy needs Dan (section 4) |
| Needs Dan | `CLOUDFLARE_API_TOKEN` and account id as GitHub secrets, the `temenara.dusklabs.app` custom domain, a go for the first preview deploy |

### M2 D1 and WorkOS (three parallel tickets after M1)

| Ticket | Objective | Files owned | Verify |
|---|---|---|---|
| M2a Database | Drizzle schema for `users`, `customers`, `subscriptions`, `transactions`, `entitlements`, `webhook_events`, `trials`, `discount_grants` (`billing-architecture.md` section 10); first migration; typed query helpers (`upsertUser`, `getEntitlementRows`, `insertWebhookEvent`, `countFoundingRedeemed`); `drizzle.config.ts` with `d1-http`; D1 binding `DB` | `packages/db/**`, `apps/web/wrangler.jsonc` (D1 block only, coordinate with M2b through the Coordinator) | Tests against a local D1 (Workers Vitest pool): unique `event_id` rejects a duplicate, PK on `(user_id,key)`, founding count query, `db.batch` rolls forward atomically. `wrangler d1 migrations apply DB --local` succeeds |
| M2b Auth | `packages/auth`: `requireUser()` (server), `getSessionUser()`, `verifyAccessToken(token)` (Web Crypto, WorkOS JWKS, issuer list from config, 10 minute JWKS cache, clock skew 60 s); `apps/web` routes `/login` (`getSignInUrl`, allow-listed `returnTo` only), `/callback` (`handleAuth`, upsert `users`), `/logout`; `proxy.ts` or `middleware.ts` guarding `/account/*` and `/app/*`; `.dev.vars.example` | `packages/auth/**`, `apps/web/src/app/(auth)/**`, `apps/web/src/proxy.ts` or `middleware.ts` | Tests first for `verifyAccessToken`: valid, expired, wrong issuer, wrong signature, `alg: none`, unknown `kid`, JWKS fetch failure fails closed. Open redirect test: `returnTo=https://evil.example` is refused. Manual: sign in on a preview with a WorkOS test user, cookie is `Secure`, `/account` redirects when signed out |
| M2c Entitlement module | Pure `@temenara/billing/entitlements`: `PLANS`, capability matrix, `can()`, `limits()`, `effectivePlan(user, rows, trial, now)` with the status table in `billing-architecture.md` section 8. Move the capability list out of `services/mcp/src/entitlements.ts` (copy, do not edit the MCP) | `packages/billing/src/entitlements*`, `packages/billing/test/entitlements*` | Table-driven: every plan x capability, every Paddle status x date, trial expiry, past-due grace boundary at day 7, refund immediate downgrade. Generated matrix snapshot test |

Dependencies M2b needs Dan: WorkOS project, `WORKOS_CLIENT_ID`, `WORKOS_API_KEY`, `WORKOS_COOKIE_PASSWORD`, redirect URI registered (`http://localhost:3000/callback` and the preview URL).

### M3 Pricing and inline checkout (two parallel tickets after M1; M3b needs M2b)

| Ticket | Objective | Files owned | Verify |
|---|---|---|---|
| M3a Billing core | `plans.ts`, `config.ts` (schema, fail closed, token prefix vs environment, id patterns), Paddle client wrapper (`createTransaction`, `createPortalSession`, `listSubscriptions`), discount picker `pickDiscount(user, grants, foundingRemaining)` (trainee over founding over none), price-preview helper types | `packages/billing/src/{plans,config,discounts}.ts`, `packages/billing/src/paddle/**`, tests | Tests first: unknown `priceId` rejected, sandbox token with production env rejected, `pri_` from the wrong environment rejected, trainee beats founding, founding stops at 100, no discount when none eligible. Paddle calls tested with recorded fixtures and a fake `fetch`, never the network |
| M3b Web pricing and checkout | `/pricing` with monthly or yearly toggle and `Paddle.PricePreview()`; `use-paddle.tsx` (initialise once, open by `transactionId`, overridable `checkout.settings`); order summary and product detail components reading `checkoutData`; `POST /api/checkout/transaction` (validates plan and interval, picks discount, creates transaction with `custom_data.workos_user_id`); `POST /api/trial/start` (one trial per user and per lower-cased email, 14 days); `/account?checkout=success` waiting state; shared UI primitives in `packages/ui` | `apps/web/src/app/pricing/**`, `apps/web/src/app/api/checkout/**`, `apps/web/src/app/api/trial/**`, `apps/web/src/hooks/use-paddle.tsx`, `apps/web/src/components/checkout/**`, `packages/ui/**` | Component tests for the toggle and summary; route tests: 401 when signed out, 400 for unknown plan, never reads a price or discount from the browser. Sandbox run by Dan or with sandbox keys: pricing renders localised prices, inline checkout opens and completes with card 4242 4242 4242 4242, CVC 100, any future expiry |

Needs Dan: Paddle sandbox account, client-side token (`test_`), API key (Subscription write, Transaction read, Customer read, plus Transaction write for creating transactions, check exact permission names in the dashboard), catalogue created (Dan, or a thread using Paddle's sandbox MCP once connected), sandbox website approval is automatic, Paddle default payment link set to the checkout page.

### M4 Webhook, entitlements and account (three tickets after M2a, M2c, M3a)

| Ticket | Objective | Files owned | Verify |
|---|---|---|---|
| M4a Webhook logic | `verifySignature` (Web Crypto, constant time, 300 s tolerance), event router, handlers per `billing-architecture.md` section 7, `grantEntitlements` interface plus D1 implementation, orphan handling | `packages/billing/src/webhook/**`, `packages/billing/src/fulfilment.ts`, tests with fixtures | Tests first: bad signature, missing header, stale `ts`, future `ts`, two `h1` values, tampered body, duplicate `event_id` ignored, out-of-order event ignored, orphan stored not applied, refund adjustment downgrades, past-due grace, cancel at period end keeps access until the boundary, `transaction.completed` before `subscription.created` still converges |
| M4b Routes and account | `POST /api/webhook` (raw body, 200 fast, 500 to retry), `GET /api/entitlements` (Bearer, D1 only, `Cache-Control: private, no-store`), `/account` (plan card, trial and discount state, subscriptions and transactions from D1 read-only, "Manage billing" through a portal session), security headers and CSP, CORS closed | `apps/web/src/app/api/{webhook,entitlements,billing}/**`, `apps/web/src/app/account/**`, `apps/web/next.config.*` (headers only) | Route tests: webhook 400 on bad signature, 200 on duplicate, entitlements 401 without or with a bad token, 200 with a valid test token and the right capabilities for each plan. Sandbox end to end: checkout then `transaction.completed` reaches D1 and `/account` shows the subscription; replay of the same delivery changes nothing |
| M4c Rate limiting | Decide and implement rate limits for `/api/webhook`, `/api/entitlements`, `/login`, `/callback` and later MCP routes: Cloudflare WAF rate-limiting rules or the Workers rate-limit binding, whichever current docs recommend for Workers (read them first; unverified here) | `apps/web/wrangler.jsonc` (limits block), `docs/runbooks/rate-limits.md` (drafted in M6), WAF rule list in the ticket handoff | Documented limits per route; a load test of `/api/entitlements` shows 429 beyond the limit on preview. WAF rules in the zone need Dan or an API token with that scope |

Gate after M4: webhook idempotency, signature, price allow-list, open-redirect and entitlements-auth tests all green. Dan reviews before any live Paddle step.

### M6 Docs, CI and go-live (after M4)

| | |
|---|---|
| Objective | A fresh clone can go from nothing to a deployed sandbox app by following the docs; CI deploys on manual approval only |
| Files owned | `docs/setup.md`, `docs/runbooks/**`, `docs/go-live.md`, `.github/workflows/{ci,deploy}.yml`, root `README.md` billing section, `apps/web/README.md` |
| Deliverables | Setup (Paddle sandbox steps from Dan's brief, minus iOS and Apple team id; WorkOS steps; secrets with `wrangler secret put`; `.dev.vars`); runbook (webhook replay, orphan events, failed migration, rotate Paddle and WorkOS secrets, grant a trainee discount, find a user's entitlement, refund handling); troubleshooting checklist (token prefix vs environment, `pri_` ids per environment, domain approved, webhook URL and secret, migrations applied, `wrangler tail` clean, console free of Paddle.js errors); go-live checklist following Paddle's (live products and prices, live token and key, domain approval and verification, Apple Pay domain file at `/.well-known/apple-developer-merchantid-domain-association` if Apple Pay is offered, Paddle Retain for failed-payment recovery, apply migrations to production, secrets swap); `deploy.yml` (manual dispatch, environment protection, lint, typecheck, test, `wrangler d1 migrations apply`, `wrangler deploy`); grep gate that fails CI on `vercel`, `supabase`, `express` and `stripe` in code, config and docs (excluding `docs/specs` history and this plan's own deny-list entry) |
| Verify | `pnpm typecheck && pnpm lint && pnpm test`; a second person or fresh-clone dry run of `docs/setup.md` up to the preview deploy; the grep gate runs green |
| Needs Dan | Environment protection rules in GitHub, every production secret, the live go |

Not a milestone, listed so it is not lost: **A-port** moves the 12 mock screens of `apps/app` into `apps/web` under `/app/*` (React Router to App Router), replaces the mock integration entry named "Stripe" with a neutral accounting entry (the app mock still shows a payment-status integration), then moves `apps/app` to `_to_delete/` and updates `monorepo.md`. It starts after M4 and has one owner.

## 2. Order and parallelism

```
M1 -> M2a, M2b, M2c (parallel)
M1 -> M3a (parallel with M2)
M2b + M3a -> M3b
M2a + M2c + M3a -> M4a -> M4b ; M4c anytime after M1
M4b -> M6 ; M4b -> A-port
```
Model and effort: all Sonnet. The Coordinator decides the two judgement points (OpenNext `proxy.ts` vs `middleware.ts` after M1, and the MCP auth spike S2).

## 3. MCP tickets (X-series, own `services/mcp/**` and `packages/auth/**` read-only)

The scaffold (c31db51) uses stateless `createMcpHandler` with `OAuthResourceServer`, local stand-ins `src/entitlements.ts` and `src/registry.ts`, and trusts the `plan` claim in the token. The billing design changes three things: AuthKit is the authorisation server, plan comes from D1, and some stored-data tools are removed. These tickets run after the scaffold thread has closed, one owner for `services/mcp/**` at a time.

| Ticket | Objective | Depends | Verify |
|---|---|---|---|
| S2 Spike: WorkOS as MCP authorisation server | With AuthKit's OAuth enabled (dynamic client registration on), can Claude Code, Cowork and Chat connect to a test Worker that only serves `/.well-known/oauth-protected-resource` and verifies the JWT? Record which surfaces work, token claims, issuer, JWKS URL | M2b started, WorkOS project from Dan | Table of surface x outcome. If Chat or Cowork fail, fall back to `workers-oauth-provider` with WorkOS as the identity step, and tell the Coordinator |
| X1 Shared entitlements | Replace `src/entitlements.ts` with `@temenara/billing/entitlements`; keep the capability names the scaffold already uses; delete the stand-in and its duplicate tests; matrix test compares tools to the shared matrix | M2c | `pnpm --filter @temenara/mcp test` green; no capability string exists in two places |
| X2 Auth swap | Replace `OAuthResourceServer` and `AUTH_SERVER_URL` with `verifyAccessToken` (both issuers), protected-resource metadata, 401 with `WWW-Authenticate`; drop the `AUTH_SERVER` service binding TODO and the `services/mcp-auth` plan | S2, M2b | Tests: no token 401, bad token 401, token for another audience 403, valid token gives a principal with `accountId = users.id`. `AUTH_MODE=dev` stays for local use only and fails closed when unset |
| X3 Plan from D1 | `Principal.plan` comes from `effectivePlan()` over D1 rows read through the shared `DB` binding (60 second in-memory cache keyed by user), never from token claims | M2a, M2c, M4a | Test: changing an entitlement row changes the tool list for the next request after the cache expires; stale token with `plan: practice` but a Starter row gets Starter tools; D1 failure fails closed to Guest, not Practice |
| X4 Tool list and agent tiers | Remove `profile.get/put`, `reminders.*`, `cpd.ledger_add` and per-practice tables from the tool list and docs; keep compute tools stateless; add `temenara_agent_brief` (and `temenara://agents/<id>` resources) that returns an agent's operating brief by tier (`product-ladder.md` section 3A); extend the privacy contract test to every remaining schema | X1, Coordinator go on agent tiers (B-11) | Matrix test generated from the shared package; guest cannot read a core brief, Starter cannot read a Practice brief, briefs contain no client data |
| X5 Rate limiting | Per-account and per-IP limits on `/mcp` and the OAuth metadata route, structured `rate_limited` result with retry seconds, numbers from `api-and-data.md` section 1 | M4c decision | Test: 121st request in a minute from one practice account returns `rate_limited` |

## 4. Dependencies

Allowed by Dan's brief (no further question needed): `next`, `react`, `react-dom`, `tailwindcss`, `shadcn/ui` and the packages it generates (`@radix-ui/*`, `class-variance-authority`, `clsx`, `tailwind-merge`, `lucide-react`; M1 lists the exact set it adds), `@paddle/paddle-js`, `@paddle/paddle-node-sdk` only if it runs under `nodejs_compat` (M1 spike), `@opennextjs/cloudflare`, `wrangler`, `@workos-inc/authkit-nextjs` with its peer `@workos-inc/node`, `drizzle-orm`, `drizzle-kit`, `turbo`, `typescript`, `@biomejs/biome`.

Already adopted by the MCP scaffold with the Coordinator's approval: `vitest`, `@cloudflare/vitest-plugin`, `zod`, `@cloudflare/workers-types`. Reuse the same versions in `apps/web` and packages.

Needs approval before use: `jose` (default: hand-written Web Crypto verifier in `packages/auth`, so no approval needed unless the verifier proves hard), `@testing-library/react` and `jsdom` or `happy-dom` for component tests (default: ask in M3b), any Paddle community library. Decision B-07 in `billing-architecture.md`.

## 5. What needs Dan, in order of when it blocks

| # | Item | Blocks |
|---|---|---|
| 1 | Answer decisions B-01 to B-10 and the agent-tier decision B-11 (defaults in the architecture doc and ladder) | Nothing until M3 |
| 2 | Cloudflare: API token (Workers edit, D1 edit; add WAF and DNS scopes only if the thread will make zone rules), account id, GitHub secrets, `temenara.dusklabs.app` custom domain on a zone in the Dusk State account, first preview deploy go | M1 deploy, M2 |
| 3 | WorkOS: project, redirect URIs, `WORKOS_CLIENT_ID`, `WORKOS_API_KEY`, generated `WORKOS_COOKIE_PASSWORD`, AuthKit domain with dynamic client registration for the MCP spike | M2b, S2 |
| 4 | Paddle sandbox account: API key, client token, catalogue (one product, two prices, two discounts), webhook destination pointing at the preview URL with the event list in `billing-architecture.md` section 7, secret | M3, M4 |
| 5 | Run `wrangler secret put` for each secret on preview and production. Threads never hold secret values | M4 deploys |
| 6 | Paddle live: business verification, website approval for `temenara.dusklabs.app` (a few days, dashboard only, no API), live catalogue, Apple Pay domain verification if offered | Go-live |
| 7 | Accountant on VAT and tax mode (B-04); solicitor on terms, privacy notice, "founding for life" and trainee wording; ICO fee check (`billing-architecture.md` section 9) | Taking money |
| 8 | Trainee proof process owner (B-10) and a note of who reviews | Trainee discount live |
| 9 | Approval to move `apps/app`, `_site-scaffold.tgz` and the stale lock folders to `_to_delete/` or delete them | Housekeeping |

## 6. Risks and fallbacks

| Risk | Fallback |
|---|---|
| OpenNext pinned release cannot build `proxy.ts` | Next.js 15 latest minor with `middleware.ts`; both are on the supported list |
| Paddle Node SDK does not bundle under `nodejs_compat` | `fetch` against `api.paddle.com` behind the same `PaddleClient` interface (about 5 methods) |
| Creating transactions server-side cannot do something checkout needs | Browser-opened checkout with webhook email cross-check, as in `billing-architecture.md` section 6 |
| `Paddle.Checkout.open({ transactionId })` inline mode misbehaves | Overlay mode for the same transaction |
| Chat or Cowork cannot complete AuthKit's MCP OAuth | Cloudflare `workers-oauth-provider` as the authorisation server with WorkOS as the sign-in step, original plan in `architecture.md` section 3 |
| Percentage founding discount does not land on exactly £9.00 | Use a dedicated founding price for GBP and keep the discount cap logic in D1 |
| Live domain approval slow | Submit the domain as soon as the preview is stable; sandbox work is not blocked |
| Fee base or VAT treatment differs from the estimates | Read sandbox payout totals in M3 and update `billing-architecture.md` section 4 |
