# Temenara for Claude

[![Version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FDUSK-supply%2Ftemenara%2Fmain%2F.claude-plugin%2Fplugin.json&query=%24.version&label=version&color=1E2528)](.claude-plugin/plugin.json)
[![Licence: Apache-2.0](https://img.shields.io/github/license/DUSK-supply/temenara?label=licence&color=1E2528)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-A4472E)](https://docs.claude.com/en/docs/claude-code/plugins)
[![Security policy](https://img.shields.io/badge/security-policy-4F5B60)](SECURITY.md)
[![Last commit](https://img.shields.io/github/last-commit/DUSK-supply/temenara?color=4F5B60)](https://github.com/DUSK-supply/temenara/commits/main)

Practice admin for therapists in private practice, kept firmly outside the therapy room.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cover-dark.png">
  <img src="assets/cover.png" alt="Temenara cover: the enclosure mark above the name Temenara and the line 'A quiet boundary around your practice'." width="1280">
</picture>

- Keeps your waiting list, diary and invoices in order
- Prepares month-end, Making Tax Digital and Self Assessment figures
- Uses client codes, never names, and asks before every send

Temenara is a Claude plugin for therapists, counsellors and psychotherapists. It looks after the business side of a solo or small practice: the waiting list, free session times, client emails, invoices, month-end, tax preparation, renewals, policies, data protection and routines. It never touches the therapeutic work. It does not read clinical notes, does not give clinical opinions, and stops if a message mentions risk to a real person.

Version 1.0.0. Made by DUSK Solutions. Licence: Apache-2.0.

## Contents

- [Start here: setup](#start-here-setup)
- [What it does](#what-it-does)
- [The safeguards](#the-safeguards)
- [Countries](#countries)
- [Connectors](#connectors)
- [Your settings](#your-settings)
- [What's inside](#whats-inside)
- [Testing](#testing)
- [Privacy](#privacy)
- [Support](#support)
- [Change history](#change-history)

## Start here: setup

Install the plugin from the Claude plugin directory, or in Claude Code:

```text
/plugin install temenara --marketplace DUSK-supply/temenara
```

Then run:

```text
/temenara:setup
```

Setup is a conversation of about 15 minutes. Claude asks about:

1. Your practice name and website. With your yes, Claude reads your public website only, to suggest your services, fees, hours, tone and brand. You confirm or correct everything.
2. Your country and region. This decides which data-protection law and tax rules apply.
3. Your modality, qualifications and professional bodies (for example BACP, UKCP, COSRT, BABCP, NCPS, ACA, APA, CCPA, PACFA or ACA Australia). These set the ethical framework the plugin works to.
4. How you code clients. The plugin uses codes, never names. If you have no scheme, it suggests IND-001 for individuals and CPL-001-A / CPL-001-B for couples.
5. Where the practice runs from: a local folder, cloud storage, Notion, or a mix. Claude can build the folder structure or Notion workspace for you.
6. Your current systems: calendar, email, accounting, payments, video, forms and client records. Claude shows how to connect each one and offers alternatives if one isn't available.
7. What Claude may do without asking each time. The default is to ask every time.

Your answers are saved in one file: `.claude/temenara.local.md` in your project. **Until setup is finished, the plugin pauses all practice actions.** You can still read files and answer setup questions. Run setup again at any time to change your answers.

<img src="assets/screenshot-setup.png" alt="Mock of Temenara's setup conversation using example data: Example Therapy Practice, client code IND-001." width="800">

## What it does

Ask in plain words, or use a command. Some examples:

| You want to | Say or type |
| --- | --- |
| See what needs doing this week | "Monday brief" or `/temenara:monday-brief` |
| Find free session times | `/temenara:open-slots` |
| Match an open slot to the waiting list | `/temenara:match-slot` |
| Review who has waited longest | `/temenara:waitlist-review` |
| Offer consultation times | `/temenara:consultation-options` |
| Email a client from a template | "Email CPL-004 a session reminder" or `/temenara:email-client` |
| Draft this month's invoices | `/temenara:monthly-invoicing` |
| Get the month's money summary | `/temenara:month-summary` |
| Prepare the next MTD quarterly update (UK) | `/temenara:mtd-check` |
| See renewals and dates coming up | `/temenara:renewals` |
| Check CPD and supervision hours | `/temenara:cpd-check` |
| Check a draft for names or clinical detail | `/temenara:privacy-check` |
| Check a policy or privacy notice | `/temenara:policy-check` |
| Check every connected system | `/temenara:systems-check` |
| Wrap up the week | `/temenara:friday-wrapup` |
| Get help | `/temenara:practice-help` |

Claude always prepares and shows first. It sends, books, changes a status or creates an invoice only after you say yes to that exact action.

## The safeguards

These rules are built into hooks that check every action. They cannot be switched off from a conversation.

- **Client codes only.** Names and contact details stay in your client records, your accounting system and the email you said yes to. Chat, notes, files and summaries use codes.
- **The risk-language stop.** If a message mentions suicide, self-harm, abuse or danger about a real person, Claude stops, drafts nothing, and asks you to deal with it yourself today.
- **No money, no tax submission, no deleting.** Claude never pays, refunds or moves money, never submits anything to a tax authority, and never deletes. It archives, voids or marks inactive instead, with your yes.
- **An exact yes.** Every send, change, invoice and status change waits for your yes to that exact action.
- **No clinical material.** Claude never opens clinical notes, health or intake form answers, supervision records, session recordings or form answers.
- **Video links.** Claude sends clients registration or join links only, never your host link.
- **No clinical opinions**, and no tax or legal advice. Claude points to the official source and marks anything unchecked [CONFIRM].

Some actions are always refused: deleting, paying, moving money, submitting tax, opening protected clinical folders, and writing into practice-management clinical notes. Other actions ask first. You can let named scheduled routines run without asking each time, but only for the exact action you approve.

## Countries

| Country | Ethics and data protection | Tax module |
| --- | --- | --- |
| United Kingdom | Full (UK GDPR, Data Protection Act 2018, ICO) | Full: Making Tax Digital for Income Tax and Self Assessment preparation |
| United States | Framework and HIPAA guidance [CONFIRM state rules] | Not yet: shows a FLAG and points to irs.gov |
| Canada | Framework and PIPEDA and provincial health-privacy guidance [CONFIRM] | Not yet: shows a FLAG and points to canada.ca |
| Australia | Framework and Privacy Act guidance [CONFIRM] | Not yet: shows a FLAG and points to ato.gov.au |
| Other | Asks you for your professional body and data law | Not yet: shows a FLAG |

Where there is no tax module, the plugin does not guess rules, rates or dates. Money summaries still work. US, Canadian and Australian tax modules are on the roadmap.

## Connectors

The plugin works with the connectors you already use. Every connector is read-only by default; writes ask first. Full list: [CONNECTORS.md](CONNECTORS.md).

| Purpose | Options |
| --- | --- |
| Accounting | QuickBooks, Xero, FreshBooks, FreeAgent, Sage |
| Card payments | Stripe, Square, GoCardless |
| Calendar and booking | Google Calendar, Microsoft 365, Calendly, Cal.com, Acuity |
| Email | Gmail, Microsoft 365 Outlook, Resend, Brevo, Titan, Zoho Mail |
| Files and records | Google Drive, OneDrive, Dropbox, Box, Notion, a local folder |
| Video | Zoom, Microsoft Teams, Google Meet, Doxy.me |
| Forms | Jotform, Tally, Typeform, Google Forms |
| Tax (UK) | Your accounting system's MTD feature, aligned.tax or flonancial, read-only |
| Website and domain | Squarespace, Cloudflare, your public pages (read-only) |

Some vendors are marked [CONFIRM availability at setup] because they are not yet in the connector directory.

## Your settings

Setup writes `.claude/temenara.local.md`. The top of the file holds settings such as your country, client code scheme and connectors. The rest is plain notes: fees, hours, rooms, breaks, brand, qualifications and decisions.

- Keep this file out of version control. It may hold your practice details.
- Settings that control the safeguards accept only `ask` or `remind`. Nothing turns a refusal into an allow.
- Restart Claude after editing the file by hand, so the hooks read the new values.

## What's inside

- **51 skills.** Hubs for the practice, the waiting list, capacity, client email, invoicing, month-end, tax, renewals, ethics and compliance, Notion, SOPs and routines, plus user commands such as `/temenara:open-slots`.
- **15 read-only agents.** Each one reads and reports; none can write, send or run commands. One of them, `setup-researcher`, reads your public website during setup.
- **Hooks.** A session-start check (setup, rules), a prompt check (risk language, contact details), a guard on every action, two review prompts for outgoing email and accounting contacts, and a result scan.
- **Configuration.** `config/tool-policy.json` (what is refused, asked or allowed), `config/connector-routing.json`, `config/settings.json` (defaults), risk terms and protected paths.

## Testing

```bash
python3 hooks/tests/test_hooks.py
python3 scripts/check_plugin.py
claude plugin validate .
```

The hook tests cover the guard, setup gate, risk stop, contact-detail checks and connector rules across the four launch countries.

## Privacy

The plugin stores no client data. It holds no names, contact details, bank details or clinical content, including in its tests. Your practice details stay in your own settings file. Claude reads your website only with your yes, and only its public pages.

## Support

Email [support@dusk.solutions](mailto:support@dusk.solutions). Please do not include client details in support emails. To report a way round a safeguard, see [SECURITY.md](SECURITY.md).

Roadmap and open questions: [docs/decisions-and-open-questions.md](docs/decisions-and-open-questions.md).

## Change history

- **1.0.0** (December 2026). First release. Setup interview and settings file; setup gate on every action; country-aware ethics, data protection and tax (UK full; US, Canada and Australia with a tax FLAG); connectors for accounting, payments, calendar, email, files, video, forms, tax, legal, compliance and domain, read-only by default; generic templates with visible placeholders; Apache-2.0 licence.
