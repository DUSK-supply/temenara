---
name: capacity-planner
description: This skill should be used when the user asks about free time, open slots or capacity in the practitioner's practice diary - "what slots are free", "do I have space for a couple", "open slots next month", "how full am I", "find consultation times", "when could I see someone online", "is there a fortnightly gap" - or when the waiting-list skill needs a slot to offer. It reads the session calendar named in the settings and never changes it without approval.
---

# Capacity planner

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

## Source and access

- The session calendar named in the settings is the only session calendar. Find it by name with list_calendars; never hard-code its id or use another calendar for practice work. Notion Calendar shows the same Google calendar; its separate "Signals" calendar is not part of the practice.
- Read with list_events or search_events for the window needed. Creating or moving events is an outward action: prepare it and ask. Claude never deletes events.
- Event titles are calendar labels (codes). Non-client events (supervision, personal appointments, admin blocks) count as busy. Call them only "busy": never list or describe them.

## The working week

Monday is admin only. Tuesday to Thursday: morning sessions, an afternoon break, then one or two evening sessions. Friday: four or five back-to-back sessions, finishing at 3pm or 4:15pm. Sessions last 60 minutes. About 18 sessions a week is a full week.

The slot grid (the usual start times) is not written down yet. Derive it from the last eight weeks of the calendar, using the start times actually used on each weekday and the gaps that fit the pattern above. Show the derived grid to the practitioner once, marked [CONFIRM], and use it once they agree.

## Rooms and fit

| A free time can be offered as | Room |
| --- | --- |
| An individual session in person | The individual room in the settings |
| A couple session in person | The couples room in the settings |
| An online session, individual or couple | Zoom |

The practitioner works alone, one session at a time, so a free time can be offered as any of the three unless they give a room constraint.

## Counting free time

1. Build the grid for the window (default: the next four weeks from tomorrow). Skip Mondays, practice breaks (the breaks listed in the settings) and days with all-day busy events.
2. Mark a slot busy if any event overlaps it. Events marked "(tbc)" count as busy and are flagged.
3. Take recurrence into account. A slot held by a fortnightly client is free on alternate weeks: count it as half free, and offer it only to someone wanting fortnightly sessions. A monthly client's slot is free three weeks in four. Where the calendar alone is unclear, check Frequency and Regular slot in Notion Clients.
4. Work out the load: sessions a week against about 18, regular slots open every week, alternate-week slots, and one-off gaps.

## Output (/open-slots)

```text
Next 4 weeks: [n] weekly slots open, [n] alternate-week slots, [n] one-off gaps.
Average [n] sessions a week (full is about 18).

Day   Time   Free            Can be offered as
Tue   10:00  every week      Individual (room A), Couple (room B), Online
Wed   18:30  alternate wks   ...
Fri   12:15  13 Jan only     ...
```

No client codes are needed in this output, and never personal event details.

## Consultation options (/consultation-options)

Offer two or three times within the next two weeks (or the window the practitioner gives), preferring times that could become the person's regular slot and spreading them across days and times of day. Check each date is outside a break and still free on that day. Write them in house style ("10:00 · Tuesday 12 January, room A"). Then hand over to the email-client skill (in-person-initial-consultation or consultation-online). The practitioner supplies the booking payment link, and the Zoom link for an online consultation.

## Recording open slots

With the practitioner's yes, add one Notion Available sessions row per regular open slot (Slot, Day, Time, Room, Suits, Available from, Status Available) so the waiting-list skill can match it. Log each row in the Change Log.

## Larger scans

For a long window or a full-year view, use the capacity-scanner agent, which reads the calendar and returns the open-slot table without filling this conversation with raw events.

## Companion tools

Google Calendar suggest_time and list_events (the session calendar), operations:capacity-plan (method for longer-range planning). Agent: capacity-scanner.
