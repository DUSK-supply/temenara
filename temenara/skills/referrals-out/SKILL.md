---
name: referrals-out
description: This skill should be used when the practitioner needs to refer someone on or keep their network of trusted practitioners - "who could I refer to", "refer them on", "referral list", "add a practitioner", "draft a referral note", "signpost", "I can't take them, who else could help" - or when an enquiry is about to be marked Referred on.
---

# Referrals out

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
