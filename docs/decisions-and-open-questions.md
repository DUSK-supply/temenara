# Decisions, roadmap and open questions

For version 1.0.0.

## Design decisions

| Decision | Why | Where |
| --- | --- | --- |
| Practice facts live in the practitioner's settings file, not in the plugin | One plugin serves many practices; nothing personal ships | `skills/practice-setup`, `hooks/scripts/common.py` |
| Until setup is finished, the guard pauses practice actions | A half-configured plugin could act on wrong facts | `hooks/scripts/guard.py` (setup gate) |
| Every connector is read-only by default; writes ask | Least privilege; the practitioner stays in control | `config/tool-policy.json`, `config/connector-routing.json` |
| Standing approvals ship disabled | Each practice decides what may run unattended | `config/settings.json` |
| Settings may only choose `ask` or `remind` for a safeguard | Nothing a user writes can turn a refusal into an allow | `hooks/scripts/common.py` |
| Tax preparation is UK-only; other countries get a FLAG | Wrong tax guidance is worse than none | `skills/tax-mtd-self-assessment` |
| Client codes, never names (IND-001, CPL-001-A/B by default) | Data minimisation under UK and EU GDPR, HIPAA and similar laws | Guard, prompt check, every skill |
| Templates use visible [PLACEHOLDER] values until setup fills them | Nothing half-finished reaches a client | `skills/email-client/scripts` |

## Roadmap

1. Tax modules for the United States (quarterly estimated tax, Schedule C preparation), Canada (instalments, T2125) and Australia (BAS if GST-registered, PAYG instalments). Each needs review by a tax professional in that country before release.
2. Wider country coverage for ethics and data protection beyond the four launch countries.
3. More practice-management connectors as they reach the directory (for example SimplePractice, Jane, WriteUpp, Cliniko, Power Diary), read-only for scheduling and billing; clinical notes stay refused.
4. Automated description-trigger evals in CI for every skill.

## Open questions

- The plugin name is made only of generic words, so the directory may place it on a policy hold for review. A more distinctive name may be needed. [CONFIRM with the directory]
- Several vendor connectors are not yet in the directory (FreeAgent, Sage, Tally, Resend, Typeform, Stripe, Cloudflare). They are marked [CONFIRM availability at setup].
- US state, Canadian provincial and Australian state health-records rules vary. The country matrix flags them for the practitioner to confirm.
