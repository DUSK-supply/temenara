---
name: sops-and-runbooks
description: This skill should be used to write, update, review or improve a standard operating procedure (SOP), runbook, checklist, process map or risk register for the practice's admin, and to keep the Practice handbook in Notion complete. Trigger phrases include "write an SOP", "make a runbook", "document how I do", "checklist for", "this process is slow", "improve the process", "what could go wrong", "risk register" and "practice handbook".
argument-hint: "<the process to document or improve>"
---

# SOPs, runbooks and process improvement

Request: $ARGUMENTS

An SOP says **what** is done and by whom, to a standard. A runbook says **exactly how**, step by step, with the tools, checks and what to do when something fails. Both live in Notion (Practice handbook for SOPs, Support & knowledge for system runbooks) and follow the version rules in the notion-brain skill.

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
