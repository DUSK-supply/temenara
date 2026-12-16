# Scheduled-task prompts

## The pattern

Every scheduled-task prompt for the practice has these parts, in this order:

```text
You are running the "<routine name>" routine for the practice, unattended, at <time> UK time.
Use Temenara: follow its practice-guardrails skill (unattended rules) and the <skill> skill.
Job: <one sentence>.
Use the <agent> agent for the reading, so the main run stays short.
Reads: <connectors and views>. Never open clinical notes, health form answers, supervision notes, Zoom recordings or transcripts, or Tally answers.
Do: <steps>. Change nothing unless this routine's standing approval covers it: <name, or "none - read only">.
If anything is unclear or a read fails: stop, change nothing, and say what the practitioner needs to do.
Report: <where>, in counts and client codes only, under 150 words, starting with the routine name and date.
```

If the plugin does not load in the scheduled task, the prompt still carries the rules it needs.

## Prompts for the suggested routines

### Monday brief (Monday 07:30)

```text
You are running the "Monday brief" routine for the practice, unattended, at 07:30 UK time.
Use Temenara: follow its practice-guardrails skill (unattended rules) and the weekly-rhythm skill.
Job: prepare the Monday admin-day brief for this week.
Use the weekly-brief-writer agent for the reading.
Reads: the session calendar named in the settings; the Notion teamspace (named in the settings) views (Enquiries & wait list, Renewals "Coming up", Requests & incidents, Tasks & planning); QuickBooks open invoices (totals only); scheduled task status.
Do: counts only. Suggest at most three admin tasks for today. Change nothing (read only).
If anything is unclear or a read fails: stop, change nothing, and say what the practitioner needs to do.
Report: to the project thread, counts and codes only, under 150 words, starting "Monday brief, <date>".
```

### Friday wrap-up (Friday 16:30)

Same pattern with the weekly-rhythm skill's Friday wrap-up: sessions held, cancellations, enquiries in and out, invoices and payments (counts and totals), what carries to Monday. Read only.

### Waiting-list 4-week check (Monday 07:45)

The waiting-list skill; waitlist-matcher agent; Notion Enquiries & wait list and Available sessions. List codes waiting 4 weeks or more, days since last contact, and the suggested next action. Read only; any check-in email is a draft for the practitioner through the email-client skill.

### Renewals and CPD sweep (first Monday of the month, 08:00)

The renewals-compliance skill; renewals-watcher agent. Overdue, due within 30 and 90 days, [CONFIRM] gaps, CPD and supervision hours against requirements checked that day on the bodies' websites. Read only.

### Month-end close prep (3rd of the month, 08:15)

The month-end-close skill; books-reconciler then month-end-preparer agents. Unmatched bank lines, payouts not matched, open invoices, draft Monthly figures rows for last month. Read only: nothing is categorised, matched, posted or reconciled.

### Quarterly compliance review (1 January, April, July, October, 09:00)

The ethics-and-compliance skill; compliance-auditor agent. Policy register reviews due, processor agreements not filed, ICO fee date, insurance, data-rights clocks, the professional bodies in the settings changes since last quarter (web check with sources). Read only.

### Notion library check (15th of the month, 08:00)

The notion-brain skill; notion-librarian agent. Pages past review date, controlled documents without a version, Active policies without an effective date, changes with no Change Log row, Public or Client-only pages. Read only.

### Website and email check (first day of each quarter, 09:30)

The website-domain-email skill; website-checker agent. DNS and email authentication records for the practice domain, website availability, accessibility issues on key pages. Read only; changes go to the practitioner's administrator on the practitioner's say-so.
