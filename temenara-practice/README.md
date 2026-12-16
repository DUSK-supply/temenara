# Temenara Practice for Claude

The deeper practice-admin work for therapists, counsellors and psychotherapists in private practice: tax preparation, month end, legal sources, compliance audits and routines, kept firmly outside the therapy room.

**Temenara Practice is designed to be used alongside [Temenara Starter](https://github.com/DUSK-supply/temenara/blob/main/temenara-starter/README.md).** Starter holds your practice profile and the safeguards (risk-language stop, send guard, privacy check, contact standards). Practice skills call those by name, so install Starter first and run its setup. Practice then adds the slower, higher-stakes work.

Version 1.0.0. Made by DUSK Solutions. Licence: Apache-2.0.

## What it adds

- **13 skills.** Monthly invoicing drafts, month-end close, finance summaries, contacts audit, Self Assessment and Making Tax Digital preparation, MTD checks, year-end pack, ethics and compliance, renewals and compliance, routines and runbooks, automations, systems health, and website, domain and email checks.
- **11 agents.** Policy drift, waiting-list matching, renewals, capacity, bank reconciliation, compliance audits, month-end preparation, contacts, consistency, website and design. Each is a short shell that fetches its working brief from the Temenara connector on the Practice plan. Without the plan it says so and stops. Agents read and report; none send.

## Install

Install Starter first, then this plugin, from the Claude plugin directory or in Claude Code (see the [official plugin docs](https://docs.claude.com/en/docs/claude-code/plugins)):

```text
/plugin install temenara-starter --marketplace DUSK-supply/temenara
/plugin install temenara-practice --marketplace DUSK-supply/temenara
```

Then run `/temenara-starter:setup` if you have not already.

## Privacy and limits

The plugin stores no client data and uses client codes, never names. It supports your judgement and gives no legal, clinical or tax advice. Nothing is enforced automatically: the safeguards are instructions Claude follows, so check what it drafts before you approve it.

## Support

Email [support@dusk.solutions](mailto:support@dusk.solutions). Please do not include client details. To report a way round a safeguard, see the Starter [SECURITY.md](https://github.com/DUSK-supply/temenara/blob/main/temenara-starter/SECURITY.md).

## Change history

- **1.0.0** (December 2026). First release as a separate plugin, split from the combined Temenara plugin.

## Connectors

See [CONNECTORS.md](CONNECTORS.md). This plugin declares the optional Temenara connector in `.mcp.json`. It stores no client or practice data and sends nothing until you connect it. Install `temenara-starter` first.
