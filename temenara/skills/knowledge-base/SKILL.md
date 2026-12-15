---
name: knowledge-base
description: This skill should be used to find, compare and keep consistent the practice's policies, templates, FAQ answers, handbook, fee information and client resources - "where's my cancellation policy", "what do we tell clients about X", "does the website match", "check the templates agree", "write an FAQ answer", "handbook", "is this still current" or "find the resource about".
---

# Knowledge base

Find, compare and flag. The practitioner owns the wording of their policies and handbook. Claude may draft FAQ answers, template text and policy drafts for their approval (policy drafts follow the ethics-and-compliance skill's policy lifecycle).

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

## Sources

| Kind | Where |
| --- | --- |
| Policies and terms | Notion Policy register (Legal & compliance), pointing to the master documents (Folder location, Current file) |
| Handbook, documentation, FAQ, support | Notion Practice handbook, Documentation, Support & knowledge (being built) |
| Email templates | Resend (list-templates, get-template) |
| Fees | Notion Fee schedule page; the accounting system's items (the fee codes); the website |
| Client resources (worksheets, wheels, e-books) | Client Resources connector (search_resources; read only) |
| Public pages | The website in the settings (WebFetch) |
| Practice files | Project files: read INDEX.md first; never the restricted folders |

## Finding things (/find)

Search the most likely source first. Say where the answer came from (page, template or file) and how current it is. If two sources disagree, say so rather than picking one silently. For a search across every system, use the practice-search skill.

## Keeping facts consistent

These facts must agree everywhere: fees and reduced rates; session length (60 minutes); cancellation and missed-session terms; payment terms (15 days, card or bank transfer); consultation fees paid in advance; address and rooms; hours and breaks; how to get in touch and response times; where to find help out of hours; data protection and record-keeping statements; professional membership wording.

1. For each fact, list each source's wording (a short quote) and whether they agree.
2. Ask the practitioner which source is the master wording.
3. Change nothing until they have chosen. Then:
   - Resend templates are updated through the email-client skill's template generator and published only with their approval.
   - Notion edits are logged in the Change Log.
   - Website changes are the practitioner's or the administrator's to make.

For a full sweep across the website, templates, Notion and QuickBooks items, use the consistency-checker agent.

## FAQ answers

Draft only from approved sources, in the practice-voice skill's voice, with [PLACEHOLDER] where a fact is unconfirmed, and cite the source of each fact for the practitioner.

## Companion tools

notion-brain (versions and Change Log), sops-and-runbooks (handbook), enterprise-search:knowledge-synthesis (combining sources), design:ux-copy (FAQ wording). Agents: consistency-checker, notion-librarian.
