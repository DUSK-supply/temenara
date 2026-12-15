# Building the variables (Stage 5)

## Stage 5. Build the email

Use `scripts/email_builder.py`, adding `sys.path.insert(0, os.path.expandvars("${CLAUDE_PLUGIN_ROOT}/skills/email-client/scripts"))` first.

```python
from email_builder import (build_vars, from_catalogue, session_vars, message_vars,
                           fee_vars, short_date, invite, couple_vars, DEFAULT_LOCATION)

# Any template: their approved message (leave out to use the standard wording)
v = message_vars(approved_message)            # BODY_1..3 + BODY_TEXT
v["CLIENT_NAME"] = greeting_name

# Session box + calendar (reminder, change, cancellation, consultation)
sv, ics_b64 = session_vars("YYYY-MM-DD 16:15", minutes=60,
                           location=DEFAULT_LOCATION,                 # for the calendar entry
                           where="<room line from the settings>",  # line shown in the box
                           join_url=None,                             # online link instead of 'where'
                           label=None,                                # "New session time" / "Our next session"
                           uid="<initials>-YYYYMMDD-HHMM")
v.update(sv)                                  # SESSION_BOX, SESSION_TEXT, SESSION_DATE (subject)
# session-change: v["ORIGINAL_DATE"] = short_date("YYYY-MM-DD")      # "Friday 4 December"
# session-cancellation: SESSION_DATE is the cancelled date, from short_date(...); the box is the next session
# consultation-confirmation (left-aligned layout): FEE (the fee, with the currency symbol), PAY_LINK (their booking link, exactly as given), ROOM_TEXT;
#   session_vars(..., label="Couples therapy · Initial consultation", where="<room line>", align="left")
# online-session-link: ZOOM_LINK (the client's registration link, exactly as given) + couple_vars(is_couple);
#   session_vars(start, 60, "Online via Zoom", label="Online session", join_url=ZOOM_LINK, align="left")
#   message_vars(approved_message, align="left"); CLIENT_NAME greets both partners for a couple
# consultation-online: FEE, PAY_LINK, ZOOM_LINK (their Zoom link, exactly as given); no ROOM_TEXT;
#   session_vars(start, 60, "Online via Zoom", label="Couples therapy · Online initial consultation", join_url=ZOOM_LINK, align="left")
#   invite(start, 60, "Online via Zoom: " + ZOOM_LINK, uid=...)
#   message_vars(approved_message, align="left")
# waitlist-offer: OFFER_DETAILS, RESPOND_BY as plain text
# payment-reminder: INVOICE_NUMBER, DUE_DATE ("17 December"), AMOUNT (with the currency symbol), PAY_LINK
# holiday-closure: CLOSURE_DATES (a phrase), RETURN_DATE
# client-message / practice-update / announcement: HEADLINE (+ BUTTON_TEXT, BUTTON_LINK)

# session-resources
files = [from_catalogue(r) for r in confirmed_get_resource_results]
bundle = create_bundle_result if len(files) >= 2 else None
v = build_vars(files=files, session_start="YYYY-MM-DD 16:15", body=approved_message, bundle=bundle)
v["CLIENT_NAME"] = greeting_name
```

Notes:

- **Calendar invite:** attach `ics_b64` as `session-invite.ics` with `contentType: text/calendar`. For session-resources use `invite(...)`.
- **Errors:** the script stops with a clear message if any section passes Resend's 2,000-character limit. The limits are 6 resources and about 5,500 characters of message. It also stops if a bundle doesn't match the resources.
- **Every variable:** fill them all for a real send. Fallbacks are a safety net, not a plan. Keep the template's sender and subject, which already include the date where it helps.

## Files

- `${CLAUDE_PLUGIN_ROOT}/skills/email-client/scripts/email_builder.py`:
  - `message_vars`: the BODY slots for any template;
  - `session_vars`: the session box, calendar links, invite and subject date;
  - `short_date` and `fee_vars`;
  - `couple_vars`: the joining-together tip for a couple's `online-session-link`;
  - for session-resources: `build_vars`, `from_catalogue` and the Download all `bundle`;
  - a check of every section against Resend's 2,000-character limit.
- `${CLAUDE_PLUGIN_ROOT}/skills/email-client/scripts/templates_generator.py` regenerates all 15 templates (HTML, text, subject and variables with fallbacks) from the shared standard. Use it if a template needs changing: edit, run it, then update and publish that template in Resend after the practitioner approves.

## Practice details

Both scripts read the practice details from environment variables, set from the settings file before running: `PRACTICE_NAME`, `PRACTITIONER_NAME`, `PRACTICE_SITE`, `PRACTICE_ASSETS_URL`, `PRACTICE_LOGO_URL`, `PRACTICE_CONTACT_EMAIL`, `PRACTICE_INVOICE_EMAIL`, `PRACTICE_UPDATES_EMAIL`, `PRACTICE_ADDRESS`, `PRACTICE_MEMBERSHIP`, `PRACTICE_CRISIS_LINE`, `PRACTICE_TIMEZONE`, `PRACTICE_MAP_LINK`, `PRACTICE_DIRECTIONS`, `PRACTICE_PARKING`, `PRACTICE_WAY_IN` and `PRACTICE_CANCELLATION_POLICY`. Anything unset stays a visible `[PLACEHOLDER: ...]`: the generator reports which templates are not ready, and `build_vars` refuses to build an email that still contains one.
