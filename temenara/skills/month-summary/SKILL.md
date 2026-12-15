---
name: month-summary
description: "Use when the practitioner wants the month-end money summary from the accounting system (cash basis), by trade: 'month summary', 'how did last month go'. Read-only. Hand over to finance-summaries for wider questions."
argument-hint: "[month, e.g. 'November 2026'; default last month]"
---

# Month summary

Use the finance-summaries skill to prepare the month summary for $ARGUMENTS (default: the last full month).

- Read only from QuickBooks (cash basis): each trade separately, tax year to date, open and past-due invoices in total, bank items waiting (count).
- Label it "draft: not yet reconciled" if the month isn't reconciled, and offer the month-end-close checklist.
- Offer to prepare that month's Notion Monthly figures rows; create them only after the practitioner's yes, and log them in the Change Log.

The month-end-preparer agent can do the reading and return the summary and draft rows.
