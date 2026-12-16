---
name: renewals-compliance
description: "Use when handling professional renewals and compliance: memberships, registrations, accreditations, the ICO fee, indemnity insurance, supervision and CPD hours, policy reviews, subject access and other data-rights requests, breaches and complaints. Triggers: 'what's due', 'is my insurance up to date', 'subject access request', 'data breach'. Supports practitioner judgement and gives no legal advice."
---

# Renewals and compliance

Requires temenara-starter (install it alongside): this file relies on its `practice-guardrails`, `practice-profile`, `setup` skills.

Claude tracks dates, totals and gaps, and checks current requirements against the professional bodies' own published guidance. Decisions and wording are the practitioner's. This is not legal advice.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## Where it lives (the Notion teamspace (named in the settings))

- Professional: Credentials, Renewals & deadlines ("Coming up" view), CPD & supervision log, Professional goals, Development actions.
- Legal & compliance: Policy register, Requests & incidents, Clinical will.
- Finance: the Renewals "Tax & MTD dates" view (tax dates belong to the tax-mtd-self-assessment skill).

Fields and ids are in `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/notion-map.md`. [CONFIRM] marks details the practitioner has not filled in yet. Never fill one by guessing.

## What's due (/renewals)

1. Read Renewals & deadlines through the "Coming up" view, and Credentials.
2. List open items (Status Upcoming or In progress): overdue first, then due within 30 days, then within 90 days, then anything whose Remind from date has passed. Show Category, Obligation, Due date and Status, and what's missing ([CONFIRM], no Evidence, Verified? not ticked).
3. Cross-check that every Credential with a Renewal Due has a Renewals row with the same date, and flag any mismatch.
4. Suggest next steps (renew, upload evidence, confirm a date). Never mark anything Complete or change a date without the practitioner's yes.

## CPD and supervision (/cpd-check)

1. Read the CPD & supervision log for the CPD year (the "CPD year" field; it should match their professional body's membership year [CONFIRM]).
2. Total CPD hours by Type and supervision hours by month.
3. Compare with the current requirements of each professional body in the settings. Check them on the bodies' own websites with WebSearch and WebFetch on the day, and quote the requirement with the page and the date checked. If a page can't be reached, write [CONFIRM requirement] rather than relying on memory.
4. Report gaps plainly, for example: "Supervision: 3.0 hours logged in November, against a requirement of [X] a month."
5. The log is professional development only. Never name or describe a client in it, and never open supervision records.

## Policies (/policy-check)

- The Policy register holds one row per policy; the current approved wording is linked from it. Writing and revising policy drafts follows the ethics-and-compliance skill's policy lifecycle; only the practitioner approves a version.
- Check review dates due or past, Status Draft or Review, missing Effective date or Current file, broken Links on website policies, and [CONFIRM] rows.
- Against the professional body's ethical framework, list questions for the practitioner, not new text.
- For facts that must agree across policies, templates and the website, use the knowledge-base skill or the consistency-checker agent.

## Data-rights requests, breaches and complaints

Record each one in Requests & incidents with the client code only: never a name, never clinical detail. Timings are summarised in `references/statutory-clocks.md`. When one arrives:

1. Tell the practitioner at once. A breach clock may already be running.
2. Prepare the Notion row for their approval, with the time they became aware as Date received for a breach.
3. Never contact the ICO, the person, an insurer or anyone else. The practitioner does that.

## Clinical will

The Clinical will page holds placeholders. List what is still missing (executor, access arrangements, how clients would be contacted), but never fill in names or clinical details and never store a client list there.

## Unattended runs

Read and report only. No status changes and no emails to professional bodies or insurers.

## Companion tools

ethics-and-compliance (what each obligation requires), operations:compliance-tracking (method), notion-brain (Renewals rows and tasks). Agents: renewals-watcher, compliance-auditor.

## Additional resources

- **`references/statutory-clocks.md`**: the data-rights and breach time limits, what counts, and where to check current ICO guidance.
- The renewals-watcher agent runs the full renewals, CPD and requests sweep in one pass.
