---
name: practice-search
description: "Use when the practitioner wants to find something across their practice systems without saying where it is: 'find', 'where did we put', 'what did we decide about', 'look up'. Searches Notion, project files, calendar, accounting, email and docs with the practice's privacy filters. Read-only."
---

# Practice search

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## 1. Read the question

Work out the intent (a decision, a document, a date, a status, a figure), the entities (codes, initials, template names, months), the time range and any hint about the source. If a real client name is given, use it only to search the places names live (Notion Clients and Enquiries, QuickBooks), and answer with the code.

## 2. Choose sources

| Source | Good for | How |
| --- | --- | --- |
| The Notion teamspace (named in the settings) | Enquiries, sessions, renewals, policies, finance pages, the change log | notion-search with the practice's Notion teamspace id, then fetch the hit |
| Project files | Decisions, handoffs, filing files, change logs | INDEX.md first, then Grep or Glob under the storage_root in the settings |
| Project memory | Settled decisions and working notes | The memory tools, where present |
| Google Calendar | When something happened or is booked | search_events on the session calendar (titles are codes) |
| QuickBooks | Invoices, payments, accounts | transactions_search; contacts_search by code |
| Resend | Templates, and whether an email went | list-templates, get-template; list-emails for status, not content |
| Claude Docs and artifacts | Filing packs, plans, dashboards | The Docs and artifact tools |
| The web | Professional body rules, the tax authority, the data regulator | WebSearch and WebFetch; cite the page and date |

**Never search:** clinical notes (the clinical notes app), restricted client records, supervision records, completed forms, invoice record folders, health form or form answers, Zoom recordings, notes or transcripts, or the practitioner's private personal tracker. Search a mailbox only when the practitioner asks, one search at a time (ask the practitioner each time).

## 3. Search in parallel, then rank

Run the sub-searches together; don't let one failure stop the rest. Prefer the authoritative source (QuickBooks for money, Notion for status, decision files and memory for decisions), then the most recent. Remove duplicates.

## 4. Answer

Lead with the answer, then the sources (system, page or file, date). Codes only: no names or contact details, and no clinical content. If nothing is found, say which sources were searched and suggest another term. If a source failed, say which one.

## Companion tools

enterprise-search:search, enterprise-search:knowledge-synthesis and enterprise-search:source-management (cross-source search; private and clinical sources stay excluded), Notion find and search, deep-research (outside questions with sources).
