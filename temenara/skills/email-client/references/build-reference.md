# Building the variables (Stage 5)

No script builds the email. Claude builds each variable value by hand from the blocks in `blocks.md`, using the template file in `templates/` for the variable names, fallbacks and wording. Check the live template with `get-template` first: live variables win.

## Steps

1. Open the template file for the chosen alias (index in `templates/README.md`) and list its variables.
2. Take practice details from the settings (`practice-details.md`).
3. Build the message variables (`BODY_1` to `BODY_3`, `BODY_TEXT`) from the approved message. Leave them out to use the standard wording.
4. Build the session box, session text and short date if the template has them. Work out the calendar links and the invite.
5. Add the template's own variables (see the table below).
6. Check every variable: filled, under 2,000 characters, no `%%` token, no `[PLACEHOLDER` marker, no client code, no Zoom host link.
7. Show the filled values in the Stage 6 summary, then run the send gate (`send-gate.md`).

## Per-template variables

| Template | Variables to fill |
| --- | --- |
| Any | `CLIENT_NAME` (the greeting name), `BODY_1..3`, `BODY_TEXT` |
| session-reminder | `SESSION_BOX`, `SESSION_TEXT`, `SESSION_DATE` |
| session-change | Session box for the new time (label "New session time"); `ORIGINAL_DATE` as a short date, for example "Friday 4 December" |
| session-cancellation | `SESSION_DATE` is the cancelled date, as a short date; the box is the next session (label "Our next session"), if any |
| consultation-confirmation | Session box (label such as "Couples therapy · Initial consultation", left-aligned), `SESSION_DATE`, `FEE` (with the currency symbol), `PAY_LINK` (their booking link, exactly as given), `ROOM_TEXT`; message left-aligned |
| consultation-online | Session box (label such as "Couples therapy · Online initial consultation", join link `ZOOM_LINK`, left-aligned), `SESSION_DATE`, `FEE`, `PAY_LINK`, `ZOOM_LINK` (their Zoom link, exactly as given); no `ROOM_TEXT`; invite location is "Online via Zoom: " plus the link; message left-aligned |
| online-session-link | Session box (label "Online session", join link `ZOOM_LINK`, left-aligned), `SESSION_DATE`, `ZOOM_LINK` (the client's registration link, exactly as given), `COUPLE_TIP` and `COUPLE_TIP_TEXT` (empty for an individual); `CLIENT_NAME` greets both partners for a couple; message left-aligned |
| session-resources | `RESOURCE_WORD`, `RESOURCE_1..6`, `DOWNLOAD_ALL` (two or more files), `RESOURCES_TEXT`, optional session box; resources from the connector exactly as returned (`resources-and-bundles.md`) |
| waitlist-offer | `OFFER_DETAILS`, `RESPOND_BY` as plain text |
| payment-reminder | `INVOICE_NUMBER`, `DUE_DATE` (for example "17 December"), `AMOUNT` (with the currency symbol), `PAY_LINK` |
| holiday-closure | `CLOSURE_DATES` (a phrase), `RETURN_DATE` |
| client-message, practice-update, announcement | `HEADLINE`; announcement also `BUTTON_TEXT` and `BUTTON_LINK` |

## Notes

- **Calendar invite:** attach the `.ics` file as `session-invite.ics` with content type `text/calendar` (invite text in `blocks.md`). For session-resources, only when a session date is given.
- **Limits:** each variable is at most 2,000 characters. Up to 6 resources and about 5,500 characters of message. If the message is longer, ask the practitioner to shorten it.
- **Every variable:** fill them all for a real send. Fallbacks are a safety net, not a plan. Keep the template's sender and subject, which already include the date where it helps.
- **A bundle must match.** If a Download all bundle's file count or resource ids differ from the email's resources, create a new one.

## Changing a template

Change a template only on the practitioner's request. Edit the template's file in `templates/` (and `templates/_shared.md` for shared parts), rebuild the HTML from the components there, show the practitioner the result, and update and publish the template in Resend only after their yes. The Resend connector handles the publish; nothing else runs.

## Files

- `blocks.md`: HTML blocks for the variables, date rules, calendar links and invite text.
- `practice-details.md`: where each practice detail comes from.
- `templates/`: one file per template, plus `_shared.md` (shell, components, footer, shared wording).
