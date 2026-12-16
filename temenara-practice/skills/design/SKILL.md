---
name: design
description: "Use when the practitioner wants a new dashboard, tracker, board or page designed and then built for the practice. Triggers: 'design me a dashboard', 'make a tracker for', 'design a view'. Gets a design brief from the design-agent, shows it, and builds only after a yes. Not for client data in any page, or for sending or publishing; hand over to practice-tools for the tools dashboard."
argument-hint: "<what to design>"
---

# Design

Request: $ARGUMENTS

A short route from an idea to a page: brief first, build second.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules: `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## Steps

1. Apply the risk stop above. Read the settings file.
2. Ask the `design-agent` for a brief on `$ARGUMENTS`. If agents are not available, follow `${CLAUDE_PLUGIN_ROOT}/skills/design-references/SKILL.md` and write the brief with `${CLAUDE_PLUGIN_ROOT}/skills/design-references/references/templated-specs.md`.
3. Show the brief: what the page answers, what it shows, what it leaves out. Wait for a yes.
4. Build one self-contained page by the build rules in `${CLAUDE_PLUGIN_ROOT}/skills/practice-tools/references/dashboard-spec.md` ("Build rules"). Test at 360 px, in both themes, and by keyboard.
5. Show the page and say how and when it was built.

## Not done here

- Client records or names in any page (never).
- Sending, publishing or sharing the page (the practitioner does this).
- The tools dashboard itself (use `practice-tools`).
