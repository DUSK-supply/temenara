# Plugin completion: researched specs, component inventory and hook inventory

Status: stage 1 for Coordinator review. Author: plugins, MCP and connectors thread (Opus brief, Sonnet session). Date: 16 Dec 2026. Branch `claude/t01-move-plugin-into-temenara`.
Read with `connector-suite.md`, `architecture.md` (section 12 corrects skills over MCP), `api-and-data.md`, `product-ladder.md`, `billing-architecture.md`.
Tags: **VERIFIED** (source and date given, read 15 or 16 Dec 2026), **UNVERIFIED** (silent or conflicting docs, needs a spike), **DECISION NEEDED** (Dan or Coordinator).
No code or plugin files are changed by this document. Nothing is submitted.

## 0. Answer

1. **Plugins gain `commands/`, a root `.mcp.json` (one remote Streamable HTTP server, OAuth, no secrets) and a generic `CONNECTORS.md`.** They gain **no `hooks/`** unless Dan chooses to request Verified status (D-PC1). `userConfig` stays empty: nothing the user must supply is a credential, and Cowork does not prompt for it.
2. **Hooks are the one place the brief and the portal disagree.** Public docs say hooks are valid plugin components and describe a hook validator. The portal report on our own commit (findings 01, 02, 03, 07) says hooks of every type are accepted only from Verified organisations, and we are not one. The report is the stronger evidence, because it is the live check we must pass. Default: ship none, document the designs in section 5, put the guard behaviour in skills and in the server (send gate in the MCP, user confirmation by MCP elicitation).
3. **A hook cannot do the SessionStart plan check the brief suggested.** `mcp_tool` hooks are skipped at SessionStart because MCP servers are not connected yet (hooks reference, 16 Dec 2026). The plan check belongs in the first instruction of each skill and in `/temenara-starter:plan`.
4. **Skills over MCP changes the architecture.** It is in public beta, so the old statement "MCP cannot deliver skills" is wrong for skills and still right for agents. Section 4 and `architecture.md` section 12 give the decision with options and a default (D-SK1).
5. **Hosted connectors that call vendor APIs for the user would make Temenara hold the user's tokens.** That reverses the no-stored-data answer in `billing-architecture.md` section 9. Default: bring-your-own (BYO) official connectors only, see `connector-suite.md` (D-CN1).

## 1. Research log

Every item was fetched on 15 or 16 Dec 2026. "Read" means the page text was read in full for the cited section.

| # | Claim | Status | Source and date |
|---|---|---|---|
| R1 | `plugin.json` fields: `name` only required; `icon` is read by the directory only; `userConfig` option fields are `type` (string, number, boolean, directory, file), `title`, `description` (all required), `required`, `default`, `options`, `multiple`, `sensitive`, `min`, `max`; an unknown key inside `userConfig` fails the load; unknown top-level keys are stripped with a validate warning | VERIFIED | code.claude.com/docs/en/plugins-reference (redirects to plugins/manifest-reference), 16 Dec 2026 |
| R2 | `sensitive: true` stores the value in the credential store; in skill and agent text only non-sensitive `${user_config.KEY}` values are substituted, a sensitive one becomes a placeholder; shell-form hooks and `headersHelper` reject `${user_config.*}` | VERIFIED | same page, "User configuration", 16 Dec 2026 |
| R3 | Standard layout: `skills/`, `commands/`, `agents/`, `hooks/hooks.json` and `.mcp.json` at plugin root; `.claude-plugin/` holds only the manifest. Setting `commands` or `agents` in the manifest replaces the default folder scan | VERIFIED | same page, "Manifest file" and "Component path forms", 16 Dec 2026 |
| R4 | `${CLAUDE_PLUGIN_ROOT}` is the plugin install directory; `${CLAUDE_PLUGIN_DATA}` survives updates. Available in hook commands, MCP configs and skill and agent text | VERIFIED | same page, "Environment variables", 16 Dec 2026 |
| R5 | `dependencies` (names, `name@marketplace`, or object with `version`) lists plugins that must be enabled. `engines.claude-code` needs v2.1.323+ and older versions reject the key | VERIFIED | same page, Fields table, 16 Dec 2026. Resolves ticket S0.3: a declared dependency on `temenara-starter` is supported by Claude Code. Directory behaviour for dependencies is UNVERIFIED (spike S3) |
| R6 | Plugin `.mcp.json`: each remote entry needs `"type": "http"` (or `sse`, `ws`) and a `url`; an entry with a `url` but no `type` is read as stdio and skipped. `streamable-http` is accepted as an alias for `http` | VERIFIED | code.claude.com/docs/en/mcp, 16 Dec 2026 |
| R7 | Directory checks on `.mcp.json`: must be valid JSON; remote entries need `http`, `sse` or `ws` and an absolute `https://` or `wss://` URL, a `${user_config.KEY}` reference, or `""`; real credentials in headers block; reading a credential from the environment and sending it is held (blocks for an HTTP hook); a `.mcpb` or `.dxt` bundle is held | VERIFIED | claude.com/docs/plugins/pre-submission-checklist, "Review what the plugin runs and connects to", 16 Dec 2026 |
| R8 | Platform support: skills load in Chat, Cowork, Code. Commands load as skills in Chat, as `/plugin:command` in Cowork and Code. Agents and hooks are ignored in Chat (except the unified Claude experience), load in Cowork and Code. A fixed-URL remote MCP server is listed under Connectors in Chat and works once the user connects it. A URL containing `${user_config.*}` is ignored in Chat, and in Cowork when the option has no default. Cowork does not prompt for `userConfig` | VERIFIED | claude.com/docs/plugins/platform-support, 16 Dec 2026 |
| R9 | Hook events include SessionStart, PreToolUse, PostToolUse. Hook types: `command`, `http`, `mcp_tool`, `prompt`, `agent`. PreToolUse returns `permissionDecision` (`allow`, `deny`, `ask`) in `hookSpecificOutput`. MCP tools match as `mcp__<server>__<tool>`, and `.*` is required to match every tool of a server | VERIFIED | code.claude.com/docs/en/hooks, 16 Dec 2026 |
| R10 | `mcp_tool` hooks on SessionStart and Setup are skipped because the session's MCP servers are not available yet | VERIFIED | same page, 16 Dec 2026 |
| R11 | Portal report on our commit 308707c: hooks of type command and of type prompt "accepted only from Verified organisations ... this rule covers hooks of every type"; scripts and other files outside Markdown, text, JSON, YAML and images "accepted only from Verified organisations" | VERIFIED (primary evidence, our own report, findings 01, 02, 03, 07) | `docs/temenara-marketplace-validation-report.md`, 15 Dec 2026 |
| R12 | The public pre-submission checklist describes hook checks (valid `hooks.json`, https URL on each HTTP hook, paths from `${CLAUDE_PLUGIN_ROOT}`) and says package installs in hooks need Verified status. It **does not state** that unverified organisations may not ship hooks | UNVERIFIED in public docs (conflicts with R11 by omission). The portal result is authoritative until a Validate run proves otherwise | claude.com/docs/plugins/pre-submission-checklist, 16 Dec 2026 |
| R13 | Verified status: request in the developer portal, Submissions, Help and appeals, Request verified. Needs a paid plan and a proven domain; a person at Anthropic decides | VERIFIED | claude.com/docs/directory/publish, 16 Dec 2026 |
| R14 | Skills over MCP: public beta in Claude and Claude Code; Claude Code v2.1.331+ (v2.1.332 for some servers); needs a Fable model or Opus 4.8, Sonnet 5, Haiku 5.5 or later; on for Pro, Max, Ultra, off for Team and Enterprise until an admin turns it on. Skill name is `<server>:<skill>`; plugin servers are prefixed `plugin_<plugin>_<server>:` | VERIFIED | code.claude.com/docs/en/mcp "Use skills from MCP servers", claude.com/resources/articles/skills-over-mcp-tasks-and-more (24 Nov 2026), both read 16 Dec 2026 |
| R15 | Not supported: `claude -p`, remote-control server mode, GitHub Actions, Agent SDK, cloud sessions started from Slack or as scheduled tasks or claude.ai project threads, Desktop-app connectors outside cloud sessions, custom base URLs, and organisations with HIPAA or zero data retention settings | VERIFIED | code.claude.com/docs/en/mcp "Where MCP skills are supported", 16 Dec 2026 |
| R16 | In Chat, connector skills load only in the unified Claude experience (chat plus Cowork), with a supported model, and not in HIPAA or zero-retention organisations. Surfaces that cannot load skills still get the tool list, so "keep the tool in `tools/list`" when a tool does the same job | VERIFIED | claude.com/docs/connectors/building/skills, 16 Dec 2026 |
| R17 | MCP skill contract: server declares `resources` and `io.modelcontextprotocol/skills` in `server/discover` (protocol 2026-07-28); implements `skills/list` and `skills/get`; files served by `resources/read`; each entry has `uri` (`skill://<name>/SKILL.md`, last folder equals `name`), `frontmatter` identical to SKILL.md, and `resources` listing every file with `sha256:` digest and byte size; results carry `resultType: "complete"`, `ttlMs`, `cacheScope` (`public` or `private`); `"dynamic"` is not allowed for Claude; unknown URI returns -32602; hosts must not fetch files ahead of need and verify digests | VERIFIED | modelcontextprotocol.io/extensions/skills/overview and claude.com/docs/connectors/building/skills, 16 Dec 2026 |
| R18 | MCP skill limits: 100 skills and 512 KiB list per server; 512 files and 16 MiB per skill; SKILL.md 1 MB and 32 KiB frontmatter; name 1 to 64 lowercase letters, digits and single hyphens, never `anthropic-skills`. Ignored in MCP skills: `allowed-tools`, `disallowed-tools`, `hooks`, `model`, `effort`, `context`, `agent`, `background`, `shell`, `paths`, `metadata`, `!` commands, `@` references, `${CLAUDE_PROJECT_DIR}` and `${CLAUDE_SESSION_ID}` | VERIFIED | same two pages, 16 Dec 2026 |
| R19 | Scanning: Anthropic scans skills from Directory connectors. Each changed file creates a new version, the scan starts when Claude first tries to load it, can take several minutes, and Claude cannot load the version until it passes. A changed digest revokes a persisted approval | VERIFIED | claude.com/docs/connectors/building/skills and code.claude.com/docs/en/mcp, 16 Dec 2026 |
| R20 | Choosing: "put a skill in the plugin when it is the same for every user; serve it from the server when its content depends on the user's account." A skill in both appears twice (`my-plugin:pdf` and `docs:pdf`). Plugin users who connect to the server need the plugin too | VERIFIED | code.claude.com/docs/en/mcp "Choose between plugin skills and MCP skills", 16 Dec 2026 |
| R21 | The Skills extension covers skills only. The MCP extensions listed are Apps, OAuth client credentials, enterprise-managed authorisation, Skills, Tasks and Events. No agent primitive exists, so agents cannot be delivered over MCP | VERIFIED by absence | modelcontextprotocol.io/extensions/overview, 16 Dec 2026 |
| R22 | Client support matrix rows for Claude (web), Claude Desktop and Claude Code render as icons that the text fetch could not read. Which of Chat, Cowork and Code honours `skills/list` per user, and whether any honours a tools or skills `list_changed`, is not stated in text | UNVERIFIED (spikes S2, S4, S5) | modelcontextprotocol.io/extensions/client-matrix, 16 Dec 2026 |
| R23 | Connector requirements: remote HTTPS URL; every tool has a `title` and `readOnlyHint` or `destructiveHint`; tool names 64 characters or fewer; descriptions state what the tool does and must match behaviour, and are rejected if they instruct Claude to call other software, pull instructions from external sources, hide instructions, or promote products; catch-all tools must be split into a read tool and separate write tools; generic errors fail review; the server must call its own first-party APIs or ones it legitimately proxies; connectors that transfer money are not accepted; do not query Claude's memory, history or user files; OAuth 2.0 for authenticated services; every tool exercised in a custom connector before submit | VERIFIED | claude.com/docs/connectors/building/submission and /review-criteria, 16 Dec 2026 |
| R24 | OAuth for Claude: DCR (RFC 7591) and CIMD both supported; CIMD preferred for volume (DCR registers a new client per fresh connection); PKCE S256 on every request and `code_challenge_methods_supported: ["S256"]` advertised; 401 with `WWW-Authenticate: Bearer resource_metadata=...` required; callback `https://claude.ai/api/mcp/auth_callback` plus loopback redirects for Claude Code with port-agnostic match for `localhost` and `127.0.0.1`; 10 s limit on discovery, registration and token endpoints and 30 s on refresh; `/token` must accept `application/x-www-form-urlencoded`; return `invalid_grant` on a dead refresh token; rotate refresh tokens for public clients; authorisation server metadata host must be reachable from Anthropic's egress range | VERIFIED | claude.com/docs/connectors/building/authentication, 16 Dec 2026 |
| R25 | The egress range `160.79.104.0/21` quoted in the brief | UNVERIFIED here: the authentication page links to "Anthropic's list of outbound IP addresses" rather than printing it. Confirm on that page before the WAF rule is written (ticket X8) | claude.com/docs/connectors/building/authentication, 16 Dec 2026 |
| R26 | Elicitation and Tasks are generally available in Claude and Claude Code for Pro, Max and Ultra, rolling out to Team and Enterprise. Elicitation lets a server pause a call to ask for user sign-off | VERIFIED (availability by plan as stated); behaviour on each surface UNVERIFIED (spike S5) | claude.com/resources/articles/skills-over-mcp-tasks-and-more, 24 Nov 2026, read 16 Dec 2026 |
| R27 | Anthropic guidance recommending a generic, category-based `CONNECTORS.md` with placeholder tool names | UNVERIFIED: no public page found stating it. Our reason for generic wording is our own: skills must not depend on a vendor | searched claude.com/docs and code.claude.com/docs, 16 Dec 2026 |
| R28 | Plugin submission now happens at claude.ai/directory/manage; platform.claude.com/plugins/submit redirects there. Skills are not a standalone submission type: bundle them in a plugin. If a plugin points at your server, submit the server as a connector too | VERIFIED | platform.claude.com/plugins/submit, claude.com/docs/connectors/building/submission, 16 Dec 2026 |
| R29 | `claude plugin validate` checks manifest, MCP entries (v2.1.281+), and with `--strict` turns warnings into failures. `--profile directory` is used by Dan's brief | `--strict` VERIFIED (R1 page). `--profile directory` UNVERIFIED in the docs fetched; run `claude plugin validate --help` on the Mac to confirm | 16 Dec 2026 |

## 2. What the research changes

| Brief expectation | Finding | Effect |
|---|---|---|
| Add compliant hooks (SessionStart plan check, PreToolUse send gate, PostToolUse log) | R11 against R12. R10 kills the SessionStart MCP check | Ship none. Section 5 documents designs if Verified status is granted |
| `.mcp.json` pointing at the remote server | Valid (R6, R7). Stray `.mcp.json` rule in the report means undeclared extras; a declared one passes the checklist | Add it. First portal Validate run decides (architecture risk R1) |
| `userConfig` for supplied values | Cowork does not prompt, sensitive values are not substituted into skills, URL variables break Chat (R2, R8) | No `userConfig` in v1 |
| Skills over MCP for gated skills | Beta, off for Team and Enterprise by default, unsupported in several surfaces, scan delay on each change (R14 to R19) | Hybrid with tool twins (D-SK1) |
| Agents over MCP | Impossible (R21) | Agent tiers stay as decided: guest agents in full, others as shells calling a brief tool |
| Server-side provider calls | R23: server must call its own APIs; money transfer not accepted; stored-data rule | BYO connectors by default (`connector-suite.md`) |

## 3. Component inventory

Counts are from `ls` on 16 Dec 2026 at HEAD 858ad57.

### 3.1 temenara-starter (about 408 KiB of the 500 KiB limit)

| Component | Today | Add | Notes |
|---|---|---|---|
| `.claude-plugin/plugin.json` | present, `icon` key kept | add `dependencies` none, keep fields; bump version at release | `version`, `description`, `author` already present |
| `skills/` | 40 | `plan` and `upgrade` already listed in `product-ladder.md` section 4; no others in this thread | Each skill gets one line "works without the Temenara connector" if it does not have one |
| `agents/` | 5 (2 full, 3 shells) | none | Ignored in Chat. Each shell has a skill twin that calls the same brief tool |
| `commands/` | none | 5 thin entry points (section 3.3) | About 1 KiB each |
| `.mcp.json` | none (the older `CONNECTORS.md` says "ships no `.mcp.json`", to be reworded) | 1 server, section 6 | |
| `hooks/` | none | none | D-PC1 |
| `userConfig` | none | none | Section 6.2 |
| `CONNECTORS.md` | present, vendor-named | rewrite to categories (section 7) | Keep the guard table; move vendor names to `config/connector-routing.json`, which is already the vendor list |
| `config/tool-policy.json` | present | no change in stage 2 of this thread | Rules stay guidance. The server enforces its own copy for the tools it owns |

### 3.2 temenara-practice (about 211 KiB)

| Component | Today | Add | Notes |
|---|---|---|---|
| `skills/` | 22 folders (the portal count in the brief is 17; recount in M-PC1) (includes `legal-fetch`, `design`, `design-references`, `practice-tools`, copies of shared skills) | none in this thread | Duplicates of starter skills (`practice-profile`, `practice-guardrails`, `client-lifecycle`, `contact-standards`, `notion-brain`) are a size and consistency risk: confirm in the restructure ticket that they are intentional pointers, not forks |
| `agents/` | 11 shells | none | |
| `commands/` | none | 4 thin entry points | |
| `.mcp.json` | none | the same single server, same URL | A plugin declares the server once per plugin, so users who install both see one connector |
| `dependencies` | none | `["temenara-starter"]` once spike S3 shows the directory accepts it | R5. Until then the README says "install temenara-starter first" |
| `CONNECTORS.md` | missing | add (section 7) | Required by the brief, and the finance skills depend on it |
| `LICENSE`, `NOTICE`, `README.md` | present | none | |

### 3.3 Commands versus skills (decision D-PC2, default accepted unless Dan objects)

Evidence: a skill is invoked as `/<plugin>:<skill>` in Code and Cowork, and Chat applies commands as skills (R8). So a command adds nothing a skill does not already offer, except an explicit, short, memorable entry point with an argument hint, and a stable name if the skill is renamed.

Rule: **skills for capabilities, `commands/` only for entry points a practitioner types from memory.** Every command is a few lines that name one skill and add no logic, so there is one source of text per behaviour. No `allowed-tools`, no `!` lines, no `hooks` (report finding 07).

| Plugin | Command | Calls skill | Argument hint |
|---|---|---|---|
| starter | `/temenara-starter:start` | `setup` (first-run interview, resumes) | none |
| starter | `/temenara-starter:plan` | `plan` (calls `temenara_plan_status`) | none |
| starter | `/temenara-starter:brief` | `monday-brief` or `friday-wrapup` by day | `[monday or friday]` |
| starter | `/temenara-starter:waiting-list` | `waiting-list` | `[client ID]` |
| starter | `/temenara-starter:email` | `email-client` with send gate | `[client ID]` |
| practice | `/temenara-practice:month-end` | `month-end-close` | `[month]` |
| practice | `/temenara-practice:tax-quarter` | `tax-mtd-self-assessment` and `mtd-check` | `[quarter]` |
| practice | `/temenara-practice:legal-refresh` | `legal-fetch` | `[body]` |
| practice | `/temenara-practice:tools` | `practice-tools` dashboard | none |

Practice has 4 in the first pass (month-end, tax-quarter, legal-refresh, tools); the fifth starter entry (`email`) is optional. Total new files: 9 at most, about 6 KiB.

## 4. Skills: shipped in plugins or served by the MCP (D-SK1)

### 4.1 What the evidence allows

- Serving a skill from the MCP gives updates without reinstalling and account-specific content (R14, R20). It costs: beta status, off by default for Team and Enterprise, unsupported in project threads, scheduled tasks and `claude -p`, HIPAA and zero-retention organisations, and Chat outside the unified experience (R14 to R16). Practitioners will often be on exactly those surfaces (claude.ai Projects are how setup recommends they work, see `setup-family.md`).
- Each change to a served skill triggers a scan that can take several minutes and revokes persisted approvals (R19). Frequent edits make for repeated prompts.
- `allowed-tools`, `!`, `@` and `${CLAUDE_*}` do nothing in an MCP skill (R18). The shipped skills use none of these today beyond what the report allows, but check each served skill.
- A skill present in both places appears twice (R20). Each skill lives in exactly one place.
- Gating by plan relies on the server varying `skills/list` per user with `cacheScope: "private"`. The spec allows `cacheScope` to be private; whether Claude shows a per-user list is UNVERIFIED (R22, spike S5).
- Tools are the reliable route: surfaces that cannot load skills still list tools (R16).

### 4.2 Options

| | Option A. Plugins only | Option B. Hybrid with tool twins (recommended) | Option C. Serve all Practice skills over MCP |
|---|---|---|---|
| Starter skills (free) | Plugin | Plugin | Plugin |
| Practice skills today (13 plus 4 extras) | Plugin, thin | Plugin as thin routers that say what to call; the **heavy or fast-changing playbooks** are served | MCP only; Practice plugin is commands and shells |
| Paid value protected | Weak (text in Apache-2.0 files) | Good for the playbooks that matter | Strongest |
| Works in Chat outside unified experience, projects, scheduled tasks, HIPAA orgs | Yes | Yes, through tool twins | No for skills; tool twin needed for all of them |
| Update without reinstall | No | Yes for served playbooks | Yes |
| Build cost | None | Medium: skill registry, digests, one tool twin shared by all (`temenara_playbook_get`) | High: every Practice skill needs a twin |
| Dependence on a beta | None | Contained | Total |
| Directory risk | Lowest | Low: the plugin is complete without the server | Higher: reviewer sees empty plugin |

### 4.3 Recommended default and what goes where

**Option B.** Rules for choosing a skill's home:
1. Safety, setup, send gate, contact standards, practice profile, and everything a guest or Starter user needs: **plugin**. These are the same for every user and must work offline and in every surface (matches R20).
2. A skill whose content changes with law, tax or account state and is Practice-only: **served**, with a twin. First candidates: `tax-mtd-self-assessment`, `mtd-check`, `year-end-pack` (change each tax year), `legal-fetch` procedure per body, `ethics-and-compliance` per-body checklists, `renewals-compliance`. The plugin keeps a 10 to 15 line router skill with the same name that calls `temenara_playbook_get` and says what to do if it returns `plan_required`.
3. A router skill and a served skill must have different names (for example plugin `mtd-check`, served `mtd-check-playbook`), so no duplicate appears (R20).
4. Agent briefs (`docs/agent-briefs`) are served by `temenara_agent_brief` as today, and may also be exposed as MCP skills named `brief-<agent-id>` for surfaces that load them. Agents themselves stay in the plugins (R21).
5. Every served skill obeys R17 and R18: valid frontmatter, digests, no `allowed-tools`, no `!`, no `@`, files listed once, under limits.
6. Entitlement is checked at `resources/read` and `skills/get` as well as at list time, so a hidden skill cannot be read by URI. Unknown or unentitled URI returns the structured `plan_required` result for tools and -32602 for skills.

**Free and paid ladder is unchanged.** `product-ladder.md` tiers stand; only the delivery of some Practice text moves to the server. Nothing in Starter depends on the beta.

**Default if Dan does not answer:** Option B, and ship the served skills only after spike S5 passes in Code and Chat. Until then the twin tool is the only route, so no behaviour is lost.

## 5. Hooks: compliance analysis and inventory

### 5.1 Position

- Default (D-PC1): **ship no hooks**, in line with the report (R11) and the project's own section 7. This also means the portal reports no `LOCAL_CODE_HOOK_*` findings.
- Option: ask Anthropic for Verified status (R13: paid plan, proven domain, a person decides). Only worth doing if the hook value below is judged worth a slower review. Cost: delay and an uncertain answer. Benefit: enforcement that skill text cannot give.
- Evidence the hook guards cannot be replaced fully by skills: Claude can ignore skill text, whereas a PreToolUse hook returning `ask` or `deny` is enforced by Claude Code. Hooks are ignored in Chat (R8), so even with Verified status the guard is Code and Cowork only. The server-side gate in section 5.3 works everywhere.

### 5.2 Hook inventory (design only, nothing ships)

| ID | Event and matcher | Type | What it does | Sends off-machine | Compliance notes |
|---|---|---|---|---|---|
| H1 | SessionStart | `command` or `http` (not `mcp_tool`, R10) | Prints one line telling Claude to run `/temenara-starter:plan` if the practice profile is missing. Reads a local file only | Nothing, if `command`. The `http` form would call Temenara with no body and is not recommended | Needs a script (forbidden file type for unverified orgs). Skills already do this as their first instruction, so H1 adds little |
| H2 | PreToolUse, matcher `mcp__.*__(send\|create_draft\|create_event\|post).*` and payment tool names | `command` | Reads `tool_name` from stdin, compares with `config/tool-policy.json`, returns `permissionDecision: "ask"` with the policy reason, or `deny` for refused tools. Deterministic, local, no network | Nothing | The only hook with real value. Must not read env vars or credentials, must not echo tool input, no download or install (R7, report 06). `${CLAUDE_PLUGIN_ROOT}` path only (R7) |
| H3 | PostToolUse, same matcher | `command` | Appends tool name and timestamp (never arguments or results) to `${CLAUDE_PLUGIN_DATA}/audit.log`. Off by default | Nothing | Honours the no-stored-data model: it is local, holds no client content, and the user can delete it. Needs an opt-in `userConfig` boolean, and Cowork ignores `userConfig`, so the default must be off |

Each hook, if ever shipped, is `timeout` 5 s, read-only except H2 (a gate), and documented in `SECURITY.md` with exactly the sentence "sends nothing off your machine". No hook uses `prompt` or `agent` types (they steer Claude without a visible instruction, which the report calls out in finding 02).

### 5.3 Compliant alternatives (what we ship instead)

1. **Skill text** carries each guard as the first or last instruction (send guard, contact guard, result scan), as the project's section 7 already requires. Wording never claims enforcement.
2. **Server-side gate in `services/mcp`.** Any Temenara tool that would produce an outward effect (none sends email today) is split into a read or "prepare" tool and a separate "commit" tool. The commit tool uses MCP elicitation to ask the user to confirm the exact action before it runs (R26), carries an `idempotency_key`, and writes an audit row with no content. This holds on every surface that supports elicitation and does not depend on a hook.
3. **Claude Code permission rules** for people who want a harder gate: `SECURITY.md` explains how a user can add their own `ask` rules for send tools. User-owned, outside the plugin, no code shipped.
4. **Reviewer skills** (`send-gate-reviewer`, `privacy-reviewer`) stay as the free guest agents and have skill twins.

## 6. `.mcp.json`, `userConfig` and what the plugins send

### 6.1 `.mcp.json` (identical in both plugins)

```json
{
  "mcpServers": {
    "temenara": {
      "type": "http",
      "url": "https://temenara.dusklabs.app/mcp"
    }
  }
}
```

- Streamable HTTP, fixed https URL, OAuth through the server's `401` challenge, no headers, no secrets (R6, R7, R8). Claude Code, Cowork and Chat then list it under Connectors on first use.
- If both plugins are installed, the server name `temenara` is the same, which is a duplicate declaration of one server. UNVERIFIED how Claude treats it; spike S2 tests install of both. Fallback: practice declares nothing and relies on the starter dependency.
- The URL is a deployment fact. `temenara.dusklabs.app` is the topology in `architecture.md`; the hostname is confirmed when the Worker is created (not in this thread).
- First Validate run decides risk R1 from `architecture.md` section 6. If refused, move the same block into `plugin.json` `mcpServers`, or leave the connector separate.

### 6.2 `userConfig`

None in v1. Reasons: authentication is OAuth (no key to enter), Cowork never prompts (R8), sensitive values cannot reach skill text (R2), and a URL variable breaks Chat (R8). Practice settings live in the practice profile (decision of 16:59, 15 Dec). If a later connector needs a header value, it will be a `sensitive: true` option and a placeholder `YOUR_API_KEY` in docs.

### 6.3 What the plugin sends off-machine

Nothing, until the user connects the Temenara connector. After that, tool calls carry only what each tool schema allows (IDs, dates, amounts, no names), and the server stores none of it (`billing-architecture.md` section 9). `README.md` and `SECURITY.md` carry this sentence once the connector ships.

## 7. `CONNECTORS.md` (both plugins)

Generic: category names, what each category does, which skills use it, which tools it needs (read or write), the guard column, and a placeholder-based setup note ("Connect your own `[calendar connector]` in Claude, Settings, Connectors"). Vendor names move out of the Markdown into `config/connector-routing.json`, which already holds them and is the only file to change when a vendor changes. The existing guard table is kept. Full category list: `connector-suite.md` section 2. Because R27 is UNVERIFIED, the brief's "cite Anthropic's guidance" cannot be done honestly; the file instead cites the platform-support page (R8) for how connectors appear.

Practice gains its own short `CONNECTORS.md` covering finance, payments, accounting, practice management and the Temenara connector, and points to the starter file for the rest.

## 8. Validation plan for this track

After every milestone: `claude plugin validate ./temenara-starter --strict` and the same for practice; `claude plugin validate ./<plugin> --profile directory --strict` on a fresh clone (R29, flag UNVERIFIED); `dev-tools` checker with the plugin folder as target; push; Dan presses Re-validate in the portal; paste the report. Results cover one commit only.

## 9. Decisions

| ID | Decision | Options | Recommendation and default |
|---|---|---|---|
| D-PC1 | Ship hooks? | (a) none; (b) request Verified status, then ship H2 only; (c) ship H1 to H3 and risk refusal | (a). Revisit if Dan wants to pursue Verified status for other reasons |
| D-PC2 | Commands versus skills | Skills only; commands for 9 entry points; commands for everything | Commands for 9 entry points only |
| D-PC3 | `userConfig` | None; optional country and body pickers | None |
| D-PC4 | `.mcp.json` in both plugins or starter only | Both; starter only plus dependency | Both, with fallback in 6.1 |
| D-SK1 | Skills shipped or served | A, B (hybrid), C (section 4.2) | B, served skills held back until spike S5 passes |
| D-CN1 | Hosted connectors versus BYO | See `connector-suite.md` section 3 | BYO only in v1 |

## 10. Next milestones (not started)

1. M-PC1 plugin files: commands, `.mcp.json`, `CONNECTORS.md` rewrite, README and SECURITY sentences, then local validation.
2. M-MCP1 server clean-up (X1 to X5) and test plan; M-MCP2 tools, resources, prompts; M-MCP3 skills over MCP and tool twin.
3. M-CN1 connector suite pieces that survive D-CN1.
4. Fresh-clone validation, push, portal Re-validate by Dan.
