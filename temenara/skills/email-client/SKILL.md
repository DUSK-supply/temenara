---
name: email-client
description: Interview the practitioner and prepare, test and (on their "send") send a branded client email through the practice's email templates (Resend by default) - session reminders, online session links, changes, cancellations, resources and worksheets, consultation confirmations, enquiry and waiting-list emails, payment reminders, one-off notes, practice updates, holiday closures and announcements. Use whenever the practitioner wants to email, message, remind, update or send something to a client, enquirer or all clients, even without naming a template.
argument-hint: "<what the email is for, e.g. 'session moved for J&Z to Thursday 7pm'>"
---

# Email a client (all Resend templates)

Request: $ARGUMENTS

This is the plugin's single route for one-to-one and broadcast client email. It combines the interview, the template library, client resources, the plugin's routing and the send gate. Monthly invoices belong to the **monthly-invoicing** skill; scheduled reminders belong to their routines (see `practice-profile/references/routines.md`).

Work as an interview. Ask only what the chosen email needs, in small groups of 1 to 3 questions, in plain English. Give a one-line recap after each stage. Use AskUserQuestion for choices with the recommended option first; plain questions for free text. Don't re-ask anything already given in the request: confirm it in the recap.

## Before anything else

1. **Risk wording.** If the request or anything read mentions suicide, self-harm, abuse or danger about a real person, follow the **risk-language-stop** skill: stop, draft nothing, and tell the practitioner to deal with it themselves today.
2. **Route check.** Invoices go to monthly-invoicing. A reply inside a mailbox thread is a draft shown to the practitioner. Everything else continues here.
3. **Live templates win.** Call the Resend connector's `list-templates` / `get-template` (primary connector: "Resend"; the duplicate "resend" connector is a fallback only, see CONNECTORS.md) and use the live variables.

## Ground rules (apply at every stage)

- **Approval before sending.** Nothing goes to a client until the practitioner has approved the final review in Stage 6. Tests go to the practice's own contact@ address and to the practitioner's administrator, in one email, and only to them (if the administrator's address isn't known in this session, ask the practitioner; never guess it). Their subject starts with "[TEST]".
- **No clinical content.** Never ask for, add or summarise session content, diagnoses or reasons for therapy. If their message includes any, point it out gently and suggest wording without it.
- **No client data kept.** Don't put client names or details in memory, file names, task names or skills. Use initials in any working notes.
- **Urgent or crisis matters.** If the request suggests risk or crisis, stop and tell them to handle it directly rather than by templated email.
- **Monthly invoices** belong to the monthly-invoicing skill. Point them there.
- **Send guard.** Before showing any email for approval, and again before sending, follow the send guard in `../practice-guardrails/references/guardrails.md` (section 2): placeholders, host links, recipient count, client codes, risk words. Nothing checks this automatically. If an item fails, fix the cause; never route round it with another tool, the shell or an API call.
- **Codes in, names out.** Use calendar codes and client codes only to find records. Never put a code, calendar label or anything clinical in client-facing text.

## Stage 1. What kind of email?

Ask "What kind of email is this?" and give choices in two groups if needed. Map the answer to a template:

| Their answer | Template alias | Sender |
| --- | --- | --- |
| Resources or worksheets before a session | `session-resources` | contact@ |
| Reminder of an upcoming session | `session-reminder` | contact@ |
| The Zoom link for an ongoing (already onboarded) client's online session, individual or couple | `online-session-link` | contact@ |
| Moving a session to a new date or time | `session-change` | contact@ |
| Cancelling a session | `session-cancellation` | contact@ |
| Confirming an in-person initial consultation (asks them to pay to confirm) | `in-person-initial-consultation` | contact@ |
| Confirming an online (Zoom) initial consultation (asks them to pay to confirm) | `consultation-online` | contact@ |
| Replying to a new enquiry | `enquiry-received` | contact@ |
| Adding someone to the waiting list | `waitlist-added` | contact@ |
| Offering a waiting-list space | `waitlist-offer` | contact@ |
| Checking a waiting-list person is still interested | `waitlist-checkin` | contact@ |
| Chasing an unpaid invoice | `payment-reminder` | invoices@ |
| A one-off personal note to one or more named clients (no Unsubscribe link) | `client-message` | updates@ |
| Practice news to all clients (group mailing) | `practice-update` | updates@ |
| Holiday or closure notice | `holiday-closure` | updates@ |
| Announcement with a button, such as a new service or link | `announcement` | updates@ |

All replies go to contact@. If nothing fits, suggest `client-message` for a one-off note, or say a new template would be a separate build. `practice-update`, `holiday-closure` and `announcement` have an Unsubscribe link that only works in a group mailing, so for individual sends use `client-message` instead of `practice-update`.

## Stage 2. Who is it to?

Ask whether it goes to **one client or couple**, **several named clients**, or **all current clients**.

- **One client or couple:**
  - Ask for the name. Look up the QuickBooks contact (`contacts_search`) and confirm the record and email with them.
  - Use the accounting system's billing emails only. Resend contacts are for marketing and broadcasts.
  - For a couple, ask whether to send to one partner or both. Use both only if both addresses are on the record or they give them.
  - Ask the greeting name, for example the first name or "Kate and James". If the message is written to one person ("you and Henry"), greet that person.
- **Several clients:** send one email per client, each with their own greeting. Never put different clients in the same To, CC or BCC.
- **All current clients:** this suits only `practice-update`, `holiday-closure` and `announcement`. It goes as a Resend broadcast to the "Current clients" segment.
  - Broadcasts don't take template variables. Fetch the template HTML and text with `get-template`, then fill every variable yourself.
  - Use `{{{contact.first_name|there}}}` for CLIENT_NAME, and leave `{{{RESEND_UNSUBSCRIBE_URL}}}` as it is.
  - Pass the result to `create-broadcast` (from updates@, reply-to contact@). Send it only after approval.
- **Someone not yet a client** (enquiry or waiting list): ask for their name and email. Don't create a QuickBooks record unless they ask.

## Stage 3. Details for the chosen template

Read `references/template-details.md` for the shared template standard, the per-template questions, fixed wording, session defaults, client codes, online clients and Zoom-link rules, practice breaks and timing. For session-resources, also read `references/resources-and-bundles.md` (Client Resources search, confirmation, `get_resource` mapping and the 24-hour Download all bundle). To preview a worksheet PDF before choosing, use the **client-resources** skill (it can open the file with the pdf-viewer or pdf skills).

Key rules that always apply:

- Session dates in house style: "4:15pm · Friday 4 December"; future at send time; outside practice breaks (breaks are listed in the settings).
- Zoom: only the client's **registration** link (`/meeting/register/`), never the host link from the calendar (`zoom.us/j/...`). If missing, ask the practitioner.
- Consultation emails: always ask for the booking payment link; never invent one.
- Payment reminders: amount, due date and pay link come from QuickBooks (`transactions_get`, and the "View and pay" link from `transactions_get_pdf`).

## Stage 4. The personal message

Every template now has a message area. Ask: "Would you like to write a personal message, give me a few points to write it from, or use the standard wording?" Show them the template's standard wording (its `BODY_TEXT` fallback) so they know what they'd be replacing.

**Improve the message**, whether they wrote it or gave points:

- **Correctness:** fix grammar, spelling (UK English), punctuation, spacing and typos.
- **Flow:** make it read warmly and naturally. Use contractions, cut repetition, and use short paragraphs, one per topic.
- **Their voice:** keep every practical detail they gave and their personal tone. Don't add facts, promises, dates or anything clinical.
- **Replacing the standard wording:** a custom message replaces it entirely. If the standard wording carried something that still matters (cancellation terms, "please reply to confirm", "you won't be charged"), say so and offer to work it in, or check whether it no longer applies.
- **Don't repeat the fixed wording:** avoid restating what the template already says (see "Fixed wording" in Stage 3), such as the session time or the closure dates.
- **The professional body's ethical framework:**
  - Professional, warm and clear.
  - Respects the client's autonomy and confidentiality.
  - Refers to sessions only in general terms ("as I mentioned in our last session").
  - Collaborative language ("our session").
  - No guarantees, outcome claims or overly familiar wording.
  - In couples work, include both partners equally.
  - Payment wording stays non-judgemental.
- **Show it as a review:** their original (or their points), the improved version, and a short "what I changed and why" list. You can suggest one optional addition, but don't include it unless they agree.

Then ask "Approve the message, or would you like changes?", with the choices **Approve**, **Make changes** and **Write it differently**. Repeat until they approve. Every edit they make is final wording; check only its grammar.

## Stage 5. Build the email

Build each variable by hand from the template's file in `references/templates/` and the blocks in `references/blocks.md` (message slots, session box and `.ics` invite, fee, couple tip, resources and bundle). The steps and per-template variable list are in `references/build-reference.md`; practice details come from the settings (`references/practice-details.md`). Fill every variable for a real send; fallbacks are a safety net, not a plan. Check that no value passes Resend's 2,000-character limit and none still holds a `%%` token or a `[PLACEHOLDER` marker.

## Send gate (before every send)

Run the 10-point gate in `references/send-gate.md` and show it as part of the Stage 6 summary. For a second pair of eyes, run the **send-gate-reviewer** agent on the prepared payload (it returns GO or HOLD and never sends). For wording help on a hard message (a fee change, a missed-session charge, an ending), the **practice-voice** skill's conversation frameworks apply; for deliverability questions, the **website-domain-email** skill.

## Stage 6. Final review and approval

Show one summary:

- template;
- from and reply-to;
- to (name and email, or segment and contact count);
- subject;
- the session line (time · date, where, and whether there's a calendar invite);
- the approved message, or "standard wording";
- any fixed details (fee and payment link, offer, invoice, closure dates);
- for resources: each title with its `url` and `preview_url`, plus the Download all link and its expiry time (UK), or "none: one resource only";
- attachments.

Then ask "Ready to send?" with these choices:

1. **Send now**
2. **Send a test first:** send it to the two test recipients (contact@ and the practitioner's administrator, as in Ground rules), check the rendered HTML with `get-email`, then return to this question.
3. **Change something:** return to the relevant stage, then show the summary again.

Send only after **Send now**. If there's a bundle and more than an hour has passed since it was created, create a new one and show the new expiry before sending.

- **Individual:** `send-email` with the template, variables and attachments. Use idempotencyKey `<alias>/<QuickBooks id or email>/<YYYY-MM-DD-HHMM>` and the tag `type=<alias>`. For several clients, send one at a time and stop if any send fails.
- **Broadcast:** create it, show the broadcast summary, then send it.

Finish with a short recap: what was sent, to whom (by first name) and when. Mention anything to follow up. Don't save the message anywhere else.

## Companion tools

- client-resources (worksheet search and preview), practice-voice (wording), risk-language-stop, send-gate-reviewer agent, monthly-invoicing (invoices), waiting-list (enquiry and wait-list emails), contact-standards (which address is on record).
- Installed skills it may call on: resend:resend and resend:email-best-practices (API details, deliverability), resend:react-email (only for template rebuilds), design:ux-copy (subject lines and buttons), howtotalk:nvc / howtotalk:desc / howtotalk:difficult-conversations (wording a difficult admin message, never clinical), pdf-viewer:open or anthropic-skills:pdf (previewing a resource PDF).

## Files

- `references/templates/`: one Markdown file per template (subject, sender, variables and fallbacks, wording, layout, plain text), with `_shared.md` for the shell, components, footer and shared wording, and `README.md` as the index. Change a template only on the practitioner's request: edit the file, rebuild the HTML from its components, show them, then update and publish in Resend after their yes.
- `references/blocks.md`: HTML blocks for message slots, session box, calendar links, invite, resource cards, Download all, fee line and couple tip.
- `references/practice-details.md`: where each practice detail in a template comes from.
- `references/template-details.md`, `references/resources-and-bundles.md`, `references/build-reference.md`, `references/send-gate.md`.

## Practice boundaries

- Does not send monthly invoices (monthly-invoicing) or reply inside a mailbox thread (draft for the practitioner). Does not handle risk or crisis wording (risk-language-stop). Does not write clinical content or give clinical, legal or tax advice.
