---
name: client-resources
description: This skill should be used when the practitioner wants to find, preview or share one of their printable therapy worksheets ("wheels") from the Client Resources catalogue, or add worksheet links to a client email. Trigger phrases include "worksheet", "wheel", "resource for a client", "handout", "send a resource", "bundle of resources", "grief wheel", "body sensation". It uses the Client Resources connector (search_resources, get_resource, create_bundle) and hands the wording to the client-comms skill.
---

# Client resources

The Client Resources connector holds the practitioner's catalogue of printable worksheets. It is read-only apart from create_bundle, which makes a temporary 24-hour download link for a ZIP.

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

## How to use it

1. **Search by topic, never by client.** Use search_resources with a general topic ("grief", "body sensation"). Never put a client's code, name or reason for therapy into a query. The practitioner chooses the topic; Claude does not infer it from anything about a client.
2. **Quote only returned URLs.** Use get_resource for one item by exact id. Never write a resource URL from memory.
3. **Single resource:** use its download URL. **Two or more:** show the practitioner the exact list and call create_bundle only after they confirm it; call again if the list changes. The link lasts 24 hours, so say so in the email.
4. **Sending** goes through the client-comms skill and the practitioner's email-client skill: prepare the email, run the send gate, and wait for their yes. The email carries the resource and a warm line from the phrase bank, nothing about why the person is in therapy.
5. **Record.** If a resource is sent to a client, add a one-line admin note to the Notion Sessions or Client Records page by code ("Resource sent: `<resource id>`"). No clinical content.

## Do not

- Choose a resource because of a client's difficulties, or write that reason anywhere.
- Offer resources to someone in distress; follow the risk-language-stop skill instead.

## Companion tools

pdf-viewer:open or anthropic-skills:pdf (previewing a worksheet PDF before choosing it), email-client (sending), Client Resources connector.
