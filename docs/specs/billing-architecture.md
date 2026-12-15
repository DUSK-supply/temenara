# Billing, auth and web app: Paddle Billing, WorkOS and Next.js on Workers

Status: design for Dan's approval and Sonnet build tickets. Author: billing-plan thread (Opus). Date: 15 Dec 2026. Branch `claude/t01-move-plugin-into-temenara`.
Read with `billing-build-plan.md` (tickets), `architecture.md` (MCP and gating), `api-and-data.md` (tools, entitlement model), `product-ladder.md` (plans and pricing).
Source: Dan's message of 15 Dec 2026 (Paddle and WorkOS brief plus answers 1 to 3). Facts marked [V] were checked against current official docs on 15 Dec 2026 (sources in section 12). [U] means unverified, with a spike or ticket to settle it. iOS hosted checkout is out of scope (the Apple app is not roadmapped), see section 11.

## 0. Answer

1. **One Next.js app, `apps/web`, on Cloudflare Workers through OpenNext.** It carries pricing, inline checkout, `/account/*`, WorkOS sign-in, `POST /api/webhook` and `GET /api/entitlements`. It replaces the Vite mock in `apps/app` once its screens are ported. `apps/site` stays the static Astro marketing site on `temenara.dusk.solutions`; its pricing page links to `apps/web`. No `apps/checkout`.
2. **Use OpenNext now, not vinext.** Cloudflare's docs recommend vinext as the default for new Next.js apps, but vinext is beta, and WorkOS's own vinext example says `withAuth()` does not work in server components there [V]. Our account pages need exactly that. Revisit when vinext leaves beta. The switch costs little because all logic sits in `packages/*`.
3. **WorkOS AuthKit is the only identity system, and it is also the OAuth server for the MCP.** `services/mcp-auth` and `@cloudflare/workers-oauth-provider` are no longer needed. `services/mcp` publishes protected-resource metadata and verifies WorkOS-issued JWTs. This supersedes `architecture.md` section 3 (MCP auth). One account, one user id (the WorkOS user id) in site, app, MCP and billing.
4. **Paddle Billing replaces Stripe everywhere.** Paddle is merchant of record, so it collects and remits VAT and sales tax. One product, two prices, three discounts. Entitlements are computed from webhook state in D1 by one pure module in `packages/billing`, imported by `apps/web` and `services/mcp`.
5. **Server-created transactions for checkout.** The browser never supplies `workos_user_id`, a price id or a discount. The server creates the Paddle transaction with those values, and Paddle.js opens it by `transactionId`. This is a tamper-proof upgrade on the brief, which passed `customData` from the browser.
6. **Temenara stores no client data and no practice profile.** D1 holds account, billing, entitlement, trial, discount-eligibility and webhook tables, plus public legal and reference data. Practice data lives in the user's own Claude Project, Notion, accounting and cloud storage through connectors they own. Section 9.

## 1. Verified facts that drive the design

| Fact | Evidence |
|---|---|
| Cloudflare recommends vinext for new Next.js on Workers; vinext is beta, "not yet a drop-in replacement"; OpenNext is the path for existing apps or compatibility gaps | developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/ (modified 5 Nov 2026), github.com/cloudflare/vinext README [V] |
| `@opennextjs/cloudflare` supports all minors of Next.js 16 and the latest minor of 15; Node.js runtime; Worker size limit is 10 MiB gzip on Paid, 3 MiB on Free | opennext.js.org/cloudflare, github.com/opennextjs/docs [V] |
| OpenNext added Node middleware support (`proxy.ts`) with a self-contained bundle step in PR 1309; an older issue (1213) said it was unsupported, so check the pinned adapter version | github.com/opennextjs/opennextjs-cloudflare issues 1213, 1277, PR 1309 [V], exact release [U] |
| If `middleware` and handler both set cookies, OpenNext lets you choose which wins with `dangerous.headersAndCookiesPriority` in `open-next.config.ts` | issue 606, closed 13 Nov 2026 [V] |
| `@workos-inc/authkit-nextjs` uses `proxy.ts` on Next 16 and `middleware.ts` on 15 or lower, `handleAuth()` for the callback route, `WORKOS_COOKIE_PASSWORD` of 32+ characters, and works keyless (no `WORKOS_API_KEY`) as a PKCE public client | github.com/workos/authkit-nextjs README [V] |
| AuthKit sets `private, no-store` and `Vary: Cookie` on authenticated responses, so Cloudflare's CDN will not cache signed-in pages | same README, "CDN deployments" [V] |
| AuthKit access tokens have issuer `https://api.workos.com/user_management/<client_id>` (or your auth domain). That is **not** the AuthKit OAuth issuer used for MCP (`https://<subdomain>.authkit.app`), so token verification needs two issuer and JWKS pairs | README, `WORKOS_ISSUER` note [V] |
| WorkOS AuthKit acts as an OAuth 2.1 authorization server for MCP, with PKCE and dynamic client registration; the MCP server only serves `/.well-known/oauth-protected-resource`, returns 401 with `WWW-Authenticate`, and verifies JWTs against WorkOS JWKS | workos.com/docs/authkit/mcp, workos.com/blog/mcp-auth-developer-guide [V]. Whether Claude Chat and Cowork connectors complete this flow is [U] (spike S2) |
| `@paddle/paddle-node-sdk` has Cloudflare Workers exports since 2.5.1, uses native `fetch`, and its webhook helpers are async (Web Crypto). 3.0 needs Node 20 or later | PaddleHQ/paddle-node-sdk CHANGELOG and UPGRADING [V]. Bundling under `nodejs_compat` in our Worker is [U], proven in M1 |
| `nodejs_compat` is on by default for compatibility dates from 2026-08-04; we still list it explicitly | developers.cloudflare.com/workers/runtime-apis/nodejs/ [V] |
| Drizzle supports D1 with `drizzle-orm/d1`, `drizzle-kit` with `dialect: "sqlite"`, `driver: "d1-http"` for generate and push, and `db.batch()` for several statements in one call. No interactive transactions on D1, so atomic work uses `batch` | orm.drizzle.team docs via Context7 [V] |
| Paddle webhook signature: header `Paddle-Signature: ts=...;h1=...`, HMAC-SHA256 of `ts:rawBody` with the destination secret. SDK helpers enforce a 5 second tolerance by default. Dan's brief asks for 5 minutes, which we adopt (decision B-06) | developer.paddle.com/webhooks/about/signature-verification [V] |
| Cardless trials (`trial_period.requires_payment_method = false`) exist but are **public early access**: created only by API (not Paddle.js), no dashboard, portal or trial-email support yet | developer.paddle.com/build/trials/cardless-trials [V] |
| Discounts: `usage_limit` is an overall cap; `recur` with `maximum_recurring_intervals = null` recurs forever; a discount with `enabled_for_checkout = false` can only be applied by passing its id server-side. Fixed-amount discounts are per currency, percentage discounts work in every currency | developer.paddle.com discounts and prefill-checkout docs [V]; percentage precision to two decimals [U], settled in sandbox |
| Custom data on a checkout is stored on the transaction and copied to the subscription and its renewals | developer.paddle.com/build/transactions/custom-data [V] |
| Customer portal session API: `POST /customers/{id}/portal-sessions` returns authenticated links, optionally per subscription, for cancel, payment method and invoices | developer.paddle.com/build/customers/integrate-customer-portal [V] |
| Live checkout needs an approved domain (dashboard step, no API) and completed business verification; sandbox approves automatically. Fee published as 5% + 50 cents per transaction | developer.paddle.com/build/go-live-checklist, partners/embed-billing [V]. The fee base (gross or net of tax) is [U], read it from sandbox payout totals |

## 2. App topology

| | A. `apps/web` Next.js on OpenNext, replaces `apps/app`; `apps/site` stays Astro (recommended) | B. Everything Next.js, absorb `apps/site` | C. Keep `apps/app` as Vite SPA plus a Hono Worker for API |
|---|---|---|---|
| Apps to run | 2 web apps | 1 | 2 plus a Worker |
| Fit with Dan's brief | Exact (`apps/web`, WorkOS Next.js SDK, Paddle starter kit is Next.js) | Fits, but marketing pages become heavier | Diverges: no AuthKit Next.js helpers, rewrite of the starter kit |
| Marketing performance and SEO | Static Astro output stays untouched | Next.js on Workers is fine but adds bundle weight for no gain | Same as A |
| Paddle domain approval | Only the app domain opens checkout, so only that one needs approval | Same | Same |
| Worker size risk | Isolated to `apps/web` | Marketing joins the 10 MiB budget | Smallest |
| Cost of change | Port 12 mock screens from React Router to App Router | Port Astro pages too | Least porting, most new auth code |

Recommendation: **A**. It is the fewest moving parts that still matches the brief and keeps the approved marketing site as it is. Trade-off: two deployables and two sets of Wrangler config. `apps/site` pricing becomes static copy generated from `packages/billing` plan data at build time, with the buy button linking to `https://temenara.dusklabs.app/pricing`.

Webhook placement: **inside `apps/web`** (route handler), not a separate `services/billing` Worker.
- For: one deploy, one D1 binding, brief section C asks for `POST /api/webhook`, handler logic lives in `packages/billing` so moving it later is a one-file change.
- Against: a UI deploy and the webhook share a Worker, and a Next.js cold start is slower than a bare Worker. Paddle retries failed deliveries, so cold starts are safe; the handler returns 200 as soon as the event row and entitlement write are committed.
- Decision B-02: keep inside `apps/web` for v1. Move to `services/billing` only if the webhook needs its own limits or scaling. `services/billing` is therefore removed from `monorepo.md` for now.

`services/mcp` reads the same D1 database through its own binding (several Workers can bind one D1 database) and imports `@temenara/billing/entitlements` and `@temenara/auth`. It never calls `apps/web`. Migrations are owned by `packages/db` only and applied from CI.

KV: dropped from v1. `Paddle.PricePreview()` runs in the browser and needs no server cache. Add a `CACHE` binding only if a server-rendered price preview is built later.

`apps/app` retirement: a ticket after M4 ports the 12 mock screens into `apps/web` under `/app/*`, then moves `apps/app` to `_to_delete/` (listed, not deleted). Until then nobody edits `apps/app`.

## 3. Identity and sessions

- Web: `@workos-inc/authkit-nextjs`. Routes `/login`, `/callback` (`handleAuth`), `/logout`. `proxy.ts` (Next 16) or `middleware.ts` (Next 15) guards `/account/*` and `/app/*`. Build ticket M1 settles which one the pinned OpenNext release supports and records it. If `proxy.ts` fails on the pinned adapter, use Next.js 15 latest minor with `middleware.ts`. Either is on the supported list [V].
- Mode: start with the full key (the brief lists `WORKOS_API_KEY` as a secret) because the webhook-free flows need no management calls but `getUser` and organisation features may come later. Keyless is a valid fallback if we decide to hold no WorkOS secret in `apps/web`.
- Canonical id: `workos_user_id` (`user_01...`). `users.id` in D1 is that id.
- API calls (entitlements, later the iOS app or other clients): `Authorization: Bearer <WorkOS access token>`. `packages/auth` exports `verifyAccessToken(token)` using Web Crypto and the WorkOS JWKS (`https://api.workos.com/sso/jwks/<client_id>`). Check `iss`, `aud` where present, `exp`, `nbf`. JWKS cached in memory per isolate for 10 minutes. [U] the exact JWKS URL and claim names: confirm in M2 against the WorkOS docs before coding.
- MCP: `verifyAccessToken` accepts a second issuer for tokens minted by the AuthKit OAuth flow (`https://<subdomain>.authkit.app`, JWKS `.../oauth2/jwks`) [V]. The MCP tool handler maps `sub` to `users.id` and then reads D1.
- Library note: `jose` is a dependency of the WorkOS SDK, but it is not on Dan's allowed list. M2 may import it only after approval; the default is a small Web Crypto verifier in `packages/auth` (about 60 lines, testable). Decision B-07.

## 4. Paddle catalogue and plan mapping

Plans seen by the product: Guest (no account), Starter (free WorkOS account), Practice (paid). Only Practice exists in Paddle.

| Product plan | Paddle object | Notes |
|---|---|---|
| Guest | none | No account, no identity |
| Starter | none | A WorkOS account and a `users` row. No Paddle customer until upgrade |
| Practice monthly £14 | Product `Temenara Practice` (`pro_`), price `month`: GBP 14.00, recurring monthly | Set `tax_mode` so the customer sees £14 all in (decision B-04) |
| Practice annual £140 | Same product, price `year`: GBP 140.00, recurring yearly | Two months free |
| 14-day trial, no card | **No Paddle object in v1.** App-managed trial in D1 (`trials` table), effective plan `practice_trial` | Paddle cardless trials are early access with no portal or email support (section 1). Revisit when generally available (decision B-03) |
| Founding £9 a month for life, first 100 | Discount `Founding member`: percentage, about 35.71% off, `recur: true`, `maximum_recurring_intervals: null` (forever), `usage_limit: 100`, restricted to the monthly price, `enabled_for_checkout: false` | Percentage so it works for localised currencies; fixed amounts are per currency. Verify the rounded GBP result is exactly £9.00 in sandbox (B-05). Monthly only; no annual founding rate unless Dan asks |
| Trainee 50% | Discount `Trainee`: percentage 50, `recur: true`, forever, restricted to both prices, `enabled_for_checkout: false` | Applied server-side only when `discount_grants` has a verified trainee row. Proof is manual (below) |
| Later: Practice Plus about £24 | Second product `Temenara Practice Plus` | Not v1; the entitlement map already allows more than one product |

Rules
- Paddle allows one discount per transaction. Trainee beats founding (a lower price, and it must not burn a founding place). The server picks: trainee if verified, else founding while places remain, else none.
- Founding places: D1 counts `discount_grants` of kind `founding` that reached `subscription.created`. Paddle's `usage_limit` of 100 is the hard backstop; the app stops offering the discount at 100 and shows a plain "founding places are full".
- "For life" means while the subscription continues. If someone cancels and resubscribes, the discount does not follow unless Dan grants it. Terms and pricing page must say so (flag for the solicitor, W3).
- Trainee proof: a short form on the site, reviewed by Dan (or a delegate), who then sets `discount_grants.verified_at` and an expiry of 12 months. M4 ships the table and a runbook SQL snippet for the grant; an admin screen is later. Re-verification at expiry: the discount is removed from the subscription at the next renewal through the Paddle API (ticket after M4).
- Approved pricing already includes "14-day trial with no card" and "founding rate for the first 100 practices". Nothing changes for the user.

Estimated unit economics per paying practice (estimate, not measured). Assumes prices include 20% UK VAT, and the 5% + 50p fee applies to the gross charge. Read real payout totals from sandbox in M3 before relying on these.

| Price paid | VAT inside | Net of VAT | Paddle fee | Approx payout |
|---|---|---|---|---|
| £14.00 monthly | £2.33 | £11.67 | £1.20 | about £10.47 |
| £140.00 yearly (£11.67 a month) | £23.33 | £116.67 | £7.50 | about £109.17 a year, £9.10 a month |
| £9.00 founding | £1.50 | £7.50 | £0.95 | about £6.55 |
| £7.00 trainee | £1.17 | £5.83 | £0.85 | about £4.98 |

If Dan prefers prices shown excluding VAT, the customer pays £16.80 and the payout is about £12.80. That is decision B-04 and it needs the accountant, not me. Merchant-of-record means Paddle, not DUSK, files VAT on these sales, which is a real saving, but confirm with an accountant.

## 5. Price and config single source of truth

`packages/billing/src/plans.ts` is the only place plan names, prices shown and Paddle ids are read.

```
type PlanKey = "practice";            // paid plans that exist in Paddle
type Interval = "month" | "year";
plans: { practice: { productKey, prices: { month: PriceRef, year: PriceRef } } }
PriceRef = { logicalKey: "practice.month", displayPence: 1400 }  // display only
```

- Paddle ids come from config, never from components. `packages/billing/src/config.ts` parses `env` with a schema and fails closed: `NEXT_PUBLIC_PADDLE_ENV` must be `sandbox` or `production`; `NEXT_PUBLIC_PADDLE_CLIENT_TOKEN` must start `test_` in sandbox and `live_` in production; every `pri_`, `pro_` and `dsc_` id must match the pattern. Sandbox and live ids never mix.
- Variables (public ones in `wrangler.jsonc`, per environment `preview` and `production`):
  `NEXT_PUBLIC_PADDLE_ENV`, `NEXT_PUBLIC_PADDLE_CLIENT_TOKEN`, `NEXT_PUBLIC_APP_URL`, `NEXT_PUBLIC_WORKOS_REDIRECT_URI`, `PADDLE_PRODUCT_PRACTICE`, `PADDLE_PRICE_PRACTICE_MONTH`, `PADDLE_PRICE_PRACTICE_YEAR`, `PADDLE_DISCOUNT_FOUNDING`, `PADDLE_DISCOUNT_TRAINEE`.
- Secrets (`wrangler secret put`, local `.dev.vars`, never committed): `PADDLE_API_KEY`, `PADDLE_NOTIFICATION_WEBHOOK_SECRET`, `WORKOS_API_KEY`, `WORKOS_CLIENT_ID`, `WORKOS_COOKIE_PASSWORD`.
- Removed from the brief: `NEXT_PUBLIC_BUNDLE_IDENTIFIER`, `NEXT_PUBLIC_APP_REDIRECT_URL`, `APPLE_TEAM_ID` (iOS out of scope). `WORKOS_CLIENT_ID` is not secret, but the brief lists it as a secret; keep it a secret binding for simplicity.
- Bindings: D1 `DB`. No KV in v1.
- `.dev.vars.example` lists every name with placeholders such as `YOUR_PADDLE_API_KEY`.
- Entitlement map in `packages/billing/src/entitlements.ts`, config-driven:

```
productEntitlements: { [logicalProductKey]: { key: "practice", capabilitiesFromPlan: "practice" } }
```
  The map is keyed by the logical product key, resolved to a Paddle `pro_` id through config. Adding Practice Plus later is one config row and one matrix row.

## 6. Checkout flow (web, desktop and mobile web)

All of it runs on one responsive page. Paddle has no desktop SDK, so "desktop" means this same web checkout [V].

1. `/pricing` (public, in `apps/web`): three columns (Guest note, Starter free, Practice), monthly or yearly toggle, localised prices from `Paddle.PricePreview()`, fallback to the GBP display price if the call fails. A visible `discountId` is never passed from the browser.
2. User clicks "Start Practice". If not signed in, send to `/login?returnTo=/pricing?plan=practice.year` (allow-listed return paths only).
3. Browser calls `POST /api/checkout/transaction` with `{ plan: "practice", interval }`. Server: `requireUser()`, validates `plan` and `interval` against `plans.ts`, picks the discount (section 4), creates a Paddle transaction through the API with `items`, `customer` (email from WorkOS), `custom_data: { workos_user_id }`, `discount_id`, returns `{ transactionId }`.
4. Browser calls `Paddle.Checkout.open({ transactionId, settings })` through one hook, `use-paddle.tsx`. Inline mode with `frameTarget`; settings are overridable by props. Order summary and product detail components read `checkoutData` from the Paddle.js `eventCallback` ([V] event model, same as the starter kit).
5. Success: redirect to `/account?checkout=success`. The page shows "payment received, finishing set up" until the webhook has written the entitlement (poll `/api/entitlements` every 2 seconds for up to 30 seconds), because the webhook is the only thing that grants access.
6. Fallback if creating the transaction on the server turns out not to support something we need [U, M3 proves it in sandbox]: open the checkout with `items`, `customer.email` and `customData` from the browser, and let the webhook accept the link only when the Paddle customer email equals the WorkOS email. This is weaker and used only as a fallback.

Entry point for trial users: `/account` shows "Your Practice trial ends on <date>" with the same button.

## 7. Webhook and entitlement writer

`POST /api/webhook` (Next.js route handler, Node runtime, `export const dynamic = "force-dynamic"`).

1. Read the raw body once (`await request.text()`). Never parse before verifying.
2. Verify `Paddle-Signature` in `packages/billing/src/webhook/verify.ts`: parse `ts` and every `h1`, compute HMAC-SHA256 of `${ts}:${rawBody}` with Web Crypto, constant-time compare against each `h1`, reject if `|now - ts|` is over 300 seconds. Bad or missing signature returns 400, stale returns 400, no body echo. Tolerance is a constant with a test (decision B-06).
3. Parse JSON, validate `event_id`, `event_type`, `occurred_at`.
4. In one `db.batch([...])`: insert into `webhook_events` (`event_id` unique); if the insert conflicts, return 200 and stop (duplicate). Then run the handler and commit its writes in the same batch. Anything that throws before commit returns 500 so Paddle retries; the unique insert is part of the same batch so a retry is not treated as a duplicate.
5. Handlers (pure functions returning a list of statements, tested without a Worker):

| Event | Action |
|---|---|
| `customer.created`, `customer.updated` | Upsert `customers` (paddle id, email); link to a user only if `custom_data.workos_user_id` exists on a later event |
| `transaction.created` | Insert `transactions` row if the customer is known |
| `transaction.completed` | Update status, subscription id, invoice id and number, `billed_at`; upsert entitlement via `grantEntitlements(userId, items)` |
| `transaction.payment_failed` | Record on the subscription row; no revocation (Paddle dunning decides) |
| `subscription.created`, `.updated`, `.activated`, `.resumed` | Upsert `subscriptions`, map `status` and `scheduled_change`, set `entitlements.valid_until` from the billing period end |
| `subscription.past_due` | Status `past_due`, grace window from `occurred_at` |
| `subscription.paused`, `subscription.canceled` | Mark; access ends at `canceled` or at the period end shown in `scheduled_change` |
| `adjustment.updated` (refund or chargeback approved) | Immediate downgrade to Starter, retained for 30 days as per `api-and-data.md` section 3 |

   Added to the brief's list: `subscription.activated`, `.past_due`, `.paused`, `.resumed`, `adjustment.updated`. If any is unwanted the destination can subscribe to all events, which Paddle supports.
6. Out-of-order protection: each handler compares `occurred_at` with the stored `updated_at` and ignores older events, as Paddle's access-provisioning guide advises [V].
7. Identity resolution order: `custom_data.workos_user_id` (trusted because the server set it, section 6) then `customers.paddle_customer_id`. If neither resolves, store the event as `orphan` and log a structured warning. Never create a user from a webhook.
8. `grantEntitlements(userId, items)` is an interface in `packages/billing/src/fulfilment.ts` with one implementation (D1). A RevenueCat adapter slot is documented, not built.
9. Rate limiting, security headers and CORS: Cloudflare rules for `/api/webhook`, `/api/entitlements` and auth routes, and a strict header set in `next.config` (CSP allowing `cdn.paddle.com`, Paddle checkout frames and WorkOS). `/api/entitlements` allows no cross-origin by default. M4 records exact rules.

## 8. Entitlements consumed by web and MCP

- `packages/billing/src/entitlements.ts` is pure (no Paddle SDK, no D1 import) and exported as `@temenara/billing/entitlements`:
  `effectivePlan(user, entitlementRows, trial, now) -> Plan`, `can(plan, capability)`, `limits(plan)`, the plan-to-capability matrix.
- `services/mcp` imports only this subpath, so its bundle stays small and nothing Paddle-specific enters the MCP.
- `GET /api/entitlements`: Bearer WorkOS access token, `verifyAccessToken`, reads D1 only, returns
  `{ "version": 1, "plan": "practice", "capabilities": ["mcp.legal.fetch", "..."], "limits": { "legalBodies": 8 }, "trialEndsAt": null, "validUntil": "2026-01-15T00:00:00Z" }`.
  `Cache-Control: private, no-store`. 401 for a missing or invalid token. 429 from the rate rule.
- Plan names and 7-day past-due grace follow `api-and-data.md` section 3. Paddle status mapping:

| Paddle state | Effective plan |
|---|---|
| no subscription, trial row not expired | `practice_trial` |
| `trialing` (only if cardless trials are adopted later) | `practice_trial` |
| `active` | `practice` |
| `active` with `scheduled_change.action = cancel` | `practice` until `scheduled_change.effective_at`, then `practice_cancelled` |
| `past_due` | `practice_past_due` for 7 days, then `starter` |
| `paused` | `starter` |
| `canceled` | `practice_cancelled` (read-only 30 days), then `starter` |
| refund or chargeback adjustment approved | `starter` at once |
| signed-in user, nothing else | `starter` |
| no account | `guest` |

## 9. Data stance, BYO integrations and regions (answer to Dan's point 3)

Principle: **Temenara stores nothing about clients and nothing about practice contents.** Client references are IDs (`IND-000`, `CPL-000-A/B`) and initials inside the user's own tools. This removes the per-practice encrypted D1 design and the envelope encryption package from the plan.

What Temenara does hold
- `users`, `customers`, `subscriptions`, `transactions`, `entitlements`, `webhook_events`, `trials`, `discount_grants` (section 10). Personal data limited to email, WorkOS id and billing references. Paddle is merchant of record and holds payment data.
- Public data: the legal-sources registry, fetched public documents, reference tables (tax dates, MTD calendar), diffs. Not personal data.
- Operational: audit log (who, what, when, no content), usage counters.

What moves to the user
- Practice profile, CPD log, reminders, renewals, waiting list, invoices. They live in the user's Claude Project files and, optionally, their Notion, accounting package, cloud storage or own database, reached through connectors the user authorises in their own Claude account. Temenara never holds those OAuth tokens. The plugin's `CONNECTORS.md` and the setup interview already ask which they use.
- Consequences for the earlier spec: tools `temenara_profile_get`, `temenara_profile_put`, `temenara_reminders_*` and `temenara_cpd_ledger_add` are removed. `temenara_cpd_ledger_report`, `temenara_renewals_scan`, `temenara_waitlist_score`, `temenara_capacity_scan` and `temenara_reconcile_match` stay as **stateless compute**: the skill passes the data in (IDs, dates, amounts, no names), the server returns results and keeps nothing. Reminders are delivered by scheduled tasks in the user's own Claude, or by their calendar and Notion.

Answer to "is there a free, seamless UK storage solution?"
1. **Not storing is the free, seamless one.** BYO connectors cost Temenara nothing, keep data in the user's own UK or other tenant, and need no registration beyond what Temenara already needs for accounts. This is the default.
2. **A Temenara-hosted store is not free of obligation.** Cloudflare D1 and R2 offer an `eu` jurisdiction and location hints (for example western Europe, Oceania, North America), not a UK-only guarantee (see `architecture.md` section 8; re-confirm in spike S7). A UK-only managed database exists elsewhere, but adds a vendor and a cost; do not pick one until paying users ask.
3. **Region selection later.** If popularity justifies storing anything, add a `data_region` choice (`eu`, `us`, `ca`, `au`) at account creation, one D1 database per region, with the ICO, UK GDPR, and each target law checked then (US state laws, PIPEDA, Australian Privacy Act, EU GDPR). Do not add the column or the databases now. This is a future migration.
4. **Registration heads-up.** Temenara is already a controller for account emails and billing references, so the ICO data protection fee and a privacy notice are likely needed before charging anyone, not only when client data arrives. Confirm on the ICO self-assessment. Not legal advice.

SP-05 in `product-ladder.md` is reworded accordingly: DPA and DPIA are required before any client-identifying data is stored; account data needs a privacy notice and the ICO fee check now.

## 10. D1 schema (Drizzle, SQLite dialect)

First migration follows brief section D, plus the three small additions the pricing needs. Types are SQLite. IDs are Paddle or WorkOS ids as text. Times are ISO UTC text. Money is integer minor units as a string from Paddle, stored as integer.

| Table | Columns | Notes |
|---|---|---|
| `users` | `workos_user_id` pk, `email`, `created_at`, `updated_at` | Created on first sign-in (upsert in `/callback`) |
| `customers` | `paddle_customer_id` pk, `user_id` fk, `email`, `created_at` | One user, one Paddle customer |
| `subscriptions` | `id` pk, `customer_id` fk, `user_id` fk, `status`, `price_id`, `product_id`, `current_period_end`, `scheduled_change` (json text), `discount_id`, `updated_at` | `updated_at` is the last applied `occurred_at` |
| `transactions` | `transaction_id` pk, `user_id` fk, `subscription_id`, `status`, `amount`, `currency_code`, `invoice_id`, `invoice_number`, `occurred_at`, `billed_at` | Amounts for display only, never for entitlement |
| `entitlements` | `user_id`, `key`, `active`, `valid_until`, `grace_until`, `source`, `source_event_id`, `updated_at`; pk (`user_id`, `key`) | Key `practice` in v1. Capabilities expand from the matrix in code |
| `webhook_events` | `event_id` pk, `type`, `occurred_at`, `received_at`, `processed_at`, `status` (processed, duplicate, orphan, failed) | Unique `event_id` is the idempotency guard |
| `trials` (new) | `user_id` pk, `started_at`, `ends_at`, `source` | One per user. Anti-abuse: also unique on lower-cased email |
| `discount_grants` (new) | `id` pk, `user_id`, `kind` (founding, trainee), `paddle_discount_id`, `granted_at`, `verified_at`, `expires_at`, `redeemed_at` | Founding count is `kind='founding' AND redeemed_at IS NOT NULL` |

Indexes: `customers(user_id)`, `subscriptions(user_id)`, `subscriptions(customer_id)`, `transactions(user_id, occurred_at)`, `entitlements(user_id)`, `discount_grants(kind, redeemed_at)`.
Migrations: numbered Drizzle SQL files in `packages/db/migrations`, applied with `wrangler d1 migrations apply` from CI, forward-only, each with a rollback note. Atomic multi-statement work uses `db.batch()`. Legal registry tables from `api-and-data.md` section 4 arrive with the MCP tickets (B-series), in later migrations, owned by the same package.

## 11. Out of scope

- iOS hosted checkout, `apps/checkout`, AASA, universal links, Swift snippets, `NEXT_PUBLIC_APP_REDIRECT_URL`. The Apple app is not roadmapped. A single sentence in the future docs may say "Paddle hosted checkout for an iOS app is a future option, see Paddle's mobile web payments starter kit".
- RevenueCat (adapter slot only), native StoreKit, in-app subscription management beyond the Paddle customer portal.
- In-app cancel, pause and resume. Use portal links first (`POST /customers/{id}/portal-sessions` with `subscription_ids`); add screens only if users ask.
- Practice Plus, seats, and any second product.

## 12. Decisions needing Dan or the Coordinator

| ID | Decision | Recommendation | Default if no answer |
|---|---|---|---|
| B-01 | OpenNext now, vinext later | Accept | OpenNext |
| B-02 | Webhook inside `apps/web` for v1 | Accept | Inside |
| B-03 | App-managed 14-day trial instead of Paddle cardless trial | Accept | App-managed |
| B-04 | Prices tax inclusive (customer sees £14) vs exclusive (£16.80) | Inclusive. Accountant to confirm VAT position | Inclusive |
| B-05 | Founding offer monthly only, percentage discount, cap 100 | Accept | Monthly only |
| B-06 | Webhook timestamp tolerance 5 minutes (Dan's brief) over Paddle SDK's 5 seconds | Accept 5 minutes | 5 minutes |
| B-07 | Dependencies the brief does not list (section 4 of `billing-build-plan.md`): vitest and zod are already adopted by the MCP scaffold; `jose` and component-test libraries are not | Keep vitest and zod, hand-roll the JWT verifier, ask for test libraries in M3b | As recommended |
| B-08 | WorkOS AuthKit as the MCP authorisation server, drop `services/mcp-auth` | Accept, verify in spike S2 | Accept |
| B-09 | Remove stored profile, reminders and CPD ledger from the server; BYO | Accept (matches Dan's point 3) | Remove |
| B-10 | Trainee proof process: manual review by Dan or a delegate | Accept | Manual |

## 13. Sources (checked 15 Dec 2026)

- Cloudflare, Next.js on Workers (vinext): developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/; vinext README github.com/cloudflare/vinext.
- OpenNext Cloudflare: opennext.js.org/cloudflare; github.com/opennextjs/opennextjs-cloudflare (issues 606, 1213, 1277, PR 1309).
- WorkOS AuthKit Next.js: github.com/workos/authkit-nextjs (README, `examples/vinext`); WorkOS MCP auth: workos.com/docs/authkit/mcp, workos.com/blog/mcp-auth-developer-guide.
- Paddle: developer.paddle.com/llms.txt, kapa search endpoint results for webhooks, discounts, cardless trials, custom data, customer portal, go-live checklist; Node SDK repository `PaddleHQ/paddle-node-sdk` (CHANGELOG, UPGRADING).
- Drizzle: orm.drizzle.team (D1 get started, drizzle-kit, batch API) via Context7.
- Cloudflare Node.js compatibility: developers.cloudflare.com/workers/runtime-apis/nodejs/.
