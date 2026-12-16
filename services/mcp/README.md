# @temenara/mcp

Remote MCP server for Temenara on Cloudflare Workers. **Scaffold only**: typed stub tools return mock data, nothing is deployed, no Cloudflare resources exist, and there are no secrets in this folder.

Design: `docs/specs/architecture.md` (why), `docs/specs/api-and-data.md` (tools, entitlements), `docs/specs/build-plan.md` (tickets B1 to B7).

## What is here

| File | Purpose |
|---|---|
| `src/entitlements.ts` | Plan to capability matrix and `can()`. Stand-in for `packages/entitlements` (M2). |
| `src/tools.ts` | The 26 tools from the spec, as typed stubs, plus `runTool()` (entitlement, input and output checks). |
| `src/server.ts` | Builds one `McpServer` per request for one principal. Tools and resources the plan cannot use are not registered. |
| `src/auth.ts` | `AuthProvider` interface, dev stub, deny-all default, token-props validation. |
| `src/index.ts` | Worker entry. `AUTH_MODE` selects `dev`, `oauth`, or fail closed. |
| `src/registry.ts` | Three UK bodies with official URLs, as a stand-in for `packages/registry` (M3). |
| `src/privacy.ts` | Forbidden field names and the scanner used by tests. |

## Rules the code enforces

- Plan gating happens on the server twice: tools are hidden from `tools/list`, and `runTool()` checks again on every call.
- An unknown plan is denied everywhere, public tools included. No token means `guest`.
- Inputs are strict Zod objects. Unknown fields are rejected. No schema may declare a client-data field.
- Write tools require an `idempotency_key`. Nothing is destroyed.
- Results are structured; errors use `plan_required`, `not_found`, `invalid_input` or `rate_limited` (the last is not wired yet).

## Run locally

```
cp .dev.vars.example .dev.vars        # sets AUTH_MODE=dev (never commit .dev.vars)
pnpm --filter @temenara/mcp dev
```

Send `x-temenara-dev-plan: guest | starter | practice | ...` on requests to `http://localhost:8787/mcp`. With `AUTH_MODE` unset the Worker answers 503 to everything.

The installed local workerd can lag `compatibility_date` in `wrangler.jsonc`. If `wrangler dev` complains, add `--compatibility-date <newest supported date>` for local runs only.

## Test

```
pnpm --filter @temenara/mcp test
```

Vitest with `@cloudflare/vitest-plugin` (the renamed `vitest-pool-workers`). Tests run the real handler inside workerd.

## Not built yet

OAuth authorization server (B1), D1/R2/AI Search bindings (B3, B5), real tool logic, rate limiting, MCP prompts, billing. Bindings are commented as TODO in `wrangler.jsonc`.
