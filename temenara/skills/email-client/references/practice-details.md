# Practice details used in templates

Templates use practice details instead of hard-coded values. Take every value from the practitioner's settings file (`.claude/temenara.local.md`, see the practice-profile skill). If a detail is not recorded, ask once, use it for this email, and offer to save it to the settings. Never guess and never use another practice's details.

| Token | Meaning | Where it comes from |
| --- | --- | --- |
| `%%PRACTICE%%` | Practice name | `practice_name` |
| `%%PRACTITIONER%%` | Name used as the sender name and in the calendar entry title | `practitioner_name` |
| `%%SITE%%` | Website with https, no trailing slash | `website` |
| `%%DOMAIN%%` | Site host without `www.` | derived from `%%SITE%%` |
| `%%ASSETS%%` | Folder on the website that holds the logo and payment icons | ask once; default `%%SITE%%/assets` |
| `%%LOGO%%` | Logo image URL | ask once; default `%%ASSETS%%/logo.png` |
| `%%CONTACT%%` | Contact address, also the reply-to | settings; default `contact@%%DOMAIN%%` |
| `%%INVOICES%%` | Sender for payment reminders | settings; default `invoices@%%DOMAIN%%` |
| `%%UPDATES%%` | Sender for one-off notes and group mailings | settings; default `updates@%%DOMAIN%%` |
| `%%ADDRESS%%` | Practice address, also the default calendar location | settings, Where and when |
| `%%MEMBERSHIP%%` | Professional body line for the footer | `ethics_bodies` and settings |
| `%%CRISIS_LINE%%` | Urgent support line for the footer | by country. UK default: "999, NHS 111 or the Samaritans on 116 123". Set per country at setup (for example 988 in the US and Canada, Lifeline 13 11 14 in Australia) |
| `%%TIMEZONE%%` | Practice time zone | settings; UK default Europe/London |
| `%%MAP_LINK%%` | Optional map link for the in-person consultation | settings; leave the map button out if none |
| `%%DIRECTIONS%%` | One or two sentences on finding the practice | ask |
| `%%PARKING%%` | Parking line | ask |
| `%%WAY_IN%%` | The way in, after "We'll meet in ROOM_TEXT." | ask |
| `%%CANCELLATION_POLICY%%` | One or two plain sentences | settings, Fees and billing |
| `%%YEAR%%` | Current year, for the copyright line | today's date |

Sender format: `%%PRACTITIONER%% <address>`. Reply-to is always `%%CONTACT%%`.

If any token above is still unknown when you reach the send gate, the email is not ready. Say which one and ask. Never send text that still contains a `%%` token or a `[PLACEHOLDER` marker.

Live Resend templates already hold these details. Use this file when a template has to be rebuilt or when you fill a broadcast yourself.
