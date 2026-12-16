---
name: mtd-check
description: "Use when preparing and checking the next UK Making Tax Digital quarterly update (cumulative) from the accounting system. Outside the UK it shows a FLAG and points to the official source. Does not submit anything and gives no tax advice; hand over to tax-mtd-self-assessment."
argument-hint: "[quarter, e.g. 'Q3'; default the next one due]"
---

# MTD check

Use the tax-mtd-self-assessment skill's quarterly update steps for $ARGUMENTS (default: the next update due). If the settings' `tax_module` is not `uk-mtd-sa`, show that skill's FLAG and stop.

1. Confirm the period, the due date and which product sent the earlier quarters; the same product sends this one.
2. Prepare cumulative figures per trade from the accounting system's profit and loss report, map them to HMRC categories, run the checks and compare with the previous update.
3. Give the practitioner a one-page summary and the steps to send it themselves. Never submit, declare or pay, in any product.
