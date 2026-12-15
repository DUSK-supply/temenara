---
name: systems-health
description: This skill should be used to check that the practitioner's practice systems and routines are working - "systems check", "is everything running", "did the reminders go out", "health check", "are the routines OK", "is Resend working", "check the connectors", "why didn't the sync run". It runs read-only PASS or FLAG checks and changes nothing.
---

# Systems health

Read only. Each check returns PASS, FLAG (with a one-line reason and who would fix it: the practitioner, the practitioner's administrator, or Claude with approval) or SKIP (tool not available here). Fix nothing in the same run.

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

## Checks

Run what's available, in parallel. The exact calls and pass conditions are in `references/checks.md`.

1. **Routines.** list_triggers: each routine's last run succeeded and is recent enough for its schedule.
2. **Notion.** Sessions "Needs checking" count; the sync is fresh (tomorrow's calendar sessions have rows); the Change Log has entries for recent changes.
3. **Google Calendar.** the session calendar is found by name, with events in the coming week (unless it's a break).
4. **QuickBooks.** Connected; books_closed_through; bank feed connected and recently synced; items waiting for review; Undeposited Funds £0.00; draft invoices around the 1st; this month's health-check report exists.
5. **Resend.** Sending domain verified; the expected templates published; no recent bounces or complaints.
6. **Stripe.** Reachable; date of the latest payout.
7. **GoCardless.** Still unused: no mandates or payments.
8. **Tally.** Number of forms (none expected until Forms A and B are built).
9. **Zoom** (optional; ask the practitioner first). Recurring meetings exist for the online clients.
10. **Website and domain.** The site loads; DNS records for email sending present (Cloudflare, read only; ask the practitioner first).
11. **Connectors.** The older Intuit QuickBooks connector is still installed (FLAG for the practitioner's administrator to remove); QuickBooks permissions are wide (FLAG for the practitioner's administrator to narrow).
12. **This plugin.** The settings file `.claude/temenara.local.md` exists and `setup_complete` is true.

## Output

```text
Systems check: [DATE TIME]
Area        Check                    Result  Note (owner)
Routines    Session sync             PASS    ran 06:33 today
QuickBooks  Bank feed                FLAG    last synced 6 days ago (the practitioner's administrator)
...
Needs action (most urgent first):
1. …
```

In a scheduled run, report only.

## Companion tools

automations (routine list), website-domain-email (domain and email checks), intuit-quickbooks:setup (QuickBooks connection troubleshooting). Agents: website-checker, notion-librarian.

## Additional resources

- **`references/checks.md`**: each check's call, pass condition and owner, and the expected list of Resend templates.
- **`${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/routines.md`**: each routine's schedule and job.
