---
name: notion-brain
description: This skill should be used whenever the practitioner's the Notion teamspace (named in the settings) is read or changed as the practice's master record - creating or updating pages, database rows and tasks, planning a project, logging a change, versioning a document or policy, mirroring the schedule, querying a database, or finding a page. Trigger phrases include "add to Notion", "make a task", "log this", "change log", "new version", "where is the page for", "plan this in Notion", "set up a tracker" and "update the handbook".
argument-hint: "<what to find, add, plan or log in Notion>"
---

# Notion: the practice's brain

Request: $ARGUMENTS

The Notion teamspace (named in the settings) is the master source of truth for the practice's documents, policies and their versions, compliance records, plans, tasks, decisions and the change history. Live systems keep their own data (the session calendar named in the settings is the diary, QuickBooks the books, Resend the email log), and Notion mirrors what matters from them.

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

## What lives where

The full map of pages, databases, data sources, fields and views is in `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/notion-map.md`. Fetch a data source before relying on a field.

| Kind of record | Notion home |
| --- | --- |
| Clients, sessions (mirror), payments (mirror), enquiries and wait list, available sessions | Practice Manager |
| Credentials, renewals, CPD log, goals | Professional |
| Policy register, requests and incidents, clinical will, data register, processor agreements | Legal & compliance |
| Monthly figures, fee schedule, tax years | Finance & book keeping |
| Document library (tiers Internal, Client-only, Public), Decision Log | Documentation |
| SOPs, runbooks, system guides | Practice handbook, Support & knowledge |
| Tasks, plans, projects | Tasks & planning |
| Every change made in the Notion teamspace | Change Log |
| Retired material | Archive (never deleted) |

## Ways of working

1. **Find before creating.** Search with the practice's Notion teamspace id, or fetch the known page. Never create a second page for something that exists.
2. **Read through saved views** in view mode; the SQL query quota is small. Lessons on the tools are in `references/notion-tool-lessons.md`.
3. **Writes.** The practitioner's yes is needed for Notion changes (switch `notion_writes`). Status changes, anything client-facing, sharing changes and publishing always wait for their yes to that exact change. Routine log rows and drafts they asked for can go ahead and are reported.
4. **Log every change** in the Change Log (one row per change: what, where, why, who asked, date). Fetch the Change Log for its fields first.
5. **Version documents and policies** with the conventions in `references/notion-conventions.md`: version number, effective date, review date, change notes, superseded versions archived, never overwritten without a record.
6. **Names and codes.** Real names only in Clients and Enquiries. Everywhere else (tasks, plans, logs, page titles) use codes, initials or topics.
7. **Archive, never delete.** Move retired pages to Archive with a note of why.

## Tasks and plans

- A task: Tasks & planning database, with a plain title (verb first, no client name), due date, priority, area (Admin, Books, Compliance, Clients, Website, Development), status, and a link to the source page. Fetch the database for its exact fields.
- A multi-step project (for example the January launch or a policy rewrite): call the Notion notion-planner skill for the plan shape, then build it in Tasks & planning with the practice's fields.
- Turning an agreed spec page into tasks: notion-memory:notion-spec-to-implementation or Notion tasks:plan and tasks:build.
- A new tracker: Notion notion-database-designer, only after the practitioner agrees the fields; record the decision in the Decision Log.
- The Friday "what moved in Notion" digest: Notion notion-weekly-project-digest, in counts and titles only.

## Schedule mirror

The daily session sync (06:33) keeps Notion Sessions in step with the session calendar. Never edit sessions by hand to "fix" the calendar: the calendar wins, and the practitioner changes it themselves. See `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/routines.md`.

## Companion tools

Notion create-page, create-database-row, database-query, find, search, create-task, tasks:setup, tasks:plan, tasks:build, notion-planner, notion-database-designer, notion-weekly-project-digest, notion-create-my-team-handbook; notion-memory:notion-spec-to-implementation; productivity:task-management (method only: the list lives in Notion). Agent: notion-librarian for a full read-only sweep of versions, review dates, change log gaps and privacy tiers.

## Additional resources

- `references/notion-conventions.md`: page and version conventions, Change Log row, privacy tiers, naming.
- `references/notion-tool-lessons.md`: how the Notion tools behave in this workspace.
