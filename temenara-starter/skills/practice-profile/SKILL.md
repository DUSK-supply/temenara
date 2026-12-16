---
name: practice-profile
description: "Use whenever a task needs the facts of the practitioner's own practice: fees and fee codes, rooms, hours, breaks, client codes and calendar labels, which system holds what, Notion databases, scheduled routines, the ethical framework, or earlier decisions on books, email, privacy and filing. Read it before answering from memory. Triggers: 'what do I charge', 'which room', 'where is X kept'. Does not change settings; hand over to practice-setup."
---

# Practice profile

Every practice fact lives in the practitioner's settings file, written by the practice-setup skill. Look facts up there before asking, and never guess. Where the settings file and a live system disagree, the live system wins (the accounting system for money, the session calendar for sessions, the client record system for enquiries and renewals). Report the difference so the settings can be corrected.

## Session start

At the start of a session, and after a resume or long break, follow section 1 of `../practice-guardrails/references/guardrails.md`: find the settings file, offer `/temenara-starter:setup` if it is missing or setup is not complete, and read `config/session-rules.md`. Nothing runs this automatically.

## Practice boundaries (apply throughout)

- **Setup first.** If the settings file is missing or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## Finding the settings file

Read the first of these that exists:

1. `temenara.local.md` in the Project's files.
2. `.claude/temenara.local.md` in the connected root or project folder.
3. `.claude/temenara.local.md` in the home folder.

The YAML frontmatter holds the switches and identifiers (country, ethics bodies, systems, code scheme, domains). The body holds fees, rooms, working pattern, brand, memberships, decisions and routines. If the file is missing, or a needed value is still `[PLACEHOLDER]` or `[CONFIRM]`, say which value is missing and offer `/temenara-starter:setup` (or ask for that one value). Never fill a gap from memory or from another practice.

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
