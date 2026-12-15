---
name: month-end-close
description: "Use when closing a month in the books: the month-end checklist, matching client payments to invoices, reconciling bank, Stripe and GoCardless payouts against the accounting system, checking open invoices, and preparing Notion Monthly figures. Triggers: 'close the month', 'reconcile', 'unmatched transactions'. Hands over to finance-summaries and tax-mtd-self-assessment. Does not post journals without approval."
argument-hint: "[month, e.g. 'November'; default last month]"
---

# Month-end close and reconciliation

Requires temenara-starter (install it alongside): this file relies on its `practice-guardrails`, `practice-profile`, `setup` skills.

Month: $ARGUMENTS (default: the calendar month just ended, UK time)

The basis, registrations and any second trade come from the settings. The accounting system named there is the books. Claude prepares and checks; the practitioner approves every match, categorisation, posting and reconciliation.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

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
