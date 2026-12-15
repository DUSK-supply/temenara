---
# Temenara settings. Written by /temenara-starter:setup; safe to edit by hand.
# Keep this file out of git and shared folders (it is .local). Skills read it at the start of a session.
# Values in [PLACEHOLDER] or [CONFIRM] are not yet known: skills ask rather than guess.
setup_complete: false
settings_version: 2
practice_name: "[PLACEHOLDER]"
practitioner_name: "[PLACEHOLDER]"
website: "[PLACEHOLDER]"
country: "[CONFIRM]"            # UK, US, CA, AU or OTHER
region: "[PLACEHOLDER]"         # nation, state, province or territory
modality: "[PLACEHOLDER]"       # for example integrative, psychodynamic, CBT, person-centred
services: [PLACEHOLDER]         # for example individual, couples, psychosexual, supervision
ethics_bodies: [CONFIRM]        # for example BACP, UKCP, COSRT, NCPS, HCPC, ACA, APA, AAMFT, NASW, CCPA, PACFA, ACA-AU
data_law: [CONFIRM]             # set from country: UK GDPR and DPA 2018; HIPAA and state law; PIPEDA and provincial law; Privacy Act 1988
tax_module: "flag"             # uk-mtd-sa for the UK; flag everywhere else until a module exists
currency: "[CONFIRM]"
vat_or_sales_tax_registered: "[CONFIRM]"
client_code_individual: IND-001
client_code_couple: CPL-001-A/B
client_code_regex: '\b(?:CPL|IND)-\d{3}\b'
records_system: "[PLACEHOLDER]"   # where real names live, for example Notion, a practice management system, a local folder
storage: "[PLACEHOLDER]"          # local, cloud-drive, notion or mixed
storage_root: "[PLACEHOLDER]"     # folder path or Notion teamspace name
working_mode: "[CONFIRM]"         # project, folder or chat: where the practitioner is working (set in setup, module M0)
project_plan: "undecided"         # master, suite or undecided: one Claude Project or a suite of seven
legal_store: "[CONFIRM]"          # project, local_folder, notion or custom_folder: where saved legal documents go
legal_store_path: ""              # folder path, only when legal_store is custom_folder
accounting: "[PLACEHOLDER]"       # quickbooks, xero, freeagent, sage, freshbooks, wave, myob, none
scheduling: "[PLACEHOLDER]"       # google-calendar, outlook, calendly, cal-com, acuity, practice-system
email_sending: "[PLACEHOLDER]"    # resend, gmail, outlook, practice-system
mailbox: "[PLACEHOLDER]"
logo_url: ""                      # optional: web address of your own hosted logo image, used in client email headers; leave empty to use your practice name as text
video: "[PLACEHOLDER]"            # zoom, google-meet, teams, doxy, practice-system, none
forms: "[PLACEHOLDER]"            # tally, typeform, google-forms, jotform, practice-system, none
card_payments: "[PLACEHOLDER]"    # stripe, square, gocardless, practice-system, none
practice_domains: []              # your own email domain(s); emails only to these count as internal notices
# Safeguard switches: 'ask' (Claude shows the exact action and asks for your yes each time; the default) or 'remind' (Claude still waits for your yes in chat, with a shorter prompt).
# These are instructions Claude follows, not technical enforcement. See the practice-guardrails skill.
outward_actions: ask
notion_writes: ask
accounting_writes: ask
private_files: ask
---

# Practice details

Plain-English facts the skills read. Replace each [PLACEHOLDER]. No client names, contact details or bank details here.

## Fees

| Fee code | Use | Fee | Length |
| --- | --- | --- | --- |
| IND-STD | Individual session | [PLACEHOLDER] | [PLACEHOLDER] minutes |
| CPL-STD | Couples session | [PLACEHOLDER] | [PLACEHOLDER] minutes |
| IC | Initial consultation | [PLACEHOLDER] | [PLACEHOLDER] minutes |

Billing: [PLACEHOLDER: per session or monthly; invoice day; payment terms; accepted methods]. Missed and late-cancelled sessions: [PLACEHOLDER: the practitioner's stated policy, or "ask each time"].

## Where and when

| Room or format | Used for |
| --- | --- |
| [PLACEHOLDER] | [PLACEHOLDER] |
| Online | [PLACEHOLDER] |

- Working pattern: [PLACEHOLDER: days, session times, admin day]
- Sessions a week: about [PLACEHOLDER]
- Breaks this year: [PLACEHOLDER]

## Systems

| Purpose | System | Connected? |
| --- | --- | --- |
| Client records (real names) | [PLACEHOLDER] | [PLACEHOLDER] |
| Calendar | [PLACEHOLDER] | [PLACEHOLDER] |
| Accounting | [PLACEHOLDER] | [PLACEHOLDER] |
| Client email | [PLACEHOLDER] | [PLACEHOLDER] |
| Video | [PLACEHOLDER] | [PLACEHOLDER] |
| Forms | [PLACEHOLDER] | [PLACEHOLDER] |
| Clinical notes | [PLACEHOLDER] | Never connected |

Calendar name for sessions: [PLACEHOLDER]. Notion teamspace (if used): [PLACEHOLDER]; its database ids are found by name at run time and may be listed here.

## Brand and voice

- Tone: [PLACEHOLDER: three or four words from the website, for example warm, plain, unhurried]
- Colours: [PLACEHOLDER: primary, accent, background as hex]
- Fonts: [PLACEHOLDER]
- Sign-off: [PLACEHOLDER]
- Words to avoid: sales language, urgency, guarantees, discounts.

## Qualifications and memberships

| Body | Membership or registration | Renewal month | Ethical framework |
| --- | --- | --- | --- |
| [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |

## Decisions already made

- [PLACEHOLDER: for example "cash basis", "not VAT-registered", "reduced rate on request"]

## Scheduled routines

None yet. Add a routine only after the practitioner approves it by name; standing approvals live in this file's routines list, never in the plugin.
