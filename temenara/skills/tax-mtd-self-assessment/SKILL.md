---
name: tax-mtd-self-assessment
description: This skill should be used for the practitioner's tax admin - for a UK practice, Making Tax Digital for Income Tax quarterly updates and Self Assessment (deadlines, what is due next, preparing figures from the accounting system, which product sent a quarter, payments on account, the final declaration); for any other country, it shows a FLAG and points to the official source. Trigger phrases include "MTD", "quarterly update", "Self Assessment", "tax return", "SA103", "payment on account", "final declaration", "what does HMRC need", "estimated tax", "my taxes" and "tax deadline".
---

# Tax: Making Tax Digital and Self Assessment (UK), FLAG elsewhere

Claude prepares figures, checklists and reminders. The practitioner (or their accountant) submits and pays, always themselves. Never press submit, file, declare or pay in any product. This is not tax advice: check the current rules on the official site, and say when something needs a professional.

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

## First: which country?

Read `country` and `tax_module` in the settings file.

- **`tax_module: uk-mtd-sa` (country UK):** use the rest of this skill.
- **Anything else (US, CA, AU, OTHER, or missing):** show this and stop:

  > FLAG: the plugin has no tax module for [country] yet. Your tax professional and [official source: irs.gov, canada.ca/revenue-agency, ato.gov.au or your country's tax authority] are the place to check. I have not prepared any tax figures or dates.

  The month-end and finance skills still work (income and expenses in totals); only the tax step is flagged. Do not guess rules, rates, forms or deadlines. Tax modules for the US, Canada and Australia are on the roadmap.

## UK: the shape of the year

Self Assessment: an online return by 31 January after the tax year (6 April to 5 April) ends, with any balancing payment and payments on account on the dates gov.uk gives.

Making Tax Digital for Income Tax applies to sole traders and landlords above the qualifying-income threshold, phased in from 6 April 2026 (check the current thresholds on gov.uk). On standard quarters, each update is cumulative from 6 April:

| Update | Period ends | Due |
| --- | --- | --- |
| Q1 | 5 July | 7 August |
| Q2 | 5 October | 7 November |
| Q3 | 5 January | 7 February |
| Q4 | 5 April | 7 May |

Then a final declaration by 31 January after the tax year ends. This table is a guide: confirm any date that matters on gov.uk or with a deadline tool (see `references/hmrc-checks.md`), and say whether MTD applies to this practitioner only after they or their accountant have confirmed it [CONFIRM].

## Where this year stands

Keep the current position (which updates were sent and by which product, any corrections, the return's target date) in the settings file's "Decisions already made" section or the Notion "Tax dates" view, written only with the practitioner's yes. Never keep tax figures in the plugin.

## Preparing a quarterly update (/mtd-check)

1. Confirm the quarter, its period and due date, and which product sent the earlier quarters (the accounting system's MTD history, or ask the practitioner). The same product sends this one: never two products for one quarter.
2. Run the profit and loss report (on the basis in the settings, usually cash) from 6 April to the period end, for each trade separately if there is more than one.
3. Map accounts to HMRC's self-employment categories, using the accounting system's own MTD mapping where it exists, and list any account that isn't mapped.
4. Check the period: bank feed cleared, reconciled, no drawings among expenses, card-payment income and fees both in, any second trade kept separate.
5. Compare with the previous cumulative update and explain the change in plain words.
6. Give the practitioner a one-page summary and the steps to send it themselves. Record the due date and status only with their yes.

## The Self Assessment return

- Work from the practitioner's filing pack and decisions (cash basis or not; which self-employment pages; any second trade). Don't recompute from scratch, and keep figures out of chat summaries beyond what they ask for.
- Before filing: reconciliation to 5 April, open questions answered, the year locked in the accounting system. The practitioner or their accountant files.

## Other tax connectors

UK MTD products such as flonancial and aligned.tax: use them only to read deadlines and obligations, and only if the practitioner has connected their HMRC account there. Never save a draft, prepare a filing or submit in them for a quarter another product is sending. Never submit or declare in any tax connector (practice-guardrails, section 5).

## Checking the rules

Rules and thresholds change. Before relying on a date, threshold or treatment, check gov.uk with WebFetch and cite the page and the date checked. Mark anything unchecked [CONFIRM].

## Companion tools

The uk-legal connector (HMRC manuals), deep-research for rule changes. Agent: month-end-preparer. Country facts: `${CLAUDE_PLUGIN_ROOT}/skills/ethics-and-compliance/references/country-matrix.md`.

## Additional resources

- **`references/hmrc-checks.md`**: the gov.uk pages to check, the deadline tools, and the pre-submission checklist for the practitioner.
