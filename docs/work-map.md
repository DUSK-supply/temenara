# Temenara work map (Phase 0 output)

Date (UK): 15 Dec 2026. Author: Phase 0 thread (Opus). Status: proposal for Coordinator approval.
Fallback note: `/mattpocock-skills:wayfinder` is not installed in this session, so this table is the ticket map. `setup-matt-pocock-skills`, `claude-handoff` and `ask-matt` are also missing. Handoffs are written by hand to the section 15 template.

## 1. Verified repo facts (device, branch main @ 308707c)

- 51 skill folders, 15 agents, 7 config files, `hooks/` (hooks.json, 5 scripts, 1 test), `scripts/` (check_plugin.py, private-terms.txt), `assets/` (15 files), `.github/workflows/checks.yml`, no `commands/`, no `.mcp.json`.
- `skills/email-client/scripts/` holds `email_builder.py`, `templates_generator.py` and a `__pycache__`. Two `__pycache__` folders and 28 `.DS_Store` files exist on disk (all gitignored).
- Hook wording appears in about 45 skill and agent files (every agent, about 30 skills, plus config, README, SECURITY, CI). Removing hooks is therefore a wide, mechanical edit, not a single-folder delete.
- All 15 agents carry `tools:` in frontmatter. The first validation report did not flag them, so evidence says `tools:` in the plugin's own `agents/` is accepted. Re-check at the first real validation (D-05).
- `skills/practice-profile/SKILL.md` line 3 is the only unquoted `: ` description found by a scan of all 51 skills and 15 agents (scan checked name and description lines only).
- `skills/setup/SKILL.md` is a 755 byte stub. `skills/practice-setup/SKILL.md` (9.2 KB) holds the real setup flow. 13.1, 13.2 and 13.4 land in this family. D-08 covers the overlap.
- Text references to `${CLAUDE_PLUGIN_ROOT}/...` appear in skills as file pointers, not credentials. Not a finding. Keep.
- No MCP config ships, so findings 06 and 09 need no `userConfig` option unless a credential field is introduced later. Recommend none (simplicity).
- `docs/project-custom-instructions.md` on disk already contains section 0 (v1.1), 30,451 bytes. No sync needed.
- Missing skills: wayfinder, claude-handoff, ask-matt, setup-matt-pocock-skills. Name mismatch: index `dashboard-build` is installed as `/dashboard-design:build`. `/karparthy-guidelines` is CLAUDE.md applied directly.

## 2. Automation recommendations (recommendations only, nothing installed, no hooks)

- Subagents (already available): `plugin-dev:plugin-validator` after every structural change, `plugin-dev:skill-reviewer` after skill changes, `plugin-dev:agent-creator` for the Design Agent, `Explore` for read-only sweeps (hook-reference scan), `feature-dev:code-reviewer` for diff review before each commit.
- Skills worth adding to the index beyond the current list: `/mattpocock-skills:research` (13.1 official-URL gathering with sources), `/mattpocock-skills:domain-modeling` (13.5 naming glossary), `/mattpocock-skills:grilling` (stress-test design decisions D-04, D-08, D-09), `/mattpocock-skills:code-review` (standards and spec review per thread).
- MCP servers for worker sessions (dev only, never shipped): Firecrawl (already connected) for 13.1 URL research; context7 (needs Dan to authorise in connector settings) is optional and low value here since the plugin has no code dependencies.
- Hooks: none, by policy. Dev-only Python checks live in `dev-tools/`.

## 3. Decision tickets (Coordinator decides unless marked Dan)

| ID | Decision | Recommendation (default if unanswered) | Blocks |
|---|---|---|---|
| D-01 | Where marketplace.json lives and what it points at | Keep root `.claude-plugin/marketplace.json`, set `source` to `./temenara`. Submitted folder `temenara/.claude-plugin/` holds only plugin.json and icon.png | T01, T05 |
| D-02 | Which repo-root files move into `temenara/` | Move README (plugin version), CONNECTORS.md, SECURITY.md, LICENSE, NOTICE into `temenara/`. Keep a repo README at root with badges and images (not submitted). `assets/` stays at root, only `icon.png` is copied in | T01, T05 |
| D-03 | Fate of `hooks/` | `git mv hooks _to_delete/hooks` in T01 so T02 can read guard logic. Permanent removal at Phase 5 with Coordinator approval | T01, T02 |
| D-04 | Canonical wording of the four hook-replacement behaviours (send guard, contact guard, session start, result scan) | Opus-reviewed text in one reference file, reused verbatim by all skills. Never claims enforcement | T02, T03 |
| D-05 | Do agent `tools:` lists breach "tool grant" rule | No. Evidence: report 1 did not flag them. Keep. Confirm at first real validation | T07 |
| D-06 | `scripts/private-terms.txt` | Move to `dev-tools/private-terms.txt`, keep gitignored, update `.gitignore` | T01, T06 |
| D-07 | Version bump and changelog | 1.0.0 to 1.1.0 at release only (Phase 5) | T50 |
| D-08 | `setup` vs `practice-setup` vs `practice-profile` overlap | Opus design thread decides. Default: `setup` becomes the single entry point and routes to `practice-setup` | T10 |
| D-09 | Artefacts: ship HTML templates or spec text only | Spec text only, Claude builds HTML at run time. No remote code, no scripts | T20 |
| D-10 | Email builder replacement | Opus designs a Markdown template library replacing the Python builder, then Sonnet implements | T04 |
| D-11 | One-click "send to project thread" feasibility | Opus checks what artefacts can actually do. Default: copy-to-clipboard plus a named target project. Never promise a send the runtime cannot do | T20 |
| D-12 | 13.1 legal documents licensing | **Dan, critical.** Recommend plugin ships only an official URL registry and a fetch procedure, never body text. Fetch writes to the user's own project. Default applied if no answer | T13 |
| D-13 | When Dan runs a real Anthropic validation | After Phase 2 (baseline 7 of 7) and at Phase 5 | G2, G5 |

## 4. Finding tickets (report order)

| Ticket | Finding | Action | Thread | Verify |
|---|---|---|---|---|
| F01 | Command hooks | Remove all hooks, no `hooks` key anywhere | T02 | `find temenara -name 'hooks*'` empty, grep `hooks` in plugin.json, settings, frontmatter empty |
| F02 | Prompt hooks | Same removal | T02 | as F01 |
| F03 | Disallowed files (`hooks/scripts/common.py`) | Remove every `.py`, `__pycache__`, package file, `.DS_Store` from `temenara/` | T01, T02, T04 | dev-tools validator file-type rule |
| F04 | Hook approves or changes input | Moot after removal. Replace send guard text with instructions | T02 | no hook files; send guard text present, no claim of enforcement |
| F05 | Image runnable by code (plugin.json names assets/icon.png) | Icon at `.claude-plugin/icon.png`, no reference from scripts or settings | T05 | plugin.json `icon` path resolves, no script names it |
| F06 | Credential read (3 items) | Remove test_hooks.py, templates_generator.py. Reword README credential-store text. Check no `${ENV_VAR}` or PORTAL_PASSWORD text remains | T04, T05, T02 | grep for env and credential patterns returns nothing |
| F07 | Scripts not followed (4 hook scripts) | Removed with hooks | T02 | no `.py` in `temenara/` |
| F08 | `icon` key unknown | No action, keep key, change path only | T05 | key present |
| F09 | README credential and badge host | Remove shields.io badges from the plugin README, drop credential-store wording. Root README may keep badges (not submitted) | T05 | grep `shields.io` in `temenara/` empty |
| F10 | Download-and-run in tool-policy.json | Reword or drop the `curl\|wget` regex text near line 274 and any matching line | T02 | pattern scan clean |
| F11 | Icon location | `.claude-plugin/icon.png` copied from brand icon (check against brand package icon.png) | T05 | file exists, 512 px PNG |
| F12 | Prompt hooks uninspected | Moot after removal. Contact-guard text goes into skill | T02 | no hooks |
| F13 | Images passed unread (11 assets) | Only icon.png ships. `assets/` stays at repo root | T01, T05 | `find temenara -name '*.png'` returns one file |
| F14 | Hook command as one string | Moot after removal | T02 | no hooks |
| F15 | Frontmatter quoting | Quote `practice-profile` description. Sweep every SKILL.md, agent and later command | T02, T07 | validator quoting rule clean |

## 5. Enhancement tickets

| Ticket | Scope | Design (Opus) | Build (Sonnet) | Files |
|---|---|---|---|---|
| E13.1 Legal documents fetch | Official URL registry per body (UK first: BACP, UKCP, BPS, HCPC, NCPS), fetch procedure, dated source records, "not retrieved, fetch manually" rule | T10 (with D-12) | T13 | new files under `temenara/skills/practice-setup/references/legal-fetch/` |
| E13.2 Project setup recommendation | Stop outside a Project, suggest name, "What do you want to work on?" answer, Claude-only vs local root, context docs, taxonomy 01 to 07, ID rules IND-000, CPL-000-A/B | T10 | T12 | new file `.../references/project-recommendation.md` |
| E13.3 Practice Operations artefacts and Design Agent | References (layout, grids, spacing, cards, data display, specs), tools dashboard spec, "What do you need to do?" prompt builder, suggestions engine spec, Design Agent, commands | T20 | T21 refs, T22 skills and commands, T23 agent | new `skills/practice-tools/**`, `commands/**`, `agents/design-agent.md` |
| E13.4 Setup interview | First-run interview using cold-start-interview and journey-mapping patterns, resumable, replaces session-start | T10 | T11 | `skills/setup/**`, `skills/practice-setup/SKILL.md` |
| E13.5 UX, flow, consistency | Naming and tone standard (early), "Use when" descriptions, boundaries, hand-over lines, final sweep | T09 (standard) | T31 (sweep) | frontmatter and boundary lines across all skills, agents, commands |

## 6. Proposed thread split

Model rule from section 0: Opus for planning, architecture and design decisions. Sonnet for implementation and write-ups of decided plans.

| Thread | Phase | Model | Depends on | Files owned | Not to touch |
|---|---|---|---|---|---|
| T01 Move plugin into temenara/ | 1 | Sonnet | D-01, D-02, D-03, D-06 | whole repo tree (git mv only), `.gitignore` | file contents |
| T02 Remove hooks, convert behaviours | 1 | Sonnet | T01, D-04 | `temenara/config/**`, `skills/practice-guardrails/**`, `risk-language-stop/**`, `contact-standards/**`, `practice-profile/**`, `agents/send-gate-reviewer.md` | other skills, agents, README |
| T03a Scrub hook references, skills A to M | 1 | Sonnet | T02 canonical text | remaining `skills/*` from `automations` to `month-end-close` except email-client and files above | T02 and T04 files |
| T03b Scrub hook references, skills N to Z and agents | 1 | Sonnet | T02 canonical text | remaining `skills/*` from `monday-brief` to `year-end-pack`, plus `agents/*` except send-gate-reviewer | T02 and T04 files, plugin-upkeep |
| T04 Replace email builder with Markdown | 1 | Opus design then Sonnet | T01, D-10 | `skills/email-client/**` | all others |
| T05 Manifest, icon, README, SECURITY, CONNECTORS | 1 | Sonnet | T01, D-01, D-02 | `temenara/.claude-plugin/**`, root `.claude-plugin/marketplace.json`, both READMEs, SECURITY, CONNECTORS, LICENSE, NOTICE | skills, agents, config |
| T06 Local validator and CI | 1 | Sonnet | T01 | `dev-tools/**`, `.github/**`, `skills/plugin-upkeep/**` | rest of plugin |
| G1 Phase 1 gate | 1 | Coordinator | T02 to T06 | none | validator clean on 01 to 07, 10 to 14 |
| T07 Frontmatter quoting and lint sweep | 2 | Sonnet | G1 | frontmatter lines only, all skills and agents | bodies |
| G2 Phase 2 gate, Dan runs real validation (D-13) | 2 | Coordinator | T07 | none | zero warnings baseline |
| T09 Naming, tone and frontmatter standard (13.5 part 1) | 3 | Opus | G2 | `docs/specs/standards.md` | plugin files |
| T10 Setup family design (13.1, 13.2, 13.4, D-08, D-12) | 3 | Opus | T09 | `docs/specs/setup-family.md` | plugin files |
| T11 Build setup interview | 3 | Sonnet | T10 | `skills/setup/**`, `skills/practice-setup/SKILL.md`, `practice-profile/references/**` | new reference dirs of T12, T13 |
| T12 Build project recommendation reference | 3 | Sonnet | T10 | `skills/practice-setup/references/project-recommendation.md` | everything else |
| T13 Build legal-fetch registry | 3 | Sonnet | T10, D-12 | `skills/practice-setup/references/legal-fetch/**` | everything else |
| T20 Practice tools and Design Agent design (E13.3, D-09, D-11) | 3 | Opus | T09 | `docs/specs/practice-tools.md` | plugin files |
| T21 Build design references | 3 | Sonnet | T20 | `skills/practice-tools/references/**` | rest |
| T22 Build practice-tools skills and commands | 3 | Sonnet | T20 | `skills/practice-tools/SKILL.md`, other new `skills/*` named in spec, `commands/**` | rest |
| T23 Build Design Agent | 3 | Sonnet | T20 | `agents/design-agent.md` | rest |
| G3 Phase 3 gate | 3 | Coordinator | T11 to T23 | none | skill-reviewer and skills-qa pass per new or changed skill |
| T40 Docs: README, setup guide, runbooks | 4 | Sonnet | G3 | `temenara/README.md`, `docs/guides/**` | skills |
| T31 Consistency pass (13.5 part 2) | 5 | Sonnet, Opus review | T40 | frontmatter and boundary lines across plugin | structure |
| T50 Final validation and release checklist | 5 | Sonnet | T31 | `docs/release/**`, version and changelog (D-07) | everything else |
| G5 Dan approval | 5 | Coordinator and Dan | T50 | none | submit only after approval |

## 7. Parallelism

- Strictly serial first: T01 alone (it touches every path).
- Parallel batch A after T01 (file sets disjoint): T02, T04, T05, T06. T03a and T03b start when T02 publishes the canonical wording.
- Parallel batch B after G2: T09 first, then T10 and T20 together (design only, docs/specs). Builds after: T11, T12, T13 together (T11 owns SKILL.md, T12 and T13 write new reference files only), and T21, T22, T23 together.
- Shared-file watch list: `plugin.json`, README, CONNECTORS, marketplace.json belong to T05 only. `practice-profile/**` belongs to T02 in Phase 1 and T11 in Phase 3, never both at once.

## 8. Items for the Coordinator

1. Approve D-01, D-02, D-03, D-06 before T01 starts (all reversible).
2. D-12 is the only decision that may need Dan (legal and licensing). Default stated above.
3. The four missing mattpocock skills are replaced by fallbacks. Index and instructions still name them. Index fix goes through `writing-for-agents` (also fix `dashboard-build`).
4. Report text calls `hooks/tests/test_hooks.py` a credential finding: removing the file is enough, no rewrite.
5. Not verified here: Anthropic's real validator behaviour on `tools:` in agents, and on `${CLAUDE_PLUGIN_ROOT}` pointers in skill text. Both are judged low risk from the first report and need the first real run to confirm.
