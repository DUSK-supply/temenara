# Systems checks

| Id | Check | Call | PASS when | Owner if FLAG |
| --- | --- | --- | --- | --- |
| R1 | Session sync | list_triggers (with all_in_account if it isn't listed): "the Notion teamspace daily session sync" | last_run SUCCEEDED within the last 26 hours | Claude with approval, or the practitioner's administrator |
| R2 | Bank payment check | "Daily bank payment check" | SUCCEEDED within 26 hours | The practitioner's administrator |
| R3 | Zoom reminders | "Zoom session reminders (evening before)" | SUCCEEDED within 26 hours (none expected in a break) | The practitioner's administrator |
| R4 | Payment reminders | "Monthly payment reminders" | The latest of the 16th, 21st or 28th SUCCEEDED | The practitioner's administrator |
| R5 | Invoice drafts | "Monthly invoice drafts" | The 1st SUCCEEDED | The practitioner's administrator |
| R6 | QuickBooks health check | "Monthly QuickBooks health check (read-only)" | The 3rd SUCCEEDED and the month's report exists | The practitioner's administrator |
| N1 | Sessions needing a check | Sessions "Needs checking" view, view mode | Count reported; FLAG if any are more than 2 days old | The practitioner |
| N2 | Sync freshness | Sessions "Daily sync window" view against tomorrow's calendar | Every client session tomorrow has a row | Claude with approval |
| C1 | The session calendar | list_calendars | A calendar named the session calendar exists | The practitioner's administrator |
| Q1 | QuickBooks connection | company_get_context | Company "The practice"; note books_closed_through | The practitioner's administrator |
| Q2 | Bank feed | bank_feed_list_connections | Connected; synced within 3 days | The practitioner's administrator |
| Q3 | Items to review | bank_feed_list_transactions | Count only; FLAG if more than 20 or any older than 14 days | The practitioner |
| Q4 | Undeposited Funds | accounts_search for "Undeposited" | Balance £0.00 | The practitioner |
| Q5 | Health-check report | The latest health-check report under the storage_root in the settings | Exists after the 3rd | The practitioner's administrator |
| E1 | Sending domain | Resend list-domains | Verified | The practitioner's administrator |
| E2 | Templates | Resend list-templates | All expected aliases published (below) | The practitioner |
| E3 | Deliverability | Resend list-emails (last 7 days, status only) and list-suppressions | No bounces or complaints; suppressions unchanged | The practitioner |
| S1 | Stripe | stripe_api_read (balance or payouts) | Reachable; note the latest payout date | The practitioner's administrator |
| G1 | GoCardless | get_mandate_summary | 0 active mandates | The practitioner's administrator |
| T1 | Tally | list_forms | Count reported (0 until Forms A and B exist) | none |
| Z1 | Zoom | search_meetings (ask the practitioner first) | Recurring meetings exist for online clients | The practitioner |
| W1 | Website | WebFetch the home page of the website in the settings | Loads with the practice name | The practitioner's administrator |
| W2 | Email DNS | Cloudflare search, then a read-only call (ask the practitioner first) | SPF, DKIM and DMARC records exist for the sending domain | The practitioner's administrator |
| X1 | Older connector | Whether tools named `mcp__…Intuit_QuickBooks__…` are available | Not present | The practitioner's administrator |
| P1 | Plugin settings | Whether `.claude/temenara.local.md` exists with `setup_complete: true` | Present | The practitioner's administrator |

A SUCCEEDED last_run means the run started and finished its session. It doesn't prove every step worked: when something looks off, open that run's report or thread.

## Expected email templates (if the practice uses Resend)

contact@: session-reminder, online-session-link, session-change, session-cancellation, session-resources, in-person-initial-consultation, consultation-online, enquiry-received, waitlist-added, waitlist-offer, waitlist-checkin.
invoices@: monthly-invoice, payment-reminder, payment-past-due, payment-final-reminder.
updates@: client-message, practice-update, holiday-closure, announcement.

That is 19 templates. A new one is fine; a missing or unpublished one is a FLAG.

## Contacts

- Run /contacts-audit: counts of Active Notion clients and active QuickBooks customers agree, no past client is active, payment terms and method agree between Notion and QuickBooks. Language and custom fields are listed as not verifiable.
