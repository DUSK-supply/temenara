---
name: practice-profile
description: "This skill should be used whenever a task needs the facts of the practitioner's own practice - fees and fee codes, rooms, hours and the weekly pattern, breaks, client codes and calendar labels, which system holds what, the Notion teamspace and databases, the scheduled routines, the ethical framework, or decisions already made on books, email, privacy and filing. Use it before answering from memory: the settings file holds these facts. Trigger phrases include \"what do I charge\", \"what fees and hours have I got recorded\", \"what have you got on file for my practice\", \"which room\", \"what's the code for\", \"where is X kept\", \"which Notion database\", \"what runs automatically\", \"is it decided that\" and \"remind me how we do X\"."
---

# Practice profile

Every practice fact lives in the practitioner's settings file, written by the practice-setup skill. Look facts up there before asking, and never guess. Where the settings file and a live system disagree, the live system wins (the accounting system for money, the session calendar for sessions, the client record system for enquiries and renewals). Report the difference so the settings can be corrected.

## Session start

At the start of a session, and after a resume or long break, follow section 1 of `../practice-guardrails/references/guardrails.md`: find the settings file, offer `/temenara:setup` if it is missing or setup is not complete, and read `config/session-rules.md`. Nothing runs this automatically.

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

## Finding the settings file

Read the first of these that exists:

1. `.claude/temenara.local.md` in the current project folder.
2. `.claude/temenara.local.md` in the home folder.

The YAML frontmatter holds the switches and identifiers (country, ethics bodies, systems, code scheme, domains). The body holds fees, rooms, working pattern, brand, memberships, decisions and routines. If the file is missing, or a needed value is still `[PLACEHOLDER]` or `[CONFIRM]`, say which value is missing and offer `/temenara:setup` (or ask for that one value). Never fill a gap from memory or from another practice.

## How to use the facts

- **Fees.** Use the fee codes in the settings table exactly. If a session does not fit a code, ask.
- **Client codes.** Use the scheme in `client_code_individual` and `client_code_couple`. Codes are given at first enquiry and never reused. For a couple, the -A partner is the billing and email contact unless the settings say otherwise.
- **Calendar labels.** Session titles in the calendar use initials or codes, never full names. Match a session to a client on the label stored in the client record, never on a guess.
- **Country.** `country` decides which data law, ethical framework and tax module apply (ethics-and-compliance and tax skills). Anything outside the supported countries is a FLAG, not a guess.
- **Systems.** Use the connector named for each purpose in the settings, through the routes in `config/connector-routing.json`. If it is not connected, say so and offer the alternatives listed there.

## Additional resources

- **`references/notion-map.md`**: the recommended Notion layout (pages, databases, fields and options) and the rules for editing Notion safely. Read it before any Notion read or write.
- **`references/routines.md`**: optional scheduled routines, what each may do, and how a practitioner turns one on.
- **`references/settled-decisions.md`**: how decisions are recorded so they are never re-asked or quietly changed.
- **`CONNECTORS.md`**: every supported connector, what it is for and how Claude treats it.
- **`skills/practice-setup/references/settings-template.md`**: the settings file layout.
