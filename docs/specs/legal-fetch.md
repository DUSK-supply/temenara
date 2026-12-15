# Design: legal documents fetch (enhancement 13.1)

Status: design for T13 (Sonnet build). Author: T10a (Opus). Date: 15 Dec 2026.
Decision basis: D-12 answered by Dan, 15 Dec 2026 16:55. Registry draft: `docs/specs/legal-sources-registry.md`.

## 1. Intent

When a practitioner has chosen their country and accrediting or governing bodies, Claude finds each body's official ethics, conduct, complaints and compliance documents, and writes dated Markdown copies and summaries into the practitioner's own store. The plugin ships an indexed list of official URLs. It ships no body text.

Goals
- One indexed registry of official URLs per country and body, shipped as Markdown reference files.
- A fetch procedure that is adaptive, resumable, honest about what it could not retrieve, and writes to the store the practitioner chose.
- A freshness procedure that tells the practitioner when a source has changed, moved or vanished.

Non-goals
- No bundled copies of any body's text (D-12).
- No scripts, hooks or code in the plugin. No local-command MCP server.
- No legal, clinical or tax advice. The copies support the practitioner's own judgement.
- No claim of currency without a source URL and a date.

Anti-goals (a failure even if it technically works)
- A copy saved without source URL, fetched date and re-check date.
- An invented rule, or a paraphrase presented as the body's own words.
- A silent overwrite of a copy the practitioner has annotated.

## 2. Decisions taken (all reversible, for the decision log)

| # | Decision | Reason |
|---|---|---|
| L1 | One new skill `legal-sources` owns the fetch and freshness procedures. `practice-setup` hands over to it at the "qualifications and ethical framework" step. No new agent. | Index and work map say build on existing skills. Setup already collects `ethics_bodies`. A new agent adds nothing a skill cannot do. |
| L2 | `policy-drift-watcher` (existing, read-only) gains the saved copies and the registry as sources for its drift check. | Smallest change, no duplicate agent. |
| L3 | Registry lives at `temenara/skills/legal-sources/references/registry-<country>.md`, one file per country, plus `index.md` with the schema. Cross-link from `ethics-and-compliance/references/country-matrix.md`. | Keeps ownership clean. The work map's `practice-setup/references/legal-fetch/` path also works if T13 prefers it. |
| L4 | Storage targets, by the practitioner's saved choice `legal_store`: `project`, `local_folder`, `notion`, `custom_folder`. | Matches Dan's list. Section 4. |
| L5 | Full-text copies are for the practitioner's private reference only. If a source states that reproduction is not allowed, or the licence is unclear, save a short summary and the link, not the full text. | Copyright prudence without blocking D-12. |
| L6 | Firecrawl and Notion are optional. Without Firecrawl, use WebFetch and WebSearch. Without Notion, fall back to `project` or `local_folder`. | Section 7. |
| L7 | `tools:` in plugin agent frontmatter and `${CLAUDE_PLUGIN_ROOT}` in skill text stay. No MCP server is built. | Section 8. |
| L8 | Every registry URL carries a status: `ok` (direct request returned 200 on 15 Dec 2026), `ok-fc` (resolved through Firecrawl; a direct request returned 403 to an automated client), or `unverified`. | Honest status. |

## 3. Skill shape: `skills/legal-sources/SKILL.md`

Frontmatter (quote any value containing `: ` or `#`):
- `name: legal-sources`
- `description: "Use when the practitioner has named their country and accrediting or governing bodies and wants their ethical framework, code of conduct, complaints and compliance documents saved to their own files, or wants saved copies checked for changes. Not for legal advice, and not for writing the practice's own policies (see ethics-and-compliance)."`
- `argument-hint: "[optional: a body such as BACP, or 'check']"`

Body, in order, terse and imperative:
1. Practice boundaries block (as every skill).
2. First instruction: read the practice profile. If `country` or `ethics_bodies` is missing, hand back to `practice-setup`. Do not ask what the profile already answers.
3. Modes: `fetch` (default), `check` (freshness), `add` (a body not in the registry).
4. Fetch procedure (section 5).
5. Freshness procedure (section 6).
6. Storage rules (section 4).
7. Not done here, and where to hand over: policy drafting, complaints handling and incidents go to `ethics-and-compliance`; renewal dates to `renewals-compliance`. Claude never contacts a body.

References in the skill folder:
- `references/index.md`: schema, status codes, taxonomy, how to add a body.
- `references/registry-uk.md`, `registry-ie.md`, `registry-us.md`, `registry-ca.md`, `registry-au.md`, `registry-nz.md`: entries, from the registry spec.
- `references/file-header.md`: the header every saved copy carries (section 5, step 6).
- `references/freshness.md`: drift states and report layout (section 6).

Size: each registry file under 12 KiB. Total plugin non-image text stays well under 500 KiB.

## 4. Storage targets

Saved in the practice profile as `legal_store`, plus `legal_store_path` where a path applies. Ask once, at the end of the ethics-bodies step, and offer the default setup already points to (a connected folder means `local_folder`, a Notion connection means `notion`, a Claude Project means `project`).

| Target | How Claude writes | Notes |
|---|---|---|
| `project` | Produce each copy as a Markdown file in the Project's files where that is possible; otherwise present each file for the practitioner to add to the Project's knowledge, and keep a one-line entry in Project memory (body, document, fetched date). | A cloud Project may not be writable by Claude. Say so plainly and hand over the files. Folders follow 13.2 under `04 Legal & Compliance`. |
| `local_folder` | Write under the practitioner's connected root: `Legal & Compliance/<taxonomy folder>/<body>/`. | Needs a connected folder. Never write outside it. Show the path list before writing. |
| `notion` | Create or update rows in a "Legal sources" database through the Notion connector, following `notion-brain/references/notion-conventions.md`. Copy text goes in the page body. | Optional. Ask before creating the database. |
| `custom_folder` | As `local_folder`, at the path in a `legal_docs_folder` plugin option. | Needs a non-sensitive `userConfig` string option (T05 owns `plugin.json`). Optional. |

Taxonomy (inside whichever store):
- `Ethics and conduct/<body>/`: ethical framework, code of ethics, code of conduct
- `Complaints and discipline/<body>/`: complaints and fitness to practise procedures, sanctions
- `Registration and compliance/<body>/`: supervision, re-registration, safeguarding, service-user agreement, social media, CPD
- `Regulators and law/<country>/`: statutory regulators, data and records guidance
- `_sources/registry-snapshot.md`: registry rows used, with checked dates

Privacy: these are public professional documents. Never put client names, client notes or clinical detail in this store.

## 5. Fetch procedure (resumable, one question at a time)

1. Read the profile. Build the list: every body in `ethics_bodies`, plus the statutory regulator if one applies. Show it and ask only about gaps (a body not in the registry, a country not covered).
2. Ask `legal_store` if unset. Save the answer.
3. For each body, read its registry rows. Fetch each row whose document type the practitioner wants (default: all of `ethics`, `conduct`, `complaints`, `compliance`).
   - With the Firecrawl connector, scrape the page or PDF. Otherwise use WebFetch. If a page is blocked to automated clients and Firecrawl is absent, mark `not retrieved, fetch manually`, give the URL, move on.
   - Read PDFs through the document reader or Firecrawl parse. Run no command.
4. Read the page's own date, version or "effective from" line. If the registry lists two versions of one document (for example BACP 2018 and 2026), save the one the body's page says is in force, mark the other `superseded or pending`, and say which.
5. Apply the licence rule (L5): full copy, or summary plus link.
6. Write the Markdown file with this header, then the body:

```
---
title: "<document title>"
body: "<BACP>"
country: "UK"
doc_type: "ethics | conduct | complaints | compliance | guidance"
source_url: "<official URL>"
fetched: "<YYYY-MM-DD>"
recheck_by: "<YYYY-MM-DD>"
version_or_effective: "<as stated by the source, or 'not stated'>"
copy_type: "full | summary"
status: "current | superseded | not retrieved, fetch manually"
---
Copy for the practitioner's own reference. Copyright stays with the publisher. Check the source before relying on it. This is not legal advice.
```

7. Re-check dates: 6 months for ethical frameworks and conduct rules, 3 months for complaints and fitness-to-practise procedures, 12 months for general policies. Offer to add these as reminders through `renewals-compliance`.
8. After each body, save progress: rows done, files written, rows `not retrieved`. A later run resumes at the first row without a saved file.
9. Finish with a table: body, document, status, store path, re-check date. Lead with what could not be retrieved. Never state that a document is current beyond what the source page and its date support.

Failure rules
- Moved or wrong URL (404, or a redirect to a home page): mark `unreachable`, search the body's own site once for the new location, show it to the practitioner before saving, never guess.
- Text unreadable or partial: do not save a full copy. Mark `not retrieved, fetch manually`.
- A body not in the registry: `add` mode. Search the body's own domain only, ask the practitioner to confirm the URLs, then append rows with status `unverified`.

## 6. Freshness (instructions only, no hooks, no scripts)

Layer A: the plugin's registry. Dan's maintenance job, not run on practitioner machines.
- Use `/firecrawl:firecrawl-monitor` on the index pages marked `watch` in each registry file, with change tracking on page content. Route alerts to Dan through the monitor's own email or webhook.
- Use the `/design-superpowers:ds-manage` drift and health pattern as the review template. Each row is `healthy`, `drifted` (page changed or a newer version appears), `moved` (redirect or 404) or `gone`. Fix rows, update `checked`, release as a plugin update.
- Cadence: monthly for `watch` pages, every release for all rows.

Layer B: the practitioner's copies, through `legal-sources` in `check` mode.
1. Read each saved copy's header (`source_url`, `fetched`, `recheck_by`, `version_or_effective`).
2. For each due copy (or all, on request), fetch the source again. Compare title, version or effective date and headings with the saved copy.
3. Report a table: copy, state (`unchanged`, `drifted`, `moved`, `gone`, `unreachable`), what changed in plain words, proposed action.
4. Never overwrite. For `drifted`, offer a new dated file, keep the old one, and note which supersedes which. Pass the practitioner's own policies that may now be out of step to `policy-drift-watcher` via `ethics-and-compliance`.
5. Scheduling: offer once a monthly scheduled task "Legal sources check", using the plugin's existing scheduled-task pattern. Create nothing without a yes. With Firecrawl connected, the practitioner may instead run `firecrawl-monitor` on their saved source URLs. Neither is required.

## 7. Connectors: optional, with fallback

| Connector | Used for | Without it |
|---|---|---|
| Firecrawl | Scrape pages and PDFs, search a body's site, monitor changes | WebFetch and WebSearch. Blocked pages become `not retrieved, fetch manually` with the URL. |
| Notion | Store target `notion` | Offer `project` or `local_folder`. |
| Connected local folder | Store target `local_folder` | Offer `project`. |

List both connectors as optional in `CONNECTORS.md` (T05). No `.mcp.json` ships. No credentials are collected.

## 8. Anthropic acceptance: `tools:` in agents and `${CLAUDE_PLUGIN_ROOT}` in skill text

Question: do these block submission, so that an MCP server would be needed instead?

Findings
1. Claude Code's plugin docs treat `tools` as a normal agent field. The fields ignored for plugin agents are `permissionMode`, `hooks`, `mcpServers` and `initialPrompt`. Source: code.claude.com/docs/en/plugins/components, "Frontmatter fields in plugin agents" (read 15 Dec 2026).
2. The same docs say `${CLAUDE_PLUGIN_ROOT}` written in the Markdown body of skills, commands and agents is substituted inline when the content loads. Source: code.claude.com/docs/en/plugins/manifest-reference, "Environment variables" (read 15 Dec 2026).
3. The validation report's rule is narrower than "no tools". It flags a Markdown file "in another commands or agents folder" that holds `hooks`, `mcpServers`, a tool grant or a `!` shell line. "Another" most plausibly means folders other than the plugin's own `commands/` and `agents/`. The report raised no finding against the 15 existing agents, which all carry `tools:`. This reading is an inference.
4. The report's `CLAUDE_PLUGIN_ROOT` findings (07 and 14) concern commands in hooks and MCP configs that run scripts. A path in skill prose is not a command.

Conclusion: not a blocking issue on the evidence available. Residual risk is point 3. Mitigation: Dan's real validation run is the proof. If it flags agent `tools:`, remove the field from those agents (they then inherit tools) before considering any server.

An MCP server is not recommended. A remote server must be hosted and maintained, needs its own privacy review for therapy practices, and a local-command server is refused for a non-Verified organisation. The registry and procedure deliver the same result with no hosting.

## 9. Build notes for T13 (Sonnet)

Files owned: `temenara/skills/legal-sources/**` (new).
Touch with the owner's agreement: one hand-over line in `practice-setup/SKILL.md` step 4; one pointer in `ethics-and-compliance/references/country-matrix.md`; `policy-drift-watcher` source list; profile fields `legal_store` and `legal_store_path` (when T11 does not hold `practice-profile`).
Not to touch: `plugin.json`, README, CONNECTORS (T05).

Steps:
1. Create `references/index.md` and the six registry files from `docs/specs/legal-sources-registry.md` -> verify: row count equals the spec, every URL begins `https://`, statuses carried over.
2. Write `SKILL.md`, `file-header.md`, `freshness.md` from sections 3 to 6 -> verify: description starts "Use when", frontmatter parses, values with `: ` quoted.
3. Run `/plugin-dev:skill-reviewer` and `/legal-builder-hub:skills-qa` -> verify: both pass.
4. Run the section 7 rule checks in `dev-tools/check_plugin.py` -> verify: no forbidden file type, no `@.` reference, no download-and-run text.

Writing rules: UK spelling, no em dashes, terse imperative lines, no client data.

## 10. Open items for the Coordinator

- Confirm "ACC" means the Association of Christian Counsellors (acc-uk.org, a PSA accredited register). The registry assumes so.
- BACP shows both a 2018 and a 2026 Ethical Framework. Step 4 of the fetch resolves this at run time. Check the 2026 effective date before release.
- BABCP's 2026 Standards PDF found in search is marked "Proposed". It is not registered. Re-check at release.
- COSRT and BPC returned 403 to a direct automated request; the pages resolved through Firecrawl (COSRT scrape, BPC search index). Run release checks through Firecrawl, not curl.
- Licence rule L5 is a prudent default, not legal advice. A body-by-body permissions review would be a separate task.
