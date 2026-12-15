---
name: month-end-close
description: This skill should be used to close a month in the practice's books - the month-end checklist, matching client payments to invoices, reconciling the bank, Stripe and GoCardless payouts against QuickBooks, checking open invoices, preparing the Notion Monthly figures rows and handing over to the month summary and MTD. Trigger phrases include "close the month", "month end", "reconcile", "bank reconciliation", "payouts", "unmatched transactions", "is the bank up to date" and "daily bank check".
argument-hint: "[month, e.g. 'November'; default last month]"
---

# Month-end close and reconciliation

Month: $ARGUMENTS (default: the calendar month just ended, UK time)

The basis, registrations and any second trade come from the settings. The accounting system named there is the books. Claude prepares and checks; the practitioner approves every match, categorisation, posting and reconciliation.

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

## The checklist

Work through `references/close-checklist.md` in order. In short:

1. **Bank feed up to date** (`bank_feed_list_connections`, `bank_feed_list_transactions`). List unreviewed lines by count and total.
2. **Client payments** are matched to invoices, never added as new income (`bank_feed_get_match_candidates`). Propose matches; match only on the practitioner's yes.
3. **Card and Direct Debit payouts**: compare Stripe payouts (`stripe_api_read` on payouts and balance transactions, aggregates only) and GoCardless payouts (`get_payout_summary`) with deposits in QuickBooks. Fees go to the fees account.
4. **Expenses** categorised by the settled rules (the practitioner's recorded decisions; anything not covered is asked, never decided). Bank rules suggest only; nothing is auto-added.
5. **Open invoices** and their reminder stage; anything paid but still open.
6. **Reconcile** the bank account for the month (`reconciliation_list_accounts`, `reconciliation_begin`, `reconciliation_review`). Present the difference and the uncleared lines; `reconciliation_finish` only on the practitioner's yes.
7. **Reports**: Profit and Loss for the month and the tax year to date (cash basis), by trade.
8. **Notion Monthly figures**: one row per P&L account for the month, prepared for their approval (finance-summaries skill).
9. **Hand-over**: month summary to the practitioner; if the month ends a quarter, start the MTD check (tax-mtd-self-assessment skill).

## Daily bank payment check

The 05:35 routine suggests matches in an internal email and never matches or posts. When the practitioner asks about it, read its last report and the bank feed, and list what is still unmatched.

## Output

A short close report: unmatched lines (count, total), payout differences, open invoices (count, total), reconciliation difference, P&L headline by trade, and the decisions the practitioner needs to make. Codes only, never names.

## Companion tools

finance:close-management, uk-accounting:close-management, finance:reconciliation, uk-accounting:reconciliation (folded in, adapted for a UK cash-basis sole trader), intuit-quickbooks:business-health-check (read-only), small-business:month-end-prep (structure only). Agents: books-reconciler (read-only matching proposals), month-end-preparer (summary and Monthly figures rows). Settled book-keeping rules: `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/settled-decisions.md`.

## Additional resources

- `references/close-checklist.md`
