---
name: systems-health
description: "Use when checking that the practice's systems and routines are working: 'systems check', 'is everything running', 'did the reminders go out', 'check the connectors', 'why didn't the sync run'. Runs read-only PASS or FLAG checks and changes nothing."
---

# Systems health

Requires temenara-starter (install it alongside): this file relies on its `practice-guardrails`, `practice-profile`, `setup` skills.

Read only. Each check returns PASS, FLAG (with a one-line reason and who would fix it: the practitioner, the practitioner's administrator, or Claude with approval) or SKIP (tool not available here). Fix nothing in the same run.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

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
12. **This plugin.** The settings file (`temenara.local.md` in Project files, or `.claude/temenara.local.md`) exists and `setup_complete` is true.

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
