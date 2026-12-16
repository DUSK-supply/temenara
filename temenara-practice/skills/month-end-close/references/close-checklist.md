# Month-end close checklist (UK sole trader, cash basis)

Tick each line in the close report. "Ask" means the practitioner's yes is needed for that exact action.

| # | Step | Tool (QuickBooks unless named) | Who acts |
| --- | --- | --- | --- |
| 1 | Sync and read the bank feed for the month | bank_feed_sync (ask), bank_feed_list_transactions | Claude reads |
| 2 | Count unreviewed lines; total in and out | bank_feed_list_transactions | Claude |
| 3 | Client receipts: find the invoice each pays | bank_feed_get_match_candidates, transactions_search (status open) | Claude proposes |
| 4 | Match receipts to invoices | bank_feed_categorize with a match (ask) | The practitioner approves |
| 5 | Stripe: payouts and fees for the month | Stripe stripe_api_read (payouts, balance transactions) | Claude reads |
| 6 | GoCardless: payouts and fees (unused while there are no mandates) | GoCardless get_payout_summary | Claude reads |
| 7 | Payout deposits agree with Stripe and GoCardless, fees booked | transactions_search, reports_run | Claude proposes |
| 8 | Expenses categorised by settled rules; owner items to drawings | bank_feed_categorize (ask) | The practitioner approves |
| 9 | Personal-card business charges by journal to Owner funds introduced | transactions_create JournalEntry (ask) | The practitioner approves |
| 10 | Open invoices: list, reminder stage, anything already paid | transactions_search status open | Claude |
| 11 | Bank reconciliation for the month end | reconciliation_begin, reconciliation_review (ask) | Claude prepares |
| 12 | Finish reconciliation when the difference is zero | reconciliation_finish (ask) | The practitioner approves |
| 13 | P&L month and year to date, by trade | reports_profit_and_loss (cash) | Claude |
| 14 | Notion Monthly figures rows for the month | Notion create rows (remind) | The practitioner approves |
| 15 | Notion Payments mirror updated (Paid, Overdue) | Notion update (remind) | The practitioner approves |
| 16 | Quarter end? Start the cumulative MTD check | tax-mtd-self-assessment skill | Claude prepares |
| 17 | Change Log row for the close | Notion | Claude, on the practitioner's yes |

Never: pay, refund or move money; delete or void without the practitioner's yes; close the books in QuickBooks (company_close_books) unless they ask; submit anything to a tax authority.

Settled rules to remember: client bank payments are matched to invoices, never added as new income; everything else follows the practitioner's recorded decisions in the settings.
