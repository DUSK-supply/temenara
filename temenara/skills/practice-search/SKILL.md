---
name: practice-search
description: This skill should be used when the user wants to find something across the practitioner's practice systems without saying where it is - "find", "where did we put", "search everything for", "what did we decide about", "have we got a note on", "look up" - across Notion, the project files, Google Calendar, QuickBooks, Resend and Claude Docs. It adapts enterprise search with the practice's privacy filters.
---

# Practice search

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
