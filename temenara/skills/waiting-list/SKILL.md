---
name: waiting-list
description: This skill should be used for enquiries, the waiting list and initial consultations in the practitioner's practice - adding or updating an enquiry, reviewing who has waited too long, matching an open slot, offering a slot or a consultation, moving someone through the consultation stage, or closing an enquiry. Trigger phrases include "new enquiry", "add to the waiting list", "who's been waiting", "waiting list review", "match this slot", "offer a consultation", "consultation pending", "referred on", "withdrawn" and "New Enquiries & Waitlist".
---

# Waiting list and consultations

The waiting list lives in Notion: the Notion teamspace > Practice Manager > Enquiries & wait list, one row per enquiry from first contact until the person starts, is referred on or withdraws. Fields, options and view ids are in `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/notion-map.md`. Fetch the data source before relying on a field name.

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

## Privacy on this page

- An Enquiries row is one of the two places a real name may be written. Everywhere else (chat, summaries, reports, files) use the Client code given at first enquiry. If no code has been given yet, say "enquiry received [DATE]" and ask the practitioner to assign one.
- Notes are admin only: dates, preferences, next steps. Never record what someone is struggling with, even when their message says so. Leave it in the original email.
- Any risk wording in an enquiry: follow the risk-language-stop skill before anything else.

## The flow

| Status | Meaning | Fields that change |
| --- | --- | --- |
| New | Just arrived | Date received, Source, Enquiry type, Preferred contact |
| Replied | Acknowledged (enquiry-received email) | Last contacted |
| On wait list | Waiting for a space (waitlist-added email) | Date added to wait list; Enquiry type, Format, Fee band, Preferred days, Preferred times |
| Slot offered | A regular slot offered directly (waitlist-offer email) | Matched session; the Available sessions row goes to Held; Next action date = reply-by date |
| Consultation offered | An initial consultation time offered. This takes them off the wait list, so the four-week clock stops | Next action date |
| Consultation booked | Date set and fee paid in advance through the booking system booking link | Consultation date; Consultation paid ticked |
| Consultation pending | The consultation has happened and they are deciding | Next action date for a check-in |
| Became client | Going ahead | Client code, Client relation; the client-lifecycle skill takes over |
| Referred on / Withdrawn | Closed | Last contacted; the referrals-out skill handles referrals |

Supervision and training enquiries use the same rows, but their fees are not published [CONFIRM], so ask the practitioner before offering anything.

## Emails at each step

Send through the email-client skill (all from contact@). Check live aliases with list-templates first.

| Step | Template alias |
| --- | --- |
| Acknowledge an enquiry | enquiry-received |
| Added to the list | waitlist-added |
| Still interested? | waitlist-checkin |
| Offer a regular slot | waitlist-offer |
| In-person consultation | in-person-initial-consultation (the email-client skill's table calls it consultation-confirmation; use the live alias) |
| Online consultation | consultation-online (needs the booking payment link and the Zoom link from the practitioner) |

## Reviewing the list (/waitlist-review)

1. Read the "Wait list", "Consultation stage" and counters views in view mode. Avoid SQL: the quota is small.
2. Work out days waiting as today minus "Date added to wait list" (the "Waited too long" formula ticks at 28 days, but view mode doesn't show formula values).
3. Report counts first: new enquiries not yet replied to, people on the list, people waiting four weeks or more, consultations offered, booked and pending, slots held.
4. Then an action list by code: waited four weeks or more (longest first); next action dates due or past; no contact for four weeks or more (suggest a waitlist-checkin) [CONFIRM how often the practitioner wants check-ins]; consultations booked but not yet paid; pending decisions past their check-in date.
5. Offer the next steps (emails, Notion updates) and do nothing until the practitioner says which.

## Matching a slot (/match-slot)

1. Take the slot from an Available sessions row (Status Available) or from the capacity-planner skill: Day, Time, Room, Suits.
2. Find candidates On wait list (and Consultation pending, if the practitioner asks) whose details fit:
   - Enquiry type fits Suits: an individual suits the individual room or online, a couple suits the couples room or online (rooms from the settings).
   - Format allows the room: Online only means Zoom; In person only means not Zoom; Either fits any room.
   - Preferred days include the day, and Preferred times include the time band (Morning before 12:00, Afternoon 12:00 to 17:00, Evening from 17:00).
3. Rank by longest wait first, then by closeness of fit. Flag Fee band Reduced: whether a reduced-rate place is available is the practitioner's decision.
4. Present up to three candidates by code, with why each fits and any doubts. The practitioner chooses.
5. Prepare one summary for approval: the email (waitlist-offer, or a consultation template), and the Notion changes (Enquiries: Status, Matched session, Last contacted, Next action date; Available sessions: Status Held, Matched enquiry). Apply only after their yes, and log each change in the Change Log.

## Adding a new enquiry

With the practitioner's yes, create the row from what they or the enquiry gives: Name, Email or Phone, Preferred contact, Source, Date received, Enquiry type, Format, preferences, Status New, and the next unused Client code (check the highest code in both Clients and Enquiries; never reuse one). Then offer the enquiry-received email.

## Unattended runs

Count and report only. Never change a status or email an enquirer in a scheduled run.

## Companion tools

marketing:email-sequence (only a gentle, approved check-in sequence; no sales language), Notion create-database-row and database-query (Enquiries & wait list), email-client (enquiry and waiting-list templates). Agent: waitlist-matcher.

## Additional resources

- **`references/matching-examples.md`**: worked matching examples and edge cases (fortnightly slots, couples wanting online, reduced-rate requests).
