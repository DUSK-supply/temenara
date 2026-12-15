# Template details (Stage 3)

Read when collecting the details for a chosen template. Live templates win: call `get-template` first.

The in-person consultation template's live Resend alias is `in-person-initial-consultation`; the library file and older notes call it `consultation-confirmation`. Use the live alias when sending.

## How every template is built (shared standard)

All client templates follow one standard, written down in `templates/_shared.md` with one file per template in `templates/`. Practice details come from the settings (`practice-details.md`). Each one has:

- an `<h1>` heading;
- a greeting, "Hello {{{CLIENT_NAME}}}," (fallback "there");
- a **personal message area**: `BODY_1`, `BODY_2` and `BODY_3`, plus `BODY_TEXT` for the plain-text version. When they don't give a message, the template's own standard wording shows (that's the BODY_1 fallback). When they do, their approved message **replaces** that standard wording, so it has to cover anything the standard wording said that still matters;
- a short reply line, the aligned footer (confidentiality or "You're receiving this…" line, practice details, a bold notice, copyright and links), and no sign-off;
- a fallback value for every variable.

**Session emails** (`session-reminder`, `session-change`, `session-cancellation`, `consultation-confirmation`, `consultation-online`, `online-session-link`, `session-resources`) also have `SESSION_BOX` and `SESSION_TEXT`. The box shows **time · date** on one row (for example "4:15pm · Friday 4 December"), an optional label, the room or an online Join link, and **Add to calendar** links (Google Calendar and Outlook). An `.ics` invite is attached for Apple and other calendars. The box disappears if it isn't filled.

Live templates always win: call `get-template` before building and use its variables.

## Stage 3. Details for the chosen template

Ask only for the rows that apply. Get session dates and times as day, date and time, then confirm them back in house style, for example "4:15pm · Friday 4 December".

| Template | Ask for | Conditional follow-ups | Fixed wording around their message |
| --- | --- | --- | --- |
| session-resources | Session date and time (optional). Which resources, by name or description, looked up with **Resource lookup** below. Never ask for URLs | Calendar invite (default yes). In person or online? For online, get the join link. Download all is handled by **Download all bundle** below | Heading "Your therapeutic resources" |
| session-reminder | Session date and time; where (room, or online with a link) | Calendar invite (default yes) | None. The standard message mentions the cancellation terms, so keep that idea in a custom message |
| session-change | Original date; new date and time; where | Calendar invite for the new time (default yes). Box label "New session time" | "Our session on <ORIGINAL_DATE> has moved to the new time shown above." The standard message asks them to confirm |
| session-cancellation | Date being cancelled. Is there a next session? If so, its date and time | Who cancelled? The standard message says "You won't be charged", so if the client cancelled, or a charge applies, they **must** give a custom message. Next-session box label "Our next session", with calendar | "I'm writing to let you know that our session on <SESSION_DATE> is cancelled." |
| consultation-confirmation (in person) | Date and time; individual or couple; the fee (from the settings' Fees table); **the booking payment link (always ask: it's specific to that consultation date, for example a booking-system payment link)** | Session label for the box (for example "Couples therapy · Initial consultation"). ROOM_TEXT: the room name from the settings (for example "the main consulting room"). Calendar invite (default yes). For a Zoom consultation, use `consultation-online` instead | A "Confirm your place" card: pay FEE in advance via PAY_LINK, or the time goes to the waiting list if not paid 48 hours before; after the consultation, a therapy agreement to sign, then monthly invoicing on the 1st. Then cards for Finding me (address, what3words, Waze, an optional map button), When you arrive, FAQs and the client portal (PORTAL_PASSWORD, which has the current password as its fallback; only set it if the password changes). There is no sign-off |
| consultation-online (Zoom) | Date and time; individual or couple; the fee; **the booking payment link (always ask)**; **the Zoom meeting link for that session (always ask; never invent one)** | Session label (for example "Couples therapy · Online initial consultation"). Calendar invite (default yes; its location is the Zoom link) | Same "Confirm your place" card as in person. Then a Zoom card with a "Join your session on Zoom" button (ZOOM_LINK), Preparing for your session, a 5-step Setting up Zoom guide, privacy and security tips, FAQs and the client portal. No directions or arrival cards. There is no sign-off |
| online-session-link (Zoom, ongoing clients) | Session date and time; individual or couple; **the client's Zoom registration link (always ask or find it; never the calendar host link, never invented)** | Couple: greet both in CLIENT_NAME ("Kate and James") and use the joining-together tip (see `blocks.md`); individual: leave the tip empty. Box label "Online session" (discreet). Calendar invite (default yes; location is the Zoom link) | Left-aligned. A Zoom card with "Join our session on Zoom" (ZOOM_LINK), the link written out as a fallback and "please keep this link private"; and a card titled "A few moments to prepare" (private space, headphones, notifications off, plus the couple tip). No fee, payment, onboarding, portal or FAQs. The standard message mentions the cancellation terms, so keep that idea in a custom message. No sign-off |
| enquiry-received | Name | Personal message? | None |
| waitlist-added | Name | Personal message? | None |
| waitlist-offer | The offered day, time and frequency (OFFER_DETAILS); the reply-by date (RESPOND_BY) | Keep the wording free of pressure | A details box, then "Please reply to accept… you're welcome to stay on the list." |
| waitlist-checkin | Name | Personal message? | None |
| payment-reminder | The invoice number. Get the amount (with £), due date and pay link from QuickBooks: read the invoice, then pull the "View and pay" link from its PDF | Tone: gentle (default) or firmer. Never mention the client's circumstances | "…the invoice below is now past its due date. If you've already paid, thank you…", plus the details box, pay button and payment icons |
| holiday-closure | Closure dates as a phrase (for example "from Monday 21 December to Friday 1 January") and the return date | Personal message? | Closure sentence, plus a support box (Samaritans, NHS 111, 999) |
| client-message | Headline (it's also the subject) and message | Sign-off is part of their message if they want one | None |
| practice-update | Headline and message | Group mailing only (see Stage 2) | None |
| announcement | Headline, message, button text and button link | Ask them to confirm the link opens correctly | Button |

**Session defaults** (confirm when relevant): sessions last 60 minutes. The location and rooms come from the settings (Where and when). The calendar entry is called "Session with `<practitioner>`" so it stays discreet.

**Client codes (from the session calendar).** Sessions are titled with neutral codes, never names. `&` means a couple (for example `A&B`); `A.B` means an individual. `(RR)` means reduced rate and `IC` means initial consultation. In a couple code, the first initial is the lead partner: the one invoices and emails go to. Use the code only to find the QuickBooks record, then confirm the record and email with the practitioner as usual. Never put the code, or anything clinical, in an email to a client.

**Online clients.** For an ongoing client whose sessions are on Zoom, use `online-session-link` to send the joining link (it can also serve as the reminder). Use `session-reminder` for in-person sessions, and `consultation-online` only for a first (paid) consultation.

**Zoom links.** Online clients join recurring meetings through their **registration link**, which is what goes in client emails (ZOOM_LINK). The link in the Google Calendar event is the practitioner's own host join link: never send it to a client. Each event's location stays "Online (Zoom)" as a fallback for shared calendars. If you can't find the registration link for that client's meeting, ask them; never use the calendar link instead.

**Practice breaks.** Before sending anything that mentions a session date, check the date doesn't fall in a practice break (for example, the Christmas break, resuming on the first Tuesday of January). If it does, tell them.

**Timing:** for a reminder or anything scheduled to go out later, check the session date is still in the future when the email is sent.
