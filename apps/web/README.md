# @temenara/web

Temenara web app: Next.js on Cloudflare Workers through OpenNext. **M1 scaffold**: an empty home page and `/api/health`. Nothing is deployed and no Cloudflare resources exist. Plan: `docs/specs/billing-build-plan.md`; design: `docs/specs/billing-architecture.md`.

## Versions and choices (recorded 15 Dec 2026)

| Item | Choice |
|---|---|
| Next.js | 16.5.2 (App Router). `next build` uses Turbopack. |
| Adapter | `@opennextjs/cloudflare` 1.21.0; its worker already bundles the Next 16 `proxy.ts` handler, so M2b can use `src/proxy.ts` (not yet exercised: no proxy file exists in M1). |
| Wrangler | 4.173.x, compatibility date `2026-12-01`, flags `nodejs_compat` and `global_fetch_strictly_public` |
| Styling | Tailwind 4 with brand tokens from `packages/config/tailwind/theme.css`; shadcn/ui helper in `packages/ui` |
| Lint, tests | Biome and Vitest, as elsewhere in the repo |

## Spikes (M1)

- **Paddle Node SDK under `nodejs_compat`: works.** `@paddle/paddle-node-sdk` 3.13.0 imported in a route handler, built with OpenNext, and served under `wrangler dev` (constructed `Paddle`, `products.list` and `webhooks.unmarshal` present). It adds about 30 KiB gzip. The dependency was removed again; M3a adds it. Not tested: real API calls, which need a sandbox key.
- **Worker size:** `wrangler deploy --dry-run` reports 4151 KiB total, 870 KiB gzip (limit 10 MiB gzip on paid plans).
- **`proxy.ts`:** the adapter's worker template imports the Next 16 middleware handler, so it is supported. A real `proxy.ts` build is still untested (M2b).

## Commands

```
pnpm --filter @temenara/web dev           # next dev with Cloudflare bindings
pnpm --filter @temenara/web build:worker  # opennextjs-cloudflare build
pnpm --filter @temenara/web preview       # build, then local workerd preview
pnpm --filter @temenara/web cf-typegen    # regenerate cloudflare-env.d.ts after editing wrangler.jsonc
```

`deploy` exists but must not be run until Dan approves the first deploy. Pass `--env preview` or `--env production` when deploying: wrangler warns when several environments exist and none is named.

## Secrets

Copy `.dev.vars.example` to `.dev.vars` for local work. Real values are set with `wrangler secret put`. Nothing secret lives in `wrangler.jsonc`.
