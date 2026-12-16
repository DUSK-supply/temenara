# Freshness

Instructions only. Nothing here runs by itself.

## Check mode

1. Read each saved copy's header: `source_url`, `fetched`, `recheck_by`, `version_or_effective`.
2. For each copy due (or all, on request), fetch the source again. Compare title, version or effective date, and headings with the saved copy.
3. Report a table: copy, state, what changed in plain words, proposed action.

| State | Meaning |
|---|---|
| `unchanged` | Same title, version and headings |
| `drifted` | Page changed, or a newer version appears |
| `moved` | Redirect or 404; new address found on the body's own site |
| `gone` | Document no longer published |
| `unreachable` | Could not be read this time |

4. Never overwrite. For `drifted`, offer a new dated file, keep the old one and note which supersedes which. Pass the practice's own policies that may now be out of step to policy-drift-watcher, through ethics-and-compliance.
5. Lead with what needs the practitioner's attention. Never say a document is current beyond what the source page and its date show.

## Scheduling (optional, offered once)

Offer a monthly scheduled task "Legal sources check" using the plugin's scheduled-task pattern in `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/routines.md`. Create nothing without a yes. With Firecrawl connected, the practitioner may instead monitor their saved source addresses with the Firecrawl monitor. Neither is required.

## Registry upkeep (the plugin author, not run on practitioner machines)

Monitor the registry rows marked `watch` (Y) each month with change tracking, review each row as `healthy`, `drifted`, `moved` or `gone`, update `checked`, and release the plugin update. Re-check every row at each release.
