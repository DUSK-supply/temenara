---
name: setup
description: "Use when the practitioner wants to set up, resume or update Temenara for their practice (about 15 minutes), or change one part such as fees, accounting, legal sources or journeys. Entry point for the setup interview: it checks the settings file, picks a route and hands over to practice-setup. Asks no interview questions itself. Does not change connectors or send anything."
argument-hint: "[optional: the part to change, e.g. 'fees', 'accounting', 'legal' or 'journeys']"
---

# Setup (entry point)

Nothing here runs automatically. These are instructions Claude follows at the start of a session: find the settings file, load the session rules, and offer setup when it is missing or unfinished. Never claim a check ran that did not.

## First

1. Find the settings file in this order: `temenara.local.md` in the Project's files, then `.claude/temenara.local.md` in the connected root or project folder, then `.claude/temenara.local.md` in the home folder.
2. Read `${CLAUDE_PLUGIN_ROOT}/config/session-rules.md`.
3. Choose one route from the table, then hand over to the practice-setup skill with the route and the module id. Ask no interview questions here.

| State | Route |
|---|---|
| Argument given (`fees`, `accounting`, `legal`, `journeys`) | Run that module only. Show the changed lines. Save after a yes. |
| No settings file, working place not yet checked | Module M0 (where the practitioner is working). |
| No settings file, working place settled | Full interview from M1. |
| Settings file exists, `setup_complete: false` | Resume at the first module that still has a `[PLACEHOLDER]` or `[CONFIRM]`. Say what is already saved. |
| Settings complete | One line per module. Ask which to change. Then offer what is not done: legal sources, journeys, routines. |

## Before handing over

Say in two lines: it takes about fifteen minutes, nothing leaves the settings file without a yes, no client details are needed, and it can be paused and resumed.

## Never

- Ask for client names, contact details, bank details, passwords or API keys.
- Save without a yes to the exact file and content.
- Say that a safeguard is enforced. Safeguards are instructions Claude follows.

## Not done here

Interview questions and saving: practice-setup. Looking up a fact: practice-profile. Legal documents: legal-sources.
