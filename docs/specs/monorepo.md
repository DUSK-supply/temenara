# Monorepo layout and tooling

Status: design for ticket M1 and R1. Author: split-architecture thread (Opus). Date: 15 Dec 2026.
Read with `architecture.md` (why these parts exist), `build-plan.md` and `billing-build-plan.md` (who builds what, in what order). **Updated 15 Dec 2026:** the web app is `apps/web` (Next.js on OpenNext), `packages/billing` replaces `packages/entitlements`, and there is no `services/mcp-auth`, `services/billing` or `packages/crypto` (`billing-architecture.md`).
Current state checked 15 Dec 2026 on branch `claude/t01-move-plugin-into-temenara`: root holds `temenara/` (the one plugin), `dev-tools/`, `docs/`, `assets/`, `scripts/`, `_to_delete/`, `CLAUDE.md`, `README.md`, and `.claude-plugin/marketplace.json`. No `package.json`, no `apps/`, no `services/`, no `packages/` yet.

## 0. Answer

One repository, pnpm workspaces plus Turborepo, three kinds of folder:
1. **Plugin folders** (`temenara-starter/`, `temenara-practice/`): text only, submitted separately, never touched by Node tooling.
2. **Deployables** (`apps/*`, `services/*`): Workers, each with its own `wrangler.jsonc`.
3. **Shared code** (`packages/*`): TypeScript libraries, the entitlement matrix being the most important.

Everything that is not plugin text stays outside the plugin folders, because the directory rules reject package files, scripts and build files inside them (`docs/project-custom-instructions.md` section 7).

## 1. Layout

```
/
  CLAUDE.md                      behavioural rules, repo root only
  README.md                      repo readme (not a plugin readme)
  package.json                   private, scripts only, packageManager pinned
  pnpm-workspace.yaml            apps/*, services/*, packages/*
  turbo.json                     task graph
  tsconfig.base.json             strict TypeScript
  biome.json                     lint and format
  .github/workflows/             checks.yml (plugins), ci.yml (workspaces), deploy.yml (manual)
  .claude-plugin/marketplace.json  lists temenara-starter and temenara-practice
  docs/                          specs, handoffs, release, guides (not shipped)
  dev-tools/                     Python plugin validator and plugin tests (not shipped)
  _to_delete/                    items moved aside, listed in handoffs

  temenara-starter/              PLUGIN (submitted)
    .claude-plugin/plugin.json, icon.png
    skills/ agents/ config/ README.md LICENSE NOTICE SECURITY.md CONNECTORS.md
  temenara-practice/             PLUGIN (submitted)
    .claude-plugin/plugin.json, icon.png
    skills/ agents/ README.md LICENSE NOTICE

  apps/
    site/                        Astro on Workers: marketing, docs, pricing, legal pages
    web/                         Next.js on OpenNext: pricing, checkout, /account, /api/webhook, /api/entitlements, later the app screens
    app/                         Vite mock shell (UI scaffold). Retired after its screens are ported into apps/web
  services/
    mcp/                         temenara-mcp: resource server, tools, prompts, resources
    jobs/                        Queue consumers and Cron Triggers (legal fetch, diff, reminders)
  packages/
    billing/                     plans, Paddle client, webhook verify and handlers, entitlements (pure subpath), config
    auth/                        WorkOS helpers: requireUser, verifyAccessToken (JWKS), shared by apps/web and services/mcp
    schemas/                     Zod schemas for tools, REST, profile, reference data
    registry/                    bodies and official source URLs (D-12) as typed data
    db/                          Drizzle schema, D1 migrations, query helpers for the control DB
    ui/                          dusk-design tokens wrapper, Temenara brand tokens
    config/                      shared tsconfig, biome, vitest presets
```

Notes
- Names `temenara-starter` and `temenara-practice` are at repo root so each plugin path is one hop. If Dan prefers `plugins/` as a parent, the move is one `git mv` and one marketplace edit; default is root (marketplace `source` paths stay short).
- Packages are internal (workspace protocol), not published to npm until there is a reason. `@dusk-design/*` is consumed as a dependency by `packages/ui`, not forked.
- Brand: tokens come from `temenara-brand-package` (project files) through `packages/ui`. No new palette.

## 2. Tooling

| Concern | Choice | Reason |
|---|---|---|
| Package manager | pnpm (pinned via `packageManager`) | Dan's standard |
| Task runner | Turborepo | Cached `build`, `type-check`, `lint`, `test`; remote cache optional later |
| Language | TypeScript strict, ESM | Dan's standard |
| Lint and format | Biome | Matches `ultrapowers-dev:typescript-best-practices` |
| Tests | Vitest; Workers pool for runtime tests (confirm in spike S1); Playwright for site and app smoke | `docs/specs/api-and-data.md` section 6 |
| Workers config | `wrangler.jsonc` per deployable, environments `preview` and `production`, compatibility date pinned | Verify routes survive each deploy (Dan's rule) |
| Frontends | Astro with explicit rendering mode and Cloudflare adapter | Watch prerender and adapter conflicts |
| Plugin checks | Python validator in `dev-tools/` run per plugin folder, plus `claude plugin validate --strict` locally if available | Plugin rules |
| Generated docs | `dev-tools/` generator writes the plan tables into plugin READMEs and site pricing from `packages/billing` | One source of truth |
| Local scaffolding skills | `/add` and `/turborepo` (Dan may need to invoke in a local thread so they are visible) | From Dan's brief |

Turbo graph (sketch): `type-check` and `test` depend on `^build` of packages; `deploy` is manual and never in the default pipeline; `plugins:check` runs `dev-tools` for both plugin folders and is a required CI job.

## 3. What stays out of plugin folders

Never inside `temenara-starter/` or `temenara-practice/`: `package.json`, lockfiles, `pnpm-workspace.yaml`, `turbo.json`, `wrangler.*`, `.mcp.json` other than the declared connector file, scripts of any language, `.github/`, `docs/`, `dev-tools/`, `.remember/`, `CLAUDE.md`, `AGENTS.md`, `.DS_Store`, source maps, images other than allowed types. The validator already tests these; R2 extends it to both folders.

## 4. CI

- `checks.yml` (existing, updated in R2): validate each plugin folder, size budget per folder, forbidden names, frontmatter quoting, private terms scan (`scripts/private-terms.txt` stays out of both folders and out of the public repo history rules).
- `ci.yml` (M1): `pnpm install --frozen-lockfile`, `turbo run type-check lint test`.
- `deploy.yml`: manual dispatch only, environment selected by hand, writes nothing without Dan's approval step (production deploys are externally visible).

## 5. Branching and releases

- Development branch stays the thread branch; small commits, one concern each, imperative messages.
- Plugin releases are tagged per plugin (`starter-v1.0.0`, `practice-v1.0.0`) because each is submitted separately. Tags and submissions need Dan's approval via the Coordinator.
- Service deployments are separate from plugin releases. A server change never requires a plugin release unless a tool name or schema changes; tool and schema changes are versioned in `packages/schemas` and listed in the changelog.
