---
name: weekly-rhythm
description: This skill should be used to prepare the practitioner's Monday admin-day brief, their Friday wrap-up, or any weekly summary of the practice (sessions, enquiries and waiting list, money, renewals and routine checks) using counts and aggregates only. Trigger phrases include "Monday brief", "admin day", "week ahead", "what's on this week", "Friday wrap-up", "end of week", "how did the week go" and "weekly summary".
---

# Weekly rhythm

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

Counts and aggregates only: no names, and no client codes in the main body. Where something needs the practitioner, give the count and offer the detail ("3 sessions need checking: show them?"). The detail, if they ask, uses codes.

Read through saved views and cheap calls first (see `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/notion-map.md` for view ids and the Notion quota).

## Monday brief (admin day)

Window: Tuesday to Friday this week, plus anything due this week.

Sources:

1. The session calendar named in the settings: sessions by day, online or in person, consultations.
2. Notion Sessions "Needs checking" view: count; also the count with Status "Removed from calendar (check)".
3. Notion Enquiries counters view ("New Enquiries & Waitlist"), people waiting four weeks or more, next actions due this week, consultations this week.
4. Notion Renewals "Coming up": due in the next 30 days, and anything overdue.
5. Notion Requests & incidents: open items and their respond-by dates.
6. QuickBooks: open invoices (count and total), past due (count), the next reminder date (16th, 21st or 28th), draft invoices waiting for approval around the 1st.
7. list_triggers: any routine whose last run failed.

Format (one screen):

```text
Monday brief: week of [DATE]
Sessions: [n] booked Tue to Fri ([n] online, [n] in person); [n] consultations.
Needs your eye: [n] sessions to check; [n] removed from the calendar.
Waiting list: [n] new enquiries; [n] waiting ([n] for 4 weeks or more); [n] next actions due this week.
Money: [n] invoices open, £[x]; [n] past due. Next reminders go on [DATE] if still unpaid.
Coming up: [n] renewals in the next 30 days ([categories]); [n] overdue.
Requests: [n] open; next respond-by [DATE].
Routines: all ran / [routine] failed on [DATE].
Suggested for today: 1. … 2. … 3. …
```

Suggest at most three admin items, most time-sensitive first.

## Friday wrap-up

Window: Monday to today.

```text
Friday wrap-up: week ending [DATE]
Sessions: [n] attended; [n] cancelled in time; [n] late cancellations or missed ([n] to confirm whether to charge).
Enquiries: [n] new; [n] added to the wait list; [n] consultations held; [n] became clients.
Money: £[x] received this week ([n] payments); [n] invoices still open (£[x]).
Routine emails: [n] payment reminders; [n] session reminders.
Carried to Monday: [n] items.
Next week: [n] sessions booked; [n] regular slots open.
```

Sources: Notion Sessions statuses for the week; Enquiries rows changed this week (dates); QuickBooks payments received this week (transactions_search, type Payment, date range) and open invoices; Resend list-emails for counts by template (counts only, never addresses).

## Delivering it

In the conversation by default. If the practitioner asks for it by email, it goes from contact@ to contact@ only, and still holds counts only. Saving it to Notion (Tasks & planning) needs their yes.

## Scheduled briefs

If the practitioner sets up a scheduled Monday or Friday run, follow the practice-guardrails unattended rules: read, count, report. The only send allowed is the internal email to the practice inbox.

## Companion tools

Notion notion-weekly-project-digest (what moved in Notion, counts only), enterprise-search:digest (cross-source digest with private sources excluded), productivity:update (method only). Agent: weekly-brief-writer, for scheduled runs.
