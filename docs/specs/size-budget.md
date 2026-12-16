# Size budget for the Temenara plugin

Date (UK): 15 Dec 2026. Author: size-budget design thread (Opus). Read-only on `temenara/`; all figures measured on branch `claude/t01-move-plugin-into-temenara` at commit 21ff0eb. Re-measure before each ticket.

## 0. Answer

- Real position: **529.8 KiB** of non-image text (542,548 bytes, 1 KiB = 1024). Limit is 500 KiB, each file under 256 KiB, at most 512 files. Largest file is 20.2 KiB, 156 files in all, so only the total is a problem.
- Hidden problem: 21 `.DS_Store` files add **138 KiB** (668 KiB with them). They are blocking on their own and must go first.
- Phase 3 will add about 126 KiB if built as currently imagined (section 3).
- Plan: cut about 154 KiB by deduplication and tightening (7 tickets, section 4), cap Phase 3 at 90 KiB, finish at about **466 KiB**, 34 KiB under the limit. Local checker warns at 460, fails at 480.
- Recommendation if still over: split into a core plugin and a second "studio" plugin (section 5, option D). Do not build a remote MCP server or runtime-fetched libraries unless split fails.

## 1. Measured inventory

Commands: `find temenara -type f ! -name '*.png' ...| xargs cat | wc -c`, per-folder and per-file `wc -c`. KiB, `.DS_Store` excluded unless stated.

| Area | KiB | Notes |
|---|---|---|
| skills/ (51 folders, 126 files) | 387.0 | 520.0 with 132 KiB of `.DS_Store` |
| agents/ (15) | 62.9 | 10.2 of it is tool lists |
| config/ (7) | 48.3 | tool-policy.json 20.2, connector-routing.json 18.0 |
| root: README 9.5, CONNECTORS 8.6, LICENSE 11.1, SECURITY, NOTICE | 30.7 | LICENSE and README are required |
| .claude-plugin/ | 0.8 | icon is a PNG, not counted |
| **Total** | **529.8** | md 471.5, json 47.1 (plus LICENSE/NOTICE) |

Skills over 12 KiB: email-client 91.5, practice-profile 27.4, ethics-and-compliance 26.9, practice-guardrails 25.6, client-lifecycle 22.4, practice-setup 22.3, practice-hub 20.3, automations 17.8, notion-brain 17.5, practice-voice 17.1, waiting-list 16.0, tax-mtd-self-assessment 15.5, sops-and-runbooks 15.4, systems-health 15.3, renewals-compliance 14.6, finance-summaries 14.1, month-end-close 13.8, contact-standards 13.1, plugin-upkeep 12.9, website-domain-email 12.3. Twenty-two command-style stub skills are all under 2 KiB (about 17 KiB together) and are not worth touching.

Top 20 real files (KiB): tool-policy.json 20.2, connector-routing.json 18.0, email-client/SKILL.md 14.0, email-client/templates/_shared.md 12.9, email-client/blocks.md 11.3, LICENSE 11.1, README 9.5, practice-setup/SKILL.md 9.1, practice-profile/notion-map.md 8.9, email-client/template-details.md 8.7, ethics-and-compliance/SKILL.md 8.7, CONNECTORS.md 8.6, practice-guardrails/SKILL.md 8.5, monthly-invoicing 8.3, waiting-list 8.3, guardrails.md 8.2, practice-hub/integration-map.md 7.8, tax-mtd 7.1, notion-brain 6.9, renewals-compliance 6.6.

## 2. Duplication analysis

| Source of bloat | KiB now | Finding |
|---|---|---|
| "Practice boundaries" section | 54.5 | Same 9 bullets copied into 28 skills (each line appears 28 times, about 1.9 KiB per skill). Biggest single win. |
| Agent boilerplate | 17.1 | Lines repeated in 12 to 13 of 15 agents: not a clinician, STOP wording, read-only, codes-only, missing-tool fallback, "never open clinical material". |
| Agent tool lists | 10.2 | Each tool listed in up to three spellings (`mcp__Resend__`, `mcp__claude_ai_Resend__`, `mcp__resend__`). |
| Skill and agent descriptions | 23.7 | Average 360 bytes, longest 764 (practice-profile). Triggers are good but verbose. |
| Email templates | 46.0 (18 files) | Every template repeats "Layout, top to bottom" (7.6), "Variables and fallbacks" (9.9), "Plain text" (5.8) beside `_shared.md`, `blocks.md` and `template-details.md`, which cover the same ground. |
| tool-policy.json | 20.2 | 46 rules; most `reason` strings restate "Nothing is deleted in this practice. Archive, void...". No hook reads it now, it is guidance only, and one reference file points at it. |
| connector-routing.json | 18.0 | Repeats `"directory (seen in the Claude directory on 15 December 2026)"` per option; `guard` text duplicates tool-policy and CONNECTORS.md. |
| CONNECTORS.md | 8.6 | Restates connector-routing.json in prose. |
| Overlapping skills | about 30 | practice-guardrails (25.6), ethics-and-compliance (26.9), practice-profile maps (notion-map 8.9, integration-map 7.8, workspace-layouts 2.7) cover overlapping rules and layouts. |
| Other repeated sections | about 15 | "Companion tools" 6.3, "Additional resources" 4.3, "When to invoke" 4.3. |

All lines of 40+ characters repeated 3 or more times total about 72 KiB of removable bytes. JSON whitespace is only about 9 KiB, so minifying is the wrong lever (it hurts review); deduplicating values is the right one.

## 3. Target budget (KiB, end state)

| Area | Now | Target | Method |
|---|---|---|---|
| email-client | 91.5 | 58 | consolidate template specs (T5) |
| other skills | 295.5 | 216.5 | boundaries, descriptions, overlaps, tightening (T3, T6, T7, T8) |
| agents | 62.9 | 45.9 | shared rules file, tool dedupe (T4) |
| config | 48.3 | 28.3 | compact policy and routing (T2) |
| root docs | 30.7 | 25.7 | CONNECTORS to a short pointer (T2) |
| .claude-plugin | 0.8 | 0.8 | |
| **Existing content** | **529.8** | **375.2** | −154.6, matches section 4 |

Ticket savings sum to 154 KiB (section 4), so plan on **376 KiB** after tickets.

Phase 3 estimate against hard caps:

| Addition | Estimate | Hard cap |
|---|---|---|
| Legal sources registry (UK, other countries, index) plus fetch skill and agent (each registry file under 12 KiB, D-12: URLs only, no body text) | 30 | 26 |
| Setup interview and Claude Project recommendation | 18 | 14 |
| Practice-tools dashboard spec, manifest relationships, prompt builder, suggestions | 36 | 24 |
| Design references (layout, grid, cards, data display, templated specs) and Design Agent | 29 | 16 |
| Commands (about 8) | 8 | 7 |
| README, setup guide growth | 5 | 3 |
| **Total** | **126** | **90** |

Result: 376 + 90 = **466 KiB**. Headroom 34 KiB (6.8%). Dashboard HTML is built by Claude at run time, so only specs ship. The manifest of installed skills and plugins is generated at run time too; ship only curated relationship hints.

Thresholds for `dev-tools/check_plugin.py`: warn above 460 KiB, fail above 480 KiB, hard fail above 500 KiB; also fail any file over 200 KiB and any `.DS_Store`.

## 4. Reduction plan (Sonnet tickets, in order)

Constraints: T07 (frontmatter and "Use when" lint) edits every SKILL.md and must run alone, so tickets that touch many SKILL.md files wait for it and run one at a time. Each ticket: measure before and after, run `python3 dev-tools/check_plugin.py temenara`, keep behaviour identical, no new files outside section 7 rules. Keep config filenames and top-level keys stable unless the same ticket updates every reader.

| # | Ticket | Owns | Not to touch | KiB saved | Gate |
|---|---|---|---|---|---|
| T1 | Delete `.DS_Store`, add repo `.gitignore` entry, add size thresholds and per-area table to checker | `dev-tools/`, `.gitignore`, `temenara/**/.DS_Store` | skills content | 0 vs 530 (removes 138 blocking) | checker shows 0 `.DS_Store`, prints area table |
| T2 | Config slim: tool-policy.json to short shared reasons keyed by id (about 9), connector-routing.json status to a single top-level note (about 10), CONNECTORS.md to a short pointer plus per-connector table (about 3), drop duplicated `guard` prose | `config/*`, `CONNECTORS.md` | README, any SKILL.md | 25 | JSON parses; every key read by `practice-guardrails/references/guardrails.md` and `practice-setup` still present |
| T3 | Boundaries dedup (after T07): new `skills/practice-guardrails/references/boundaries.md` (about 2.5 KiB, the nine full rules). In each of 28 skills replace the section with 4 inline non-negotiables (setup first, approve the exact action, no clinical material plus risk stop, codes and initials) and one pointer line. Risk-stop wording stays inline in every skill | the 28 SKILL.md files containing the section, boundaries.md | agents, config | 32 | grep shows no skill with all 9 bullets; each skill has the risk-stop line; pointer resolves |
| T4 | Agents: shared `agents/` rules file is not possible (agents/ holds agent files only), so put `skills/practice-guardrails/references/agent-rules.md` (about 2.5 KiB) and leave 3 inline lines per agent (read-only, STOP wording, codes only) plus pointer. Collapse tool lists to the spellings the target surfaces actually use (verify before removing any) | `agents/*.md`, agent-rules.md | skills | 17 | plugin-validator clean; each agent still lists only read tools |
| T5 | email-client consolidation: one spec table per template (subject, from, footer, variables, blocks) replacing three repeated sections; merge `template-details.md` into `_shared.md`; keep wording of standard messages | `skills/email-client/**` | everything else | 33 | all 18 templates still render the same variable set (diff variable lists before and after) |
| T6 | Trim descriptions to 300 characters (keep "Use when", triggers, boundaries), remove "Companion tools", "Additional resources" and "When to invoke" where they only list names already in the body | all SKILL.md and agents frontmatter and those sections | bodies otherwise | 12 | skill-reviewer pass on a sample of 10; trigger phrases preserved |
| T7 | Overlap merge: practice-guardrails, ethics-and-compliance, practice-profile and practice-hub maps; remove rules stated in both | those four skills | others | 15 | no rule lost: list of rules before and after attached to handoff |
| T8 | Terse pass on the 13 long-tail skills of 12 to 17 KiB (automations, notion-brain, practice-voice, waiting-list, tax-mtd, sops-and-runbooks, systems-health, renewals-compliance, finance-summaries, month-end-close, contact-standards, plugin-upkeep, website-domain-email), roughly 10 percent each, per section 18 style | those 13 | rest | 20 | skills-qa on each; no changed safety line |

Total saved T2 to T8: **154 KiB** (25+32+17+33+12+15+20). Order: T1, T2 (parallel with T5, disjoint files), then T07 finishes, then T3, T6, T7, T8 one at a time (all touch SKILL.md), T4 any time after T3 because it points at the same guardrails folder. Re-measure after T3 and T5; those two hold 65 of the 154.

Risk notes:
- T3 and T4 move safety wording behind a pointer. Cross-skill links rely on `${CLAUDE_PLUGIN_ROOT}` (supported in Claude Code, unconfirmed in Chat and Cowork per project memory). Hence the four non-negotiables, especially the risk stop, stay inline. Never rely on the pointer alone.
- T4 collapsing tool spellings could break a surface; verify against a live session first or skip that part (saves about 5 of the 17).
- T6 shortens triggers; check discovery still works on a few prompts.

## 5. If still over budget

Decision point: after T8 plus Phase 3 first drafts, if total is above 480 KiB, or Phase 3 breaks its caps by more than 10 percent.

| Option | What | Pros | Cons |
|---|---|---|---|
| A. Cut more | Drop or merge low-use skills, shrink caps | No infrastructure, safe for review | Loses features Dan asked for |
| B. Remote MCP server hosting legal registry and design references | Plugin ships a pointer, server serves content | Removes size pressure entirely; central updates | Costs money and upkeep (needs Dan's approval to spend), uptime and privacy surface for a clinical-adjacent product, `userConfig` ignored in Cowork so auth is awkward, reviewers scrutinise non-Verified orgs' remote servers, a second thing to secure |
| C. Fetch at runtime from URLs | Skill tells Claude to read pinned URLs (for example a repo page at a commit) | Cheap, no server | Network and allowlist dependence, offline failure, content could change and act as instructions (policy 2F: fetched text is data only), may trip the download-and-run rules |
| D. Split into two plugins | `temenara` core (admin, finance, comms, compliance) and `temenara-studio` (dashboard, Design Agent, design references) | Each gets its own 500 KiB; no runtime dependency; fits section 7 | Two submissions and listings, brand and naming decision for Dan, cross-plugin links must degrade gracefully |
| E. Hybrid | D for design and dashboard, C only for long optional reading lists | Smallest core | More moving parts |

**Recommendation: D.** It is the only route that keeps everything offline, inside the rules and free. Note D-12 already keeps legal text out of the plugin (users fetch copies into their own project), so the legal registry is not the size risk; the design references and dashboard are, and they split cleanly. Escalate the plugin name and listing question to Dan via the Coordinator only if the decision point is hit. Do not build B or C by default.

## 6. Open items and assumptions

- 1 KiB = 1024 bytes assumed; Anthropic's counter is not published in what we have. Confirm with the portal Validate button at G2.
- `.DS_Store` presence in the "530" figure is not confirmed; the figure excluded them. Either way T1 is required.
- Phase 3 estimates are mine; design threads should treat the caps as acceptance criteria and report actual bytes in handoffs.
- `docs/specs/legal-*.md` say registry files under 12 KiB each and total well under 500; the cap above (26 KiB for legal) is one more constraint for that thread.
