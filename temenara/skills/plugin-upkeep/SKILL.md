---
name: plugin-upkeep
description: This skill should be used when Temenara itself needs changing - adding or editing a skill, agent, hook, setting or connector route, folding in another installed skill, testing, versioning and packaging a new release. Trigger phrases include "update the plugin", "add a skill to the plugin", "change the guard", "new version of the plugin", "fold this skill in" and "the plugin is out of date".
argument-hint: "<the change to make to the plugin>"
---

# Keeping the plugin up to date

Request: $ARGUMENTS

This skill is for whoever maintains the plugin source (a clone of the plugin's repository, not the installed copy). The installed copy is read-only: change the source, test it, then package or publish a new version. A practitioner who only wants different behaviour should change their settings file (`/temenara:setup` again) rather than the plugin.

## Practice boundaries (apply throughout)

- **Setup first.** Practice facts come from the practitioner's settings file (`.claude/temenara.local.md`; see the practice-profile skill). If it is missing or `setup_complete` is not true, stop and offer `/temenara:setup`.
- **Approval of the exact action.** Prepare and show first. Send, book, post, publish or change a status only after the practitioner has approved that exact action. Standing approvals cover only their named scheduled routines (see the practice-guardrails skill).
- **Money and tax stay with the practitioner.** Never pay, refund or move money, and never submit anything to a tax authority (HMRC, IRS, CRA, ATO or any other).
- **Nothing is deleted.** Archive, void or mark inactive instead, with their approval. If a connector or the app refuses or asks, accept that; never work round it with another tool, the shell or a direct API call to a practice system.
- **Codes, initials and aggregates.** Real names and contact details stay in the client record system named in the settings, the accounting system and the approved email itself. Chat, notes, files, task names, summaries and memory use client codes (the scheme in the settings, for example IND-001 or CPL-001-A/B) or calendar initials.
- **No clinical material.** Never open clinical notes, health or intake form answers, supervision records, session recordings or transcripts, or form answers (Tally or similar), and never write about why someone is in therapy.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).
- **No tax or legal advice.** Point to the official source (gov.uk, irs.gov, canada.ca, ato.gov.au or the professional body) and mark anything unconfirmed [CONFIRM].
- **Voice.** Warm, plain and unhurried, with no sales language or pressure (practice-voice skill). Unconfirmed details stay as [PLACEHOLDER] fields.

## Making a change

1. **Say what changes and why**, and which decision it follows. A change to a safeguard (deny list, ask list, standing approvals, risk terms, the setup gate) needs the plugin owner's explicit yes, recorded in the change history.
2. **Edit the source** in a working copy. Use the plugin-dev skills for the part you change: skill-development, agent-development, hook-development, command-development (user-invocable skills), plugin-settings, plugin-structure, mcp-integration. cowork-plugin-management:cowork-plugin-customizer suits wider customisation.
3. **Keep the conventions**: every skill opens with the practice boundaries block; user-invocable skills have `argument-hint`; agents are read-only (no Edit, Write, Bash or write-capable tools); no client names, contact details or bank details anywhere in the plugin; paths use `${CLAUDE_PLUGIN_ROOT}`.
4. **Check** the changed files against the marketplace submission rules by reading them:
   - Only Markdown, text, JSON, YAML, PNG, JPEG, GIF, WebP or ICO files; no scripts, package or build files, hooks, `CLAUDE.md` or `AGENTS.md`.
   - Frontmatter values containing `: ` or `#` are in double quotes (inner quotes escaped).
   - The icon sits at `.claude-plugin/icon.png` and `plugin.json` names it; no other image is referenced from skills, agents or settings.
   - No download-and-run text, shell piping, credential reads, `@` references to dot-files or real keys (use `YOUR_API_KEY`).
   - Each non-image file is under 256 KiB, all of them together under 500 KiB, and the folder holds no more than 512 files.
   - Skill names match their folders, descriptions start "Use when", and the practice boundaries block is present.
   - Run the plugin-validator agent and `claude plugin validate .`; skills-qa on any new or heavily changed skill; skill-creator for description triggering when a skill isn't picked up.
   - Ask: what could go wrong for a client if this is wrong, and which safeguard catches it?
5. **Version** in `.claude-plugin/plugin.json` (patch for fixes, minor for new skills, major for a change in how the practice works), and add a line to the README's change history.
6. **Package**: zip the folder contents (including `.claude-plugin/`; excluding `.git`, `__pycache__`, `.DS_Store`, `.remember` and `*.local.md`) to `temenara-<version>.plugin` outside the plugin folder, keeping the previous package.
7. **Publish**: commit, tag `v<version>` and push to the repository, then update the directory listing if the change affects what the plugin does. Publishing needs the plugin owner's yes.

## Folding in another skill

Read it in full, keep its core method and references, adapt it to the plugin's standards (codes only, approvals, voice, settings-driven facts, country-aware tax), remove anything that would store personal or bank details, and update `skills/practice-hub/references/integration-map.md`. Tell the practitioner when the standalone copy can be retired.

## Additional resources

- `references/release-checklist.md`
