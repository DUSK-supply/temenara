---
name: practice-tools
description: "Use when the practitioner wants one visual page showing the tools they have installed, how they fit together, what Temenara can do, and a box to turn a need into a prompt. Triggers: 'build my tools dashboard', 'show me what I have', 'private practice tools'. Builds a self-contained page from the specs in this skill and sends nothing. Not for client data in any page, or for doing the task itself; hand over to prompt-builder in Temenara Starter, or practice-hub."
argument-hint: "[optional: tab to open, for example Library or Ask]"
---

# Practice tools dashboard

Request: $ARGUMENTS

Builds the Private Practice Tools page at run time: a Library of installed tools grouped by project, a tab for Temenara's own skills, agents and commands, a "What do you need to do?" box, Suggestions, and a wording console. Claude writes the HTML from the specs here. No code ships in this plugin.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings. No client codes, names, fees or notes in the page.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules: `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## Steps

1. Read the settings file. Do not ask what it already answers.
2. Build the tool list. Sources and rules: `references/dashboard-spec.md`, section "The tool list". Name only what you can see. Say how sure each entry is.
3. Read `${CLAUDE_PLUGIN_ROOT}/skills/design-references/SKILL.md` and load the layout, spacing and cards references.
4. Show a short brief (tabs, what the page will show, what it will not) and wait for a yes. For a first build, ask the `design-agent` for the brief; if agents are not available, write it yourself.
5. Build one self-contained HTML page from `references/dashboard-spec.md`. Wording tab: `references/ux-copy-console.md`. Colours and type: `references/brand-tokens.md`.
6. Test before showing: no network request, keyboard use, 360 px width, both themes, each optional capability hidden when absent.
7. Show the page. State when and how it was built. Offer a download of the tool list as Markdown.

## What the page can do

Copy a prompt, download it as Markdown, and open Claude in a new chat by a plain link. It cannot send a prompt to a project thread or start a session. Say so on the page: "Paste this into <project>. I cannot send it for you from this page." Never imply a send.

## Not done here

- Client records or notes on the page (never).
- Sending, publishing or sharing the page (the practitioner does this).
- The task a prompt describes (use the skill it names).
- Plain routing with no page wanted (use `practice-hub` in Temenara Starter).
