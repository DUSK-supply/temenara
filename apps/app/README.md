# Temenara practice app (UI scaffold)

Shell for the private practice management app at `temenara.dusklabs.app`. Mock data only.

- Stack: Vite, React 19, TypeScript (strict), React Router. pnpm.
- Run: `pnpm install`, `pnpm dev`. Check: `pnpm build` (runs `tsc --noEmit` then `vite build`), `pnpm type-check`.
- Not built here: backend, auth, database, encryption, deploy. `wrangler.jsonc` is a placeholder for static assets on Cloudflare Workers.

## Data rule

IDs and initials only (`IND-001`, `CPL-003-A`). No realistic names or health details in mock data, tests or screenshots.

## Mock layer

Pages import only from `src/data/api.ts` (typed async functions). Replace those bodies with real calls later. `src/data/mock.ts` is the only file holding demo data; `src/data/types.ts` is the domain model.

## Plans

`src/entitlement.tsx` holds a mock plan flag (`starter` or `practice`) and a feature map. Practice-only features: MTD and tax, compliance, frameworks, advanced integrations, capacity scanner. Wrap a screen in `<PlanGate feature="...">`. The switch on Settings is for development; production will read the plan from the account.

## Design

Tokens in `src/styles.css` come from the brand package (paper, ink, slate, clay, night, lamp, stone; Instrument Sans). Light by default, dark via `prefers-color-scheme`. Black and white buttons, one accent, status always in words. Tables become stacked cards below 800px.

## Later

iOS and Liquid Glass treatment is a later phase. Key flows are in `docs/journeys.md`.
