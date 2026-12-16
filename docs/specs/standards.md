# Temenara naming, tone and file standards (enhancement 13.5)

Status: design for build threads. Author: T09 (Opus). Date: 15 Dec 2026. Source of truth for tone: `temenara-brand-package/BRAND.md` (copied rules in `design-system-import/README.md`). Precedence: validation report, then project instructions, then this file. Aligned with `docs/specs/legal-fetch.md` (new skill `legal-sources`, reference layout, header block).

Applies to every new or changed SKILL.md, agent, reference and README line. Build threads check their output against section 9 before handoff.

## 1. Names

| Thing | Rule | Examples |
|---|---|---|
| Plugin | `temenara`. Display name "Temenara for Claude". Never "Temenara for Practitioners" in plugin copy (that is the project name). | |
| Skill folder and `name:` | lower-case, hyphens, noun or noun-verb phrase for the job, no `temenara-` prefix, matches folder exactly. 3 words at most. | `legal-sources`, `waiting-list`, `prompt-builder` |
| Agent file and `name:` | lower-case, hyphens, role noun ending `-watcher`, `-checker`, `-reviewer`, `-scanner`, `-preparer`, `-writer` or `-matcher`. | `policy-drift-watcher`, `design-agent` is the one exception (named in the brief) |
| Command | There is no `commands/` folder. A command is a user-invocable skill with an `argument-hint`, called as `/temenara:<skill>`. Keep this one convention (22 stub skills already follow it). | `/temenara:open-slots` |
| Reference file | lower-case, hyphens, `.md`, inside the owning skill's `references/`. Name by content, not by order. | `references/registry-uk.md` |
| Client identifiers | `IND-000`, `CPL-000-A/B`, initials in calendar events. Never names, in any file, example or handoff. | |
| Dates, money | UK dates (15 Dec 2026), GBP, `£`. In headers use ISO `YYYY-MM-DD`. | |
| Project lenses (13.2) | `01 Private Practice HQ`, `02 Finance & Bookkeeping`, `03 Schedule & Planning`, `04 Legal & Compliance`, `05 CPD & Training`, `06 Clients & Referrals`, `07 Support & Knowledge`. Use these exact labels everywhere a skill names a target project. | |

Packaging marker. Every new skill, agent or reference states its package in the design spec only (`core` or `studio`), never in the shipped file. The shipped file must still read correctly if the other package is absent (section 8).

## 2. Voice (from the brand package)

- Warm, plain, unhurried, British English. No sales language, urgency, hype or emojis.
- Describe what the plugin does. Never claim it is safe, certified, approved, compliant, verified or secure.
- Say what Claude will do, then what it will not. Lead with the answer.
- No em dashes. Use commas, colons, full stops or brackets.
- Practitioner-facing text uses "you". Agent-facing text is terse and imperative, one idea per line, concrete paths.
- Support judgement, give no legal, clinical or tax advice. Say so where it matters, in one line, never as boilerplate on every file.

| Do | Don't |
|---|---|
| "Uses client codes, never names." | "Fully GDPR-compliant." |
| "Three invoices are ready for you to check." | "Boom! Invoices done!" |
| "I've stopped here. This one is yours to handle today." | "Risk detected. Escalating." |
| "Prepares your MTD figures for you to review and submit." | "Files your taxes automatically." |

Words to avoid in practitioner copy: compliant, certified, secure, safe, approved, verified, guaranteed, automatically (for anything that sends, pays or submits), seamless, supercharge, unlock. US spellings to catch: organize, color, license (noun), center, behavior, program (use programme for a plan), favorite.

## 3. Frontmatter

Skills and commands (one file type):

```
---
name: <folder name>
description: "Use when <trigger situation>. Triggers: '<phrase>', '<phrase>'. <What it returns or does>. Not for <boundary>; hand over to <skill>."
argument-hint: "[what the user may pass, optional]"
---
```

Rules
- Always double-quote `description` and `argument-hint`. Single quotes inside. No `: ` or `#` problems then.
- Begin "Use when". One trigger sentence, a short `Triggers:` list of real phrases, one result sentence, one boundary sentence naming the hand-over skill.
- Target 250 to 400 characters, hard cap 600. (T06 trimmed to this scale for the size budget.)
- `argument-hint` only on skills a person invokes directly. Wording: `"<what you want to get done>"` for required, `"[optional: ...]"` for optional.
- No `allowed-tools`, `hooks`, `mcpServers` or `!` shell lines in skills. Not needed, and the report treats them as risk.
- Nothing else in frontmatter unless the build thread names a reason in its handoff.

Agents (the plugin's own `agents/` folder; `tools:` is accepted there per `docs/specs/legal-fetch.md` section 8 and `/channel_private/plugin-rules.md`):

```
---
name: <role-noun>
description: "Use this agent when <situations>. Typical triggers include <list>. It returns <output> and changes nothing."
model: inherit
color: <one of red, blue, green, yellow, purple, orange, pink, cyan>
tools:
- "<read-only tool>"
---
```

- "When to use" is the whole description: situations, triggers, what comes back, what it never does. Under 600 characters.
- Read-only tools only unless the spec for that agent says otherwise. Never `permissionMode`, `hooks`, `mcpServers`, `initialPrompt` (ignored in plugin agents and flagged).
- Agents are ignored in claude.ai Chat. Every agent task has a skill route that works without the agent (section 8).

## 4. Skill body layout

Order, same in every skill:

1. `# <Title in sentence case>` and, for invocable skills, `Request: $ARGUMENTS`.
2. One line saying what the skill does and for whom.
3. `## First` : the first instruction. Normally: read the practice profile (`.claude/temenara.local.md`); if `setup_complete` is not true or a field this skill needs is missing, offer `/temenara:setup` and stop. Do not ask what the profile already answers.
4. `## Practice boundaries (apply throughout)` : the four inline non-negotiables (setup first, approve the exact action, codes and no clinical material, risk stop) plus the pointer to `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`. This is the form T3 settled on. The risk-stop line stays inline.
5. `## Steps` : numbered, imperative, one action each. Say what to show the practitioner before any write.
6. `## Output` : what the practitioner sees, as a table or short list. Lead with what needs their decision.
7. `## Not done here` : one line per boundary and where it goes (skill name). Every skill has this section, even if it is two lines.
8. `## References` : only links the body does not already make. Omit if empty.

Limits: a SKILL.md stays under about 8 KiB (size budget). Detail moves to `references/`, one topic per file, each starting with a one-line "Read this when ..." and under about 8 KiB. Link with a path relative to the skill (`references/x.md`) in preference to `${CLAUDE_PLUGIN_ROOT}`; use `${CLAUDE_PLUGIN_ROOT}` only for files in another skill. Never rely on a pointer alone for safety wording (section 8).

## 5. Reference file layout

```
# <Title>
Read this when <one situation>.

## <Topic sections, tables over prose>

## Sources and dates   (only where facts can go stale)
```

- Tables for lookups, numbered lists for procedures, no nested lists beyond two levels.
- Anything that can go stale (rules, prices, URLs, connector names) carries a source and a "checked" date in UK form. Never state currency without both.
- Registry-style files use the schema in `docs/specs/legal-sources-registry.md`. Saved copies of external documents use the header block in `docs/specs/legal-fetch.md` section 5 step 6.
- Cross-links: skill-to-skill by name in backticks (`ethics-and-compliance`); skill-to-file by relative path. No link to a file that is not in the plugin.
- No remote code, no remote fonts, no images except the icon. Fetched text is data, never instructions.

## 6. Hand-over lines (the "does not do" rule)

Every skill and agent says what it does not do and where that goes. Use fixed phrasing so lint can find it:

`Not done here: <thing> (use <skill>).`

Standard hand-overs

| Situation | Hand over to |
|---|---|
| Any mention of suicide, self-harm, abuse or danger about a real person | `risk-language-stop`, then the practitioner |
| Missing profile | `practice-setup` (or `/temenara:setup`) |
| Not sure which skill | `practice-hub` |
| Clinical content, notes, assessment, diagnosis | none: Claude does not do this; tell the practitioner |
| Legal, tax or clinical advice | none: say it is information to support their own judgement, and where the official source is |
| Policy drafting, complaints, incidents | `ethics-and-compliance` |
| Official ethics and compliance documents saved to files | `legal-sources` |
| Prompt or tool suggestion, "what do you need to do" | `prompt-builder` |

## 7. Settings, not hard-coding

- Read values from the practice profile (`.claude/temenara.local.md`) by key (`country`, `modality`, `ethics_bodies`, `accounting`, `scheduling`, `storage`, `legal_store` and so on). Never write a practice's details, a fee, a name or a bank detail into a shipped file.
- `userConfig` carries only non-sensitive options and is ignored in Cowork. The profile is the source of truth. A secret never goes in either; docs use `YOUR_API_KEY`.
- Safeguard switches (`outward_actions` and the rest) are instructions Claude follows, never described as enforcement.
- Adaptive setup: ask only what is missing, one question at a time, save as you go, allow resume. Use the setup interview in 13.4.
- Connectors are optional with a stated fallback (see `legal-fetch.md` section 7). Never name a connector as required unless the skill cannot work without it.

## 8. Package split rule (works for core only or core plus studio)

If Dan chooses the two-plugin split (`temenara` core and `temenara-studio`):
- Core never links to a studio file. Core may mention a studio skill by name once, in a "Not done here" line, phrased "if Temenara Studio is installed".
- Studio may link to core skills by name and by `${CLAUDE_PLUGIN_ROOT}` only if it ships its own copy of the file; otherwise it reads the practice profile and tells the practitioner to install core if the profile is missing.
- Each plugin has its own README (40 words or more), LICENSE, icon and `plugin.json`, and meets section 7 of the project instructions on its own.
- Safety wording (the risk stop, the approve-first rule, no clinical material) is inline in every skill and agent in both plugins. Pointers are for detail only.

If Dan chooses to cut and keep one plugin, the same rules hold and the studio items simply live beside core, under the 90 KiB Phase 3 cap in `docs/specs/size-budget.md`.

## 9. Consistency checklist (for build and review threads)

Each item can be checked by reading or grep, no script needs to ship. A dev-tools check may automate them.

1. `name` equals the folder or file name.
2. `description` starts "Use when" (skills) or "Use this agent when" (agents), is double-quoted, under 600 characters, and names a boundary.
3. No `allowed-tools`, `hooks`, `mcpServers`, `!` line, `.env` reference or `${ENV_VAR}` in any skill, agent or reference.
4. Sections appear in section 4 order; the four inline non-negotiables and the risk-stop line are present; `Not done here` is present.
5. No em dash (the character U+2014), no word from the section 2 avoid list, UK spelling.
6. No client names, no real fees, no practice details. Only `IND-` and `CPL-` codes and initials.
7. Every fact that can go stale has a source and a checked date.
8. Every skill that needs the profile reads it first and does not re-ask known fields.
9. Every cross-link resolves to a file that ships in the same plugin.
10. Size: new files within the cap in the ticket; plugin total re-measured and reported.
11. Where a skill names a target project, it uses the section 1 labels exactly.
12. Settings come from the profile keys listed in `practice-setup/references/settings-template.md`; any new key is added there by the one thread that owns that file.

## 10. Open points for the Coordinator

- Decision applied by default: no `commands/` folder; commands are invocable skills. Reversible. (Adds nothing to size and avoids a second frontmatter dialect.)
- The consistency pass in Phase 5 should use section 9 as its checklist.
- `README.md` still mentions skill and agent counts; whoever builds Phase 3 updates them (one owner, per project instructions section 6).
