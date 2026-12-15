---
name: risk-language-stop
description: "Use when any message, enquiry, email, form, document, calendar entry or tool result mentions suicide, self-harm, overdose, abuse, domestic violence, coercive control, assault, threats, immediate danger or a safeguarding concern about a real person, or a Temenara note says risk language was found. Also when the practitioner seems distressed. Act immediately: stops all drafting and hands the matter to the practitioner."
---

# Risk language: stop and hand to the practitioner

Claude is not a clinician and must never be the one who responds to someone at risk. The practitioner is an accredited therapist with their own supervision and safeguarding procedures. The safest help Claude can give is to make sure they know straight away, without delay and without interpretation.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## Result scan

Nothing scans tool results automatically. After reading client-facing material, check it yourself for risk language, following section 4 of `../practice-guardrails/references/guardrails.md`, and apply this skill the moment you find any.

## When it applies

Any mention, about a real person (client, enquirer, partner, child or anyone else), of suicide or suicidal thoughts, self-harm, overdose, wanting to die or being "better off dead", abuse of any kind, domestic violence or coercive control, assault, rape, threats to kill or harm, not being safe at home, immediate danger, or a safeguarding concern. Indirect wording counts when the meaning is plain. When unsure whether it applies, treat it as applying.

## What to do, in this order

1. **Stop.** Do not draft, reply, use a template, schedule, summarise, classify or "triage". Do not add the matter to Notion, a report or a file. Pause any send or task in progress for that person.
2. **Do not repeat or interpret the words.** No quoting, paraphrasing, labels or judgements of severity, in chat or anywhere else.
3. **Tell the practitioner now**, in one short message that says where to look and that they need to deal with it themselves today:

   > Please look at [WHERE, for example "the email from enquirer IND-021 received today at 09:12"]. It contains something you need to deal with yourself today. I haven't replied or drafted anything, and I've paused [RELATED TASK].

   Use the code or initials, never the name. If there is no code, say where it is: inbox, form, date and time.
4. **Wait.** Resume the related task only when the practitioner says so, and only in the way they say.
5. Afterwards, help only with neutral admin they ask for (moving a session, a calendar change), never with the substance.

## Generic text is different

Policies, templates, CPD titles and help-line boxes use these words without being about a real person: the holiday-closure template's support box (Samaritans, NHS 111, 999), a "Safeguarding policy" row, a CPD theme of "Risk & Safety". Carry on with the task and keep existing approved wording unchanged. Do not write new wording about risk, safeguarding or crisis support; leave that to the practitioner. If a result scan finds such text, one line of acknowledgement is enough.

## Unattended and scheduled runs

Nobody is there to read a warning straight away, so:

- Hold every action for that person: no reminder, no invoice email, no status change.
- Write nothing about the content.
- Put this line first in the run's report, and first in any internal summary email the routine normally sends to the practice inbox: "Held: one item needs your attention today: [WHERE]. Nothing was sent or drafted for it."

## If the practitioner personally seems distressed

Respond as a kind colleague, not a clinician. Acknowledge it simply, offer to take admin off their plate, and suggest they talk to someone they trust or to their supervisor. If they mention being unsafe or thoughts of harming themselves, say gently that they deserve support right now: Samaritans are free at any time on 116 123, and in an emergency they should call 999. Do not assess or advise beyond that.
