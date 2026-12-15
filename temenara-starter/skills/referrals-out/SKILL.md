---
name: referrals-out
description: "Use when the practitioner needs to refer someone on or keep their network of trusted practitioners: 'who could I refer to', 'refer them on', 'add a practitioner', 'signpost', or when an enquiry is about to be marked Referred on. Does not send referrals without the practitioner's approval."
---

# Referrals out

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## The network

The practitioner's list of trusted practitioners will live in the Notion teamspace (named in the settings) (Support & knowledge) once that page is built. Until then, ask them where the current list is rather than starting a new one.

Each entry holds: practitioner name and practice; modality; the client groups and specialisms they publish; in person (town) or online; fee range and any reduced-rate places; usual waiting time; registration (BACP, UKCP, COSRT, HCPC or other) with a link to the public register; the date last checked; and the practitioner's own note on fit. These are professional contacts, not clients, so their names may be recorded.

To add or change an entry: check the practitioner's registration on the body's public register and their website (WebFetch), note the date checked, show the entry, and write it only after the practitioner's yes. Never record anywhere in the network which client was referred to whom.

## Finding options

The practitioner describes the need in practical terms only: type of therapy, individual or couple, in person or online, location, fee, timing. Never ask for or record clinical detail. Match on what practitioners publish about themselves. Offer two or three options, with why each might fit and anything to check (waiting time, fees).

## Drafting wording (/referral-draft)

Both kinds use [PLACEHOLDER] fields and the practice-voice skill.

1. **To the enquirer or client** (the usual case). Gently explain that the practitioner isn't able to offer the right help or a space just now, give the practitioners' names and how to contact them, and leave the choice with the person. Send through the email-client skill (client-message template) after approval.
2. **To a practitioner**, only with the person's explicit consent, which the practitioner confirms. A brief, factual note with only what the person agreed to share: [FIRST NAME], [CONTACT PREFERENCE], [AVAILABILITY], [IN PERSON OR ONLINE]. Any clinical or background information is for the practitioner to write themselves, if at all.

Mark the enquiry Referred on, with Last contacted, only after the practitioner's yes.

## General signposting

Where someone needs general support while they wait, point only to the services already in the practice's approved wording (the holiday-closure template's support box: Samaritans, NHS 111, 999) and to their GP. Don't recommend apps, books or services the practitioner hasn't chosen. Anything that suggests risk goes to the risk-language-stop skill first.

## Companion tools

practice-voice (wording), Notion database-query (referral network), deep-research (checking a practitioner's public registration, with the practitioner's agreement).
