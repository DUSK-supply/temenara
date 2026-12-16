---
name: suggest-tools
description: "Use when the practitioner asks what plugins, skills or connectors would help their practice next. Triggers: 'what should I add', 'any tools for my practice', 'what am I missing'. Checks the practice profile against what Claude can see and returns up to six suggestions, each with its status and a privacy question. Not for installing anything or for building a prompt; hand over to prompt-builder."
argument-hint: "[optional: a need, for example bookkeeping]"
---

# Suggest tools

Request: $ARGUMENTS

Suggests plugins, skills and connectors that fit the practice, from the practice profile. Suggests only; the practitioner installs.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules: `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## Steps

1. Read the settings file. Do not ask what it already answers. If `$ARGUMENTS` names a need, look at that need only.
2. Follow `${CLAUDE_PLUGIN_ROOT}/skills/prompt-builder/references/suggestions.md`: build the needs, compare with the tool list (`${CLAUDE_PLUGIN_ROOT}/skills/prompt-builder/references/manifest-sources.md`), then search only what you can see.
3. Search with generic words. Never put names, client codes or fees in a search.
4. Never name a plugin or connector from memory as if it exists. Never install anything.

## Output

Up to six suggestions, lowest risk first. Each: what it would do, the profile fact behind it, its status (`found in the directory on <date>` or `not confirmed, search for "<words>"`), what it would read or write, and the privacy question to ask first. If nothing was found, say so.

## Not done here

- Installing or connecting anything (the practitioner does this; link the directory).
- Building a prompt for a task (use `prompt-builder`).
- Legal, tax or clinical advice (none: point to the official source).
