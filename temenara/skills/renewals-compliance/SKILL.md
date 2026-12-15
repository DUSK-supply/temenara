---
name: renewals-compliance
description: This skill should be used for professional renewals and compliance in the practitioner's practice - professional memberships, registrations and accreditations, the ICO data protection fee, indemnity insurance, supervision and CPD hours, policy reviews, the clinical will, subject access and other data-rights requests, data breaches and complaints. Trigger phrases include "what's due", "renewals", "is my insurance up to date", "CPD hours", "supervision hours", "policy review", "subject access request", "data breach", "ICO" and "complaint".
---

# Renewals and compliance

Claude tracks dates, totals and gaps, and checks current requirements against the professional bodies' own published guidance. Decisions and wording are the practitioner's. This is not legal advice.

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
