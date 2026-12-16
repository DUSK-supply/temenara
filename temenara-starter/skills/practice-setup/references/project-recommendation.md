# Claude Project recommendation

Read by practice-setup, module M0, when the practitioner is not working in a Claude Project. Show a short message first (why, name, the one-paragraph text), then details only if asked. Skills marked (P) are in the Practice plugin and are named only when it is installed; `legal-sources` is in this plugin.

## Why

A Project keeps setup documents, practice details and project memory together, so Claude builds personalised references over time instead of starting cold each chat.

## Name and text

Suggest "Private Practice" (or "[practice name] HQ"). For "What do you want to work on?", offer one editable paragraph built from the settings where they exist:

> Running my private practice: waiting list, diary, invoices, tax preparation, renewals, compliance and client communications. Use the Temenara plugin. Use client IDs and initials only, never names.

## Claude-only or one local root folder

Recommend Claude-only. Suggest one local root folder only when the practice already keeps a single well-organised business folder. Connect that one root, never a drive or the home folder, and offer the layout in `workspace-layouts.md`. Folders holding clinical notes and client records stay unconnected.

## Context documents to add

Blank or practice-level only: contracts and agreements (blank templates), brand assets, accreditation and certification documents, policies, client handbook, templates and forms, insurance and registration summaries.

Never add: client records, clinical notes, completed forms, signed documents carrying client names, supervision records or recordings.

## Instructions seed (paste into the Project)

```
Practice: [practice name]. Country: [country].
Use the Temenara plugin for practice tasks.
Client IDs: IND-000 for individuals, CPL-000-A and CPL-000-B for couples. Use IDs and initials only, never names, clinical notes or health details.
Ask before sending, booking, posting or changing anything.
Not legal, clinical or tax advice: point to the official source.
Read temenara.local.md in the Project files before practice tasks.
```

## One Project or a suite

Start with one master Project, `01 Private Practice HQ`. Move to a suite when separation helps, mainly for privacy: only Project 06 holds client IDs and referral notes. Each Project gets its own instructions seed, context documents, artefacts and scheduled tasks (offered, never default).

| # | Project | Main skills | Context documents | Scheduled task offered |
|---|---|---|---|---|
| 01 | Private Practice HQ | practice-hub, practice-profile, practice-help, monday-brief, friday-wrapup, weekly-rhythm | settings file, brand, handbook | weekly brief |
| 02 | Finance & Bookkeeping | month-summary, monthly-invoicing (P), month-end-close (P), tax-mtd-self-assessment (P), year-end-pack (P) | fee schedule, accounting notes, tax calendar | month end |
| 03 | Schedule & Planning | open-slots, match-slot, capacity-planner, waiting-list, waitlist-review | working pattern, room list | weekly slot review |
| 04 | Legal & Compliance | legal-sources, policy-check, privacy-check, renewals, risk-language-stop, ethics-and-compliance (P) | policies, accreditation documents, saved legal copies | legal sources check (monthly) |
| 05 | CPD & Training | cpd-check, renewals, knowledge-base | CPD rules, own learning log | CPD review (quarterly) |
| 06 | Clients & Referrals | new-client, client-lifecycle, ending-client, client-comms, email-client, referral-draft, referrals-out, client-resources | contract and consent templates, handbook, referral partner list (professionals only) | none |
| 07 | Support & Knowledge | practice-help, knowledge-base, practice-search, find, notion-brain, systems-check | SOPs, how-to notes | none |

Project 06 seed adds: IDs `IND-000`, `CPL-000-A`, `CPL-000-B`; initials for calendar events; referral notes hold professional contacts and non-clinical reasons only.

## Folders versus Projects

Project numbers 01 to 07 name Claude Projects. The local folder tree in `workspace-layouts.md` (00 Inbox to 99 Archive) is unchanged. Saved documents use plain-word folders inside the chosen store: Practice HQ, Legal & Compliance, Finance, Schedule, CPD, Clients & Referrals (templates only).
