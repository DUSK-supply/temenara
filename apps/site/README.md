# apps/site: Temenara marketing and docs

Astro, fully prerendered, served by Cloudflare Workers Static Assets. Target: temenara.dusk.solutions (account Dusk State). Scaffold only: not deployed, no DNS, no payments, `noindex` on every page and `Disallow: /` in robots.txt until launch is approved.

## Commands

    pnpm install
    pnpm dev       # local dev server
    pnpm check     # astro check (type-check)
    pnpm build     # outputs ./dist

Deploy (later, with approval): `wrangler deploy` using `wrangler.jsonc` (assets directory `./dist`).

## Pages

/, /features, /pricing, /docs, /docs/starter, /docs/practice, /privacy, /terms, /cookies, /accessibility, /contact, 404.

## Rules for this site

- Pricing and plan contents are placeholders marked TBC. No invented prices, claims or testimonials.
- Privacy, terms, cookies and accessibility are structure only, behind a "DRAFT - requires legal review" banner. Write real text with qualified review.
- Brand tokens live in `src/styles/global.css` (from temenara-brand-package). Reuse `Base.astro`, `Prose.astro`, `Header`, `Footer`, `DraftBanner`.
- Static rendering means no adapter is needed. Add `@astrojs/cloudflare` only when a page needs on-demand rendering (contact form, auth).
- This folder has its own package.json. The monorepo root is set up separately.
