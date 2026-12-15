---
name: automations
description: "Use when listing, designing, proposing or checking scheduled tasks, recurring routines and automated loops: what runs when, which Temenara agent a scheduled task should call, the prompt for a new routine, or whether something should be automated at all. Triggers: 'automate', 'schedule this', 'run this every', 'routine', 'what runs automatically'. Does not create a scheduled task without the practitioner's approval of the exact task."
argument-hint: "<the job to automate, or 'list' to see what runs now>"
---

# Automations and scheduled routines

Request: $ARGUMENTS

Scheduled tasks run on the practitioner's account with nobody watching, so each one is designed as a loop with a clear trigger, narrow inputs, checks, one output, and a human gate before anything outward. The live routines and their standing approvals are in `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/routines.md`.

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

## What runs now ("list")

Read routines.md, then `list_triggers` to confirm each one exists and when it last ran (systems-health skill). Report in a table: routine, when (UK time), last run, standing approval, any problem. Never edit, pause or delete a routine on Claude's own initiative.

## Should this be automated?

Automate only when all are true:

1. It happens on a fixed rhythm or a clear event.
2. The inputs are in connected systems (Notion, the session calendar, QuickBooks, Resend).
3. The output is a report, a draft, or a routine send the practitioner has already approved as a standing approval.
4. A failure is safe: the routine stops and reports rather than guessing.

Anything needing judgement about a person, clinical matters, money moving or tax submission is never automated.

## Designing a loop

Use the loop design from ai-native-os:design-a-loop, adapted in `references/loop-design.md`: trigger, scope, reads, checks, output, human gate, failure behaviour, and how success is measured. Then write the scheduled-task prompt with the pattern in `references/scheduled-prompts.md`. A prompt can call the plugin's agents by name (for example "use the renewals-watcher agent"), which keeps the heavy reading out of the run's main context and keeps every agent read-only.

## Proposing a new routine

1. Show the practitioner the loop design and the exact prompt, the schedule in UK time, and whether it needs a new standing approval (see the Standing approvals section of the practice-guardrails skill and its `references/unattended-runs.md`).
2. Creating a scheduled task needs their approval of the exact task. Create it only on their yes, then run it once with them watching if they want.
3. Add it to routines.md, the runbook catalogue (sops-and-runbooks skill) and a Notion Change Log row.

## Suggested routines

None of these run until the practitioner chooses them (during setup or later) and they are created as scheduled tasks. Prompts are in `references/scheduled-prompts.md`; the routines actually set up are listed in the settings file's Scheduled routines section. Each starts a new thread in the project and is read-only unless the table says otherwise.

| Routine | When (UK) | Agent | Output |
| --- | --- | --- | --- |
| Monday brief | Monday 07:27 | weekly-brief-writer | Brief in counts, to the project thread |
| Friday wrap-up | Friday 16:23 | weekly-brief-writer | Wrap-up in counts |
| Waiting-list 4-week check | Monday 07:41 | waitlist-matcher | Codes waiting 4+ weeks, next actions |
| Renewals and CPD sweep | 1st, 08:04 | renewals-watcher | Due and overdue items |
| Month-end close prep | 3rd, 08:12 | books-reconciler, month-end-preparer | Draft Monthly figures rows and reconciliation gaps |
| Quarterly compliance review | 1st of Jan, Apr, Jul, Oct, 08:52 | compliance-auditor | Policies, DPAs, ICO, insurance gaps |
| Notion library check | 15th, 07:53 | notion-librarian | Stale reviews, missing versions, change-log gaps |
| Website and email check | 2nd of Jan, Apr, Jul, Oct, 09:21 | website-checker | DNS, email authentication, accessibility issues |
| Policy drift check | 20th, 08:13 | policy-drift-watcher | Drift report; once approved Active versions exist, new Draft versions in Notion plus a Change Log row. Never supersedes or publishes |

## Companion tools

ai-native-os:design-a-loop (folded in), resend:agent-email-inbox (designing inbound routing only, never auto-replies to clients), marketing:email-sequence (gentle enquiry check-ins only), Notion tasks:setup (a task board for follow-ups).

## Additional resources

- `references/loop-design.md`
- `references/scheduled-prompts.md`: prompts for the running routines, and the pattern for new ones.
- `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/unattended-runs.md`: how unattended runs behave.
