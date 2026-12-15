---
name: knowledge-base
description: "Use when finding, comparing or keeping consistent the practice's policies, templates, FAQ answers, handbook, fee information and client resources: 'where's my cancellation policy', 'what do we tell clients about X', 'does the website match', 'is this still current'. Does not write legal wording; hand over to ethics-and-compliance."
---

# Knowledge base

Find, compare and flag. The practitioner owns the wording of their policies and handbook. Claude may draft FAQ answers, template text and policy drafts for their approval (policy drafts follow the ethics-and-compliance skill's policy lifecycle).

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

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
