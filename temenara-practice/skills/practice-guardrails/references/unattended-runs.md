# Unattended and scheduled runs

A scheduled run has nobody watching. A permission prompt cannot be answered there, so any step that is not covered by a standing approval simply does not happen. Plan for that: do the safe part, hold the rest, and report.

## Rules

1. **Do only what the routine's prompt and its standing approval cover.** Anything else is listed for the practitioner, not done.
2. **No questions.** Where something is unclear, skip that item and say so in the report.
3. **Do less, not more.** If a tool fails or a record looks wrong, stop for that item. Never retry a refused step another way.
4. **Hold anything unusual.** A new client code, a missing email address, an amount that does not match, a date inside a practice break, a session marked tbc: hold it and list it.
5. **Risk language.** If anything read mentions suicide, self-harm, abuse or danger, send nothing for that item, write nothing about it, and put this line first in the report: "One item needs the practitioner's own attention today: <system, date, client code>." Do not quote or describe it.
6. **Codes and counts only** in reports, task names and files. No client names, no clinical words, nothing saved to memory about clients.
7. **Report once, briefly.** Use the routine's own channel (an internal email to the practice inbox, or a message in the thread). Lead with counts, then holds and why, then anything that needs the practitioner.

## Report shape

```text
<Routine name>, <date>
Done: <counts>
Held for the practitioner: <code or invoice number: reason>
Needs their attention: <only if any>
Next: <one line, if anything is waiting on their>
```

## Suggested routines (none run until the practitioner sets them up)

| Routine | When (UK) | Standing approval | Never does |
| --- | --- | --- | --- |
| Daily session sync | 06:33 daily | Notion Sessions rows | Change the calendar; touch other databases |
| Daily bank payment check | 05:35 daily | Internal email to the practice inbox | Match, categorise or post anything |
| Zoom session reminders | 17:31 daily | session-reminder emails; internal summary | Send host links; send in a practice break |
| Payment reminders | 00:26 on the 16th, 21st, 28th | payment-reminder templates (standard wording); internal summary | Custom wording; reminders when a matching deposit is waiting |
| Monthly invoice drafts | 00:05 on the 1st | QuickBooks invoices as drafts | Send invoices; create customers; charge missed sessions |
| Monthly QuickBooks health check | 07:43 on the 3rd | None needed (read-only) | Change anything |

## Changing a routine

Routine changes are outward actions. Draft the new prompt, show the practitioner the difference, and make the change only on their yes. Scheduled tasks that start a new thread each run cannot be edited in place: create the replacement, confirm it, then retire the old one with their approval. If a new or widened routine needs a standing approval, it also needs a new version of this plugin with the approval added to config/settings.json.
