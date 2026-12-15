---
name: renewals
description: "Use when listing renewals and compliance dates that are overdue or coming up, in a window of days (default 90). Read-only. Hand over to renewals-compliance for what to do about them."
argument-hint: "[window in days, optional; default 90]"
---

# Renewals and compliance sweep

Use the renewals-compliance skill's "What's due" steps with a window of $ARGUMENTS days (default 90).

- Overdue first, then due within 30 days, then within the window, then anything past its "Remind from" date.
- Show what's missing ([CONFIRM], evidence, verification) and any Credential/Renewals date mismatch.
- Include open data-rights requests or incidents with their respond-by dates.
- Suggest next steps. Never mark anything complete or change a date without the practitioner's yes.

The renewals-watcher agent can run this sweep in one pass.
