# Template library

One Markdown file per client email template. Each holds the subject, sender, heading, every variable with its fallback, the standard wording, the layout and the plain-text version. Shared parts are in `_shared.md`. Practice details are tokens like `%%PRACTICE%%`, filled from the settings (`../practice-details.md`).

| Alias (live Resend) | File | Sender |
| --- | --- | --- |
| session-resources | session-resources.md | contact |
| session-reminder | session-reminder.md | contact |
| online-session-link | online-session-link.md | contact |
| session-change | session-change.md | contact |
| session-cancellation | session-cancellation.md | contact |
| in-person-initial-consultation | consultation-confirmation.md | contact |
| consultation-online | consultation-online.md | contact |
| enquiry-received | enquiry-received.md | contact |
| waitlist-added | waitlist-added.md | contact |
| waitlist-offer | waitlist-offer.md | contact |
| waitlist-checkin | waitlist-checkin.md | contact |
| payment-reminder | payment-reminder.md | invoices |
| client-message | client-message.md | updates |
| practice-update | practice-update.md | updates |
| holiday-closure | holiday-closure.md | updates |
| announcement | announcement.md | updates |

Live templates in Resend win. Use these files to check variables, to fill a broadcast, or to rebuild a template when the practitioner asks.

## Default fallbacks

A key a template does not list falls back to: `BODY_2`, `BODY_3`, `SESSION_BOX`, `SESSION_TEXT` empty; `BODY_TEXT` the template's standard wording in plain text. `CLIENT_NAME` is "there".
