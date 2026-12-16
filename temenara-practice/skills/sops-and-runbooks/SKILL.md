---
name: sops-and-runbooks
description: "Use when writing, updating, reviewing or improving a standard operating procedure, runbook, checklist, process map or risk register for practice admin, and when keeping the Practice handbook in Notion complete. Triggers: 'write an SOP', 'make a runbook', 'checklist for', 'improve the process', 'risk register'. Does not run the process itself."
argument-hint: "<the process to document or improve>"
---

# SOPs, runbooks and process improvement

Requires temenara-starter (install it alongside): this file relies on its `practice-guardrails`, `setup` skills.

Request: $ARGUMENTS

An SOP says **what** is done and by whom, to a standard. A runbook says **exactly how**, step by step, with the tools, checks and what to do when something fails. Both live in Notion (Practice handbook for SOPs, Support & knowledge for system runbooks) and follow the version rules in the notion-brain skill.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## Writing or updating one

1. **Check what exists.** Search the Practice handbook and Support & knowledge, and the catalogue in `references/runbook-catalogue.md`. Update rather than duplicate.
2. **Gather the facts** from the plugin's own skills (they are the current method), Notion decisions, and the practitioner. Never invent a step; mark gaps [CONFIRM].
3. **Draft** with `references/sop-template.md` or `references/runbook-template.md`. Each step names the tool or connector, the check, and the approval point. Keep client names out; use codes in examples.
4. **Show the practitioner** the draft. On their yes, create or update the Notion page as version 1.0 (or the next version), add a Change Log row, and add it to the catalogue.
5. If a runbook changes how a plugin skill should work, note it for the plugin-upkeep skill so the skill and the runbook stay in step.

## Improving a process

Use this order (from operations:process-optimization, adapted):

1. Map the current steps as they really happen, with time and who does each.
2. Mark waits, rework, duplicate entry between systems, and manual copying.
3. Suggest the smallest change first: a template, a saved view, a checklist, then an automation (automations skill).
4. Each suggestion states its benefit, its risk, and what the practitioner must approve.

## Risk register

For business risks (a system outage, a lost laptop, a missed renewal, a data breach, illness and practice cover, a supplier change), score likelihood and impact 1 to 5, name the control and the owner, and record it in Notion Legal & compliance. Never record client risk or anything clinical here; that is the practitioner's clinical judgement.

## Companion tools

operations:runbook, operations:process-doc, operations:process-optimization, operations:risk-assessment, legal:legal-risk-assessment (method), Notion notion-create-my-team-handbook (handbook structure). Agent: notion-librarian to find stale or missing runbooks.

## Additional resources

- `references/sop-template.md`
- `references/runbook-template.md`
- `references/runbook-catalogue.md`: the practice's SOPs and runbooks, where each lives and which skill it mirrors.
