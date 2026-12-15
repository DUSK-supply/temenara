---
name: finance-summaries
description: "Use when the practitioner needs money summaries: the month-end summary, profit so far this tax year, income and expenses by account, open and overdue invoices, adding a month to the Notion Monthly figures, or deciding whether a cost belongs to the practice, a second trade or drawings. Triggers: 'how did November go', 'profit so far', 'who owes me'. Reads the books only and gives no tax advice."
---

# Finance summaries

Requires temenara-starter (install it alongside): this file relies on its `practice-guardrails`, `setup` skills.

QuickBooks Online, through the QuickBooks connector, is the books. Summaries are read from it. Nothing is posted, edited, voided or sent without the practitioner's yes to that exact change. This is not tax or accounting advice.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## Rules behind every figure

- Cash basis; tax year 6 April to 5 April; not VAT-registered.
- If the settings record a second trade, keep it separate in every summary (by its own accounts, class or tracking category).
- Card-payment income is shown gross, with processing fees as an expense, unless the settings record a different decision.
- Decisions on drawings, owner funds and personal costs come from the settings' "Decisions already made". If there is none for an item, ask; never decide a tax treatment.
- Client payments are matched to their invoices, never added as new income. Bank rules only suggest.
- Personal figures never appear in a summary; they live in the practitioner's private tracker.
- Totals by account and counts of invoices. A client code appears only where an action needs one.

## Month summary (/month-summary)

1. company_get_context: confirm the company, books_closed_through and today's date.
2. reports_profit_and_loss, cash basis, for the month, and for the tax year to date. Compare with the previous month if useful.
3. Open and past-due invoices: count and total (transactions_search with status open or overdue, or the Notion Payments "Open invoices" view).
4. Bank feed: how many items are waiting for review (bank_feed_list_transactions), not their details.
5. Cross-check: sessions attended in Notion Sessions for the month against invoice lines (counts only). Flag any difference.
6. Read the latest books health-check report, if the practitioner keeps one (its location is in the settings), and carry its flags.

```text
[Month YYYY] (cash basis)
Therapy: income £x; expenses £y; profit £z.
Second trade (if any): income x; expenses y; profit z.
Tax year to date (therapy): income £x; expenses £y; profit £z.
Invoices: [n] open, £x ([n] past due, £y).
To review: [n] bank items waiting; [n] sessions not yet invoiced.
Notes: …
```

If the month isn't reconciled yet, label the summary "draft: not yet reconciled". The month-end-preparer agent can do the reading and return just this summary.

## Monthly figures in Notion

The Monthly figures table (Finance & book keeping) holds one row per QuickBooks P&L account per month, cash basis. Add a month only after it is closed and the practitioner says yes:

1. Run the P&L for the month (cash). Prepare one row per account with a non-zero amount, following the pattern of the previous month's rows: Entry, Month (first day of the month, or the tax-year start where it falls mid-month), Month label (for example "2026-12 Dec"; add the option if it's missing; no commas), QuickBooks account, QuickBooks account id, Type, Trade, Tax year, Amount (£) as a positive number, Source (the report and the date it was run).
2. Check the rows add up to the P&L totals (income, expenses, net) before showing them.
3. Show the rows and totals. Create them only after the practitioner's yes, and log the addition in the Change Log.

If a figure ever differs, QuickBooks is right: fix the row, never the books.

## Year-end pack (/year-end-pack)

The pack for the tax year, per trade, is described in `references/year-end-pack.md`. The tax-mtd-self-assessment skill maps it to the return.

## Never

Post, edit, delete, void or send in QuickBooks without an approved exact change; pay, refund or move money; open the private tracker; name clients in a summary.

## Suppliers and owner-paid items

Supplier handling, categories, owner-paid charges (journal to Owner funds introduced), payouts and transfers follow section 5 of the client-lifecycle taxonomy reference. Never present a transfer, payout, drawing or personal subscription as an expense.

## Companion tools

month-end-close, intuit-quickbooks:business-health-check (read-only), small-business:tax-prep (structure only; its US content does not apply), uk-accounting:financial-statements (format reference), dataviz (charts in summaries). Agent: month-end-preparer.
