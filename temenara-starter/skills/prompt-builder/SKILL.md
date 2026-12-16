---
name: prompt-builder
description: "Use when the practitioner says what they need to get done and wants the right skills and tools chosen for them, or asks what they have installed. Triggers: 'what do you need to do', 'which skill should I use', 'build me a prompt', 'what tools do I have'. Returns a ready-to-paste prompt, why each skill was chosen, and the project it belongs in. Not for doing the task itself; hand over to the skill it names, or to practice-hub for plain routing."
argument-hint: "<what you need to do>"
---

# Prompt builder

Request: $ARGUMENTS

Turns a need in the practitioner's own words into one short prompt that names the right Temenara skills and tools, then says where to paste it. Builds the prompt only. It never runs the task and never sends anything.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules: `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## First

Read the settings file (Project files, then `.claude/temenara.local.md` in the connected folder, then the home folder). Do not ask what it already answers. If `$ARGUMENTS` is empty, ask once: "What do you need to do?"

## Steps

1. Apply the risk stop above before anything else. If it applies, build no prompt.
2. Strip names. Keep codes and initials only. Never copy client details into the prompt.
3. Classify the need: project lens (`references/relationships.md`), verb (draft, check, report, find, prepare, review) and outward risk (reads, writes, sends).
4. Build the tool list as `references/manifest-sources.md` says. Name only tools you can see. Mark each `seen:` context, listed, folder or profile.
5. Choose the fewest skills that cover the need, preferring Temenara's own. Name each by its invocation, for example `/temenara-starter:waitlist-review`. If a Practice plan skill fits and is not installed, say so in one line.
6. Write the prompt in this frame, under 250 words, in the practitioner's voice:

```text
Goal: <one sentence, verb first>
Context: <only the profile facts that matter; client codes if needed>
Use: <skill invocations in order, one line each on why>
Steps: <numbered; each ends with what to show me before it happens>
Approval: show me the exact <send | booking | invoice | change> and wait for my yes.
Stop: if anything mentions risk to a real person, stop and tell me.
Output: <table | draft | summary>, UK spelling, GBP.
Not included: <what this prompt leaves out on purpose>
```

7. Show: the prompt, one line on why each skill was chosen, what it will not do, and the target project (below).
8. Offer one revision. Never run the prompt without a yes.

## Target project

Use the exact labels: `01 Private Practice HQ`, `02 Finance & Bookkeeping`, `03 Schedule & Planning`, `04 Legal & Compliance`, `05 CPD & Training`, `06 Clients & Referrals`, `07 Support & Knowledge`. If the profile has `project_plan: suite`, name the matching project. Otherwise say "your <label> project, or any chat if you do not use projects". If two fit, name the main one and say why. Never invent a project name.

Say plainly: "Paste this into <project>. I cannot send it for you from here." Offer to save it as a Markdown file if the practitioner wants one.

## Not done here

- The task itself (use the skill the prompt names).
- Plain routing with no prompt wanted (use `practice-hub`).
- Suggestions for plugins and connectors (use `suggest-tools`).
- Clinical content, legal, tax or clinical advice (none: say it is information to support their own judgement, and point to the official source).
- Installing anything. The practitioner installs; link the directory.
