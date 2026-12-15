# Scheduled routines (optional)

The plugin ships with no routines and no standing approvals. A practitioner can turn on any routine below after setup. Each runs as a scheduled task on the practitioner's own account, in their local time, starts a new session and runs with nobody watching, so it follows the unattended rules in the practice-guardrails skill. Check their health with the scheduled-task tools (see the systems-health skill).

## Turning one on

1. Show the routine's row below, the time the practitioner wants, and the exact prompt.
2. With their yes, create the scheduled task. The guard asks before creating, changing or firing any scheduled task.
3. A routine that sends or writes needs a standing approval. Add it to the settings file only with the practitioner's yes to the exact wording, then restart Claude Code. The plugin's `config/settings.json` holds disabled examples of the shape.
4. Record the routine's name, time and task id in the settings file's "Scheduled routines" section.

## Catalogue

| Routine | Suggested time | Reads | May write or send | Needs a standing approval |
| --- | --- | --- | --- | --- |
| Daily session sync | Early morning | Session calendar; client records | Creates and updates Sessions rows (Scheduled, Attended, Removed from calendar (check)), ticking Needs check | Yes (record writes) |
| Daily payment check | Early morning | Open invoices and bank feed | One internal email to the practice's own address suggesting matches. Never matches or posts | No (internal notice) |
| Online session reminders | Evening before | Tomorrow's online sessions, client emails, registration links | A reminder email with the client's registration link (never the host link) | Yes (sends) |
| Invoice drafts | Invoice day | Last period's calendar, accounting system | Draft invoices. Never sends | Yes (drafts) |
| Payment reminders | Set by the practitioner | Open invoices, bank feed | Gentle, past-due and final reminders with standard wording; held if a matching payment is waiting | Yes (sends) |
| Books health check | Monthly | Accounting system | A read-only report | No |
| Monday brief | Monday morning | Calendar, wait list, renewals, open invoices | A brief in a new thread (weekly-brief-writer agent) | No |
| Friday wrap-up | Friday afternoon | As above | A wrap-up (weekly-brief-writer agent) | No |
| Waiting-list check | Weekly | Enquiries & wait list | A report of anyone waiting four weeks or more (waitlist-matcher agent) | No |
| Renewals and CPD sweep | Monthly | Renewals, credentials, CPD log | A report (renewals-watcher agent) | No |
| Month-end close prep | Early in the month | Accounting system | A checklist and proposed matches (books-reconciler, month-end-preparer agents) | No |
| Quarterly compliance review | Quarterly | Policy register, requests and incidents | A report (compliance-auditor agent) | No |
| Notion library check | Monthly | Notion teamspace | A report (notion-librarian agent) | No |
| Website and email check | Quarterly | Website, DNS, email authentication | A report (website-checker agent) | No |
| Policy drift check | Monthly | Policy register and live pages | Drafts only, with a Change Log row (policy-drift-watcher agent) | Yes (drafts) |

## Notes

- During breaks recorded in the settings there are no sessions, so no reminders and nothing to sync.
- Never delete a routine: propose a replacement and let the practitioner remove the old one. Claude never edits, pauses or deletes a routine on its own initiative.
- Whether plugins load inside scheduled tasks depends on how the task was set up. Standing approvals are written so that, if the plugin does load there, each routine's normal calls go through without a prompt and anything outside the routine's job still stops.
