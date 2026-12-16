# Temenara Starter for Claude

Practice admin for therapists in private practice, kept firmly outside the therapy room.

- Keeps your waiting list, diary and invoices in order
- Prepares month-end, Making Tax Digital and Self Assessment figures
- Uses client codes, never names, and asks before every send

Temenara Starter is the free Claude plugin for therapists, counsellors and psychotherapists. It looks after the business side of a solo or small practice: the waiting list, free session times, client emails, invoices, month-end, tax preparation, renewals, policies, data protection and routines. It never touches the therapeutic work. It does not read clinical notes, does not give clinical opinions, and stops if a message mentions risk to a real person.

Version 1.0.0. Made by DUSK Solutions. Licence: Apache-2.0.

**Starter and Practice.** This plugin is the free front door: profile, waiting list, diary reads, client emails, referrals, CPD hours, weekly briefs and the safeguards. [Temenara Practice](https://github.com/DUSK-supply/temenara/blob/main/temenara-practice/README.md) is a separate plugin, designed to be used alongside this one, that adds tax, month end, legal sources, compliance audits, routines and agents.

## Contents

- [Start here: setup](#start-here-setup)
- [What it does](#what-it-does)
- [The safeguards](#the-safeguards)
- [Countries](#countries)
- [Connectors](#connectors)
- [Your settings](#your-settings)
- [What's inside](#whats-inside)
- [Privacy](#privacy)
- [Support](#support)
- [Change history](#change-history)

## Start here: setup

Install the plugin from the Claude plugin directory, or in Claude Code (see the [official plugin docs](https://docs.claude.com/en/docs/claude-code/plugins)):

```text
/plugin install temenara-starter --marketplace DUSK-supply/temenara
```

Then run:

```text
/temenara-starter:setup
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

## What it does

Ask in plain words, or use a command. Some examples:

| You want to | Say or type |
| --- | --- |
| See what needs doing this week | "Monday brief" or `/temenara-starter:monday-brief` |
| Find free session times | `/temenara-starter:open-slots` |
| Match an open slot to the waiting list | `/temenara-starter:match-slot` |
| Review who has waited longest | `/temenara-starter:waitlist-review` |
| Offer consultation times | `/temenara-starter:consultation-options` |
| Email a client from a template | "Email CPL-004 a session reminder" or `/temenara-starter:email-client` |
| Get the month's money summary | `/temenara-starter:month-summary` |
| See renewals and dates coming up | `/temenara-starter:renewals` |
| Check CPD and supervision hours | `/temenara-starter:cpd-check` |
| Check a draft for names or clinical detail | `/temenara-starter:privacy-check` |
| Check a policy or privacy notice | `/temenara-starter:policy-check` |
| Check every connected system | `/temenara-starter:systems-check` |
| Wrap up the week | `/temenara-starter:friday-wrapup` |
| Get help | `/temenara-starter:practice-help` |

Claude always prepares and shows first. It sends, books, changes a status or creates an invoice only after you say yes to that exact action.

## The safeguards

These rules are written into the plugin's skills, and Claude follows them in every session. They are instructions, not technical locks, so read what Claude proposes before you say yes.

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

The plugin also declares one optional remote connector, Temenara, in `.mcp.json`. It stores no client or practice data and sends nothing until you connect it. Every Starter skill works without it.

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
- Start a new conversation after editing the file by hand, so Claude reads the new values.

## What's inside

- **37 skills.** Hubs for the practice, the waiting list, capacity, client email, referrals, CPD, renewals, Notion, plus user commands such as `/temenara-starter:open-slots`.
- **5 agents.** Two safety reviewers work fully offline from this plugin: `send-gate-reviewer` checks an email before it goes, and `privacy-reviewer` checks a draft for client-identifying content. Three more, `setup-researcher`, `weekly-brief-writer` and `notion-librarian`, are short shells that fetch their working brief from the Temenara connector once you have signed in for free. Without sign-in they tell you so and stop. All agents read and report; none send.
- **Guardrails.** Plain instructions in the `practice-guardrails` skill: a setup check at the start of each session, a risk-language check, a confirm-before-send rule for email and broadcasts, a confirm-and-standardise rule for accounting contacts, and a check of tool results before acting.
- **Configuration.** `config/tool-policy.json` (what is refused, asked or allowed, as guidance for Claude), `config/connector-routing.json`, `config/settings.json` (defaults), risk terms and protected paths.

## Privacy

Temenara stores no client or practice data, in the plugin or on its servers. It holds no names, contact details, bank details or clinical content, including in its tests, and keeps no copy of your practice profile, reminders, CPD log or invoices. You connect your own Notion, accounting system and storage, and those hold your records. Your practice details stay in your own settings file. Claude reads your website only with your yes, and only its public pages.

## Support

Email [support@dusk.solutions](mailto:support@dusk.solutions). Please do not include client details in support emails. To report a way round a safeguard, see [SECURITY.md](SECURITY.md).

## Change history

- **1.0.0** (December 2026). First release. Setup interview and settings file; setup gate on every action; country-aware ethics, data protection and tax (UK full; US, Canada and Australia with a tax FLAG); connectors for accounting, payments, calendar, email, files, video, forms, tax, legal, compliance and domain, read-only by default; generic templates with visible placeholders; Apache-2.0 licence.
