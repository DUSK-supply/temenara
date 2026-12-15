# Building blocks for template variables

Resend only does plain substitution and each variable value is limited to 2,000 characters. So every section that varies (message, session box, resource cards, buttons) is a separate variable holding finished HTML. Build each one from the snippets below by replacing the `%%VALUE%%` values, then check its length before sending.

## Rules for every block

- Escape every client-supplied or practitioner-supplied text value for HTML (`&` `<` `>` `"`) before it goes into a snippet. Put URLs in `href` and `src` exactly as given, with `&` written as `&amp;`.
- A value over 2,000 characters fails in Resend. If a block is longer, shorten the text or split the message across `BODY_2` and `BODY_3`. Never truncate a URL.
- If a variable is not needed, send an empty string, not a space.
- Fill every variable for a real send. The template's fallback is a safety net, not a plan.
- Never include a `%%` marker, a `[PLACEHOLDER` marker, a client code or a Zoom host link (`zoom.us/j/`) in a block.

## Dates and times (house style)

- Session line: `4:15pm · Friday 4 December 2026`. Lower-case am or pm, no leading zero, day name, day number, month, year.
- Short date for subjects and ORIGINAL_DATE: `Friday 4 December`.
- Calendar-link and invite times are converted to UTC from the practice time zone, then written as `YYYYMMDDTHHMMSSZ`.
- Bundle expiry: `Fri 4 Dec, 8:30pm`, in the practice time zone.
- Check the session is in the future at send time and outside a practice break (see `config/session-rules.md` and the settings).

## Personal message (BODY_1, BODY_2, BODY_3, BODY_TEXT)

Split the approved message into paragraphs on blank lines. Use one `<p>` per paragraph, with line breaks inside a paragraph as `<br>`. Fill `BODY_1` first. Start the next slot when adding another paragraph would pass 2,000 characters. Three slots hold about 5,500 characters in all; if the message is longer, ask the practitioner to shorten it. Set `BODY_TEXT` to the same paragraphs as plain text, separated by blank lines. Unused slots are empty strings.

Centre-aligned templates:

```html
<p style="margin:0 0 16px 0;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:24px;color:#393A3D;">%%PARAGRAPH%%</p>
```

Left-aligned templates (consultation-confirmation, consultation-online, online-session-link): use the same snippet with `text-align:left`.

## Session box (SESSION_BOX, SESSION_TEXT, SESSION_DATE)

Parts: an optional label line, the time and date row, an optional "where" line or an online Join link, and Add to calendar links. Leave `SESSION_BOX` empty and the box disappears. `align` is `center`, or `left` for left-aligned templates.

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td style="padding-bottom:24px;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border:1px solid #CBE2D2;border-radius:6px;"><tr>
<td align="%%ALIGN%%" style="padding-top:14px;padding-bottom:14px;padding-left:20px;padding-right:20px;">
%%LABEL_P%%<p style="margin:0;text-align:%%ALIGN%%;font-family:Georgia,'Times New Roman',serif;font-size:19px;line-height:26px;color:#0E909A;">%%TIME%% &middot; %%DATE%%</p>
%%WHERE_P%%%%CALENDAR_P%%</td></tr></table></td></tr></table>
```

`%%LABEL_P%%` (omit if no label):

```html
<p style="margin:0 0 4px 0;text-align:%%ALIGN%%;font-family:Arial,Helvetica,sans-serif;font-size:13px;line-height:19px;color:#6B6E73;">%%LABEL%%</p>
```

`%%WHERE_P%%` for a room or address line (omit if none):

```html
<p style="margin:6px 0 0 0;text-align:%%ALIGN%%;font-family:Arial,Helvetica,sans-serif;font-size:13px;line-height:19px;color:#6B6E73;">%%WHERE%%</p>
```

`%%WHERE_P%%` for an online session (use instead of the room line):

```html
<p style="margin:6px 0 0 0;text-align:%%ALIGN%%;font-family:Arial,Helvetica,sans-serif;font-size:13px;line-height:19px;color:#6B6E73;">Online &middot; <a href="%%JOIN_URL%%" target="_blank" style="color:#0E909A;text-decoration:underline;">Join the session online</a></p>
```

`%%CALENDAR_P%%` (omit if no calendar entry):

```html
<p style="margin:8px 0 0 0;text-align:%%ALIGN%%;font-family:Arial,Helvetica,sans-serif;font-size:13px;line-height:19px;color:#6B6E73;">&#128197;&nbsp;Add to calendar: <a href="%%GOOGLE_LINK%%" target="_blank" style="color:#0E909A;text-decoration:underline;">Google Calendar</a> &middot; <a href="%%OUTLOOK_LINK%%" target="_blank" style="color:#0E909A;text-decoration:underline;">Outlook</a> &middot; Apple (open the attached invite)</p>
```

Calendar entry title is "Session with %%PRACTITIONER%%" (discreet: no mention of therapy). Location is the join link for online sessions, otherwise the address. Percent-encode the title and location in the links. Session length defaults to 60 minutes unless the settings say otherwise.

```text
Google: https://calendar.google.com/calendar/render?action=TEMPLATE&text=%%TITLE%%&dates=%%START_UTC%%/%%END_UTC%%&location=%%LOCATION%%
Outlook: https://outlook.live.com/calendar/0/action/compose?rru=addevent&subject=%%TITLE%%&startdt=%%START_ISO_UTC%%&enddt=%%END_ISO_UTC%%&location=%%LOCATION%%
```

`SESSION_TEXT` is the plain-text version: `Label: 4:15pm, Friday 4 December 2026` (use "Session" if no label), then `Join online: %%JOIN_URL%%` or the where line, then `Add to Google Calendar: %%GOOGLE_LINK%%`.

`SESSION_DATE` is the short date used in subjects, for example `Friday 4 December`.

### Calendar invite (.ics attachment)

Attach one invite for Apple Calendar and others, as `session-invite.ics`, content type `text/calendar`, base64 encoded. Use CRLF line endings, escape commas, semicolons and backslashes in text values with a backslash, and use a unique `UID` such as `<initials>-YYYYMMDD-HHMM@%%DOMAIN%%` (initials only, never a name or code).

```text
BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//the practice//Sessions//EN
METHOD:PUBLISH
BEGIN:VEVENT
UID:%%UID%%@%%DOMAIN%%
DTSTAMP:%%NOW_UTC%%
DTSTART:%%START_UTC%%
DTEND:%%END_UTC%%
SUMMARY:Session with %%PRACTITIONER%%
LOCATION:%%LOCATION%%
END:VEVENT
END:VCALENDAR
```

If you cannot produce a correct base64 attachment, skip the invite, keep the Google and Outlook links, and tell the practitioner.

## Resource card (RESOURCE_1 to RESOURCE_6)

One card per resource, maximum six. All values come from the Client Resources connector's `get_resource` result exactly as returned: `title`, `url`, `preview_url` and `format`. If a value is missing, stop and say so; never fill it by hand. Use the `format` text as the note (name and type only).

With a preview image:

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td bgcolor="#EEF5F0" style="background-color:#EEF5F0;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>
<td width="80" valign="middle" style="width:80px;padding-top:14px;padding-bottom:14px;padding-left:14px;"><a href="%%URL%%" target="_blank"><img src="%%PREVIEW_URL%%" width="80" alt="Preview of %%TITLE%%" border="0" style="display:block;width:80px;height:auto;border:0;"></a></td>
<td valign="middle" style="padding-top:14px;padding-bottom:14px;padding-left:16px;padding-right:12px;"><p style="margin:0 0 4px 0;text-align:left;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:22px;font-weight:bold;color:#393A3D;">%%TITLE%%</p><p style="margin:0;text-align:left;font-family:Arial,Helvetica,sans-serif;font-size:13px;line-height:19px;color:#6B6E73;">%%NOTE%%</p></td>
<td align="right" valign="middle" style="padding-top:14px;padding-bottom:14px;padding-right:16px;white-space:nowrap;">%%BUTTON_RIGHT%%</td>
</tr></table></td></tr>
<tr><td style="height:12px;line-height:12px;font-size:12px;">&nbsp;</td></tr></table>
```

Leave out the note paragraph if there is no note. `%%BUTTON_RIGHT%%` is the download button below with `align="right"`.

Download button:

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="%%ALIGN%%"><tr><td align="center" bgcolor="#0E909A" style="background-color:#0E909A;border-radius:22px;"><a href="%%URL%%" target="_blank" style="display:inline-block;padding-top:10px;padding-bottom:10px;padding-left:26px;padding-right:26px;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:18px;color:#FFFFFF;text-decoration:none;">&#8595;&nbsp;Download</a></td></tr></table>
```

Other values: `RESOURCE_WORD` is "resource" for one file and "resources" for several. `RESOURCES_TEXT` is one line per resource, `Title: URL`, separated by blank lines.

## Download all (DOWNLOAD_ALL)

Only when there are two or more resources and a fresh bundle exists for exactly those files. Create the bundle with the Client Resources connector, use `bundle_url` as returned, and show the expiry in the practice time zone. If the bundle's file count or resource ids do not match the email, create a new bundle. Leave `DOWNLOAD_ALL` empty for one resource.

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td align="center" style="padding-top:8px;padding-bottom:4px;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" bgcolor="#FFFFFF" style="background-color:#FFFFFF;border:2px solid #0E909A;border-radius:22px;"><a href="%%BUNDLE_URL%%" target="_blank" style="display:inline-block;padding-top:10px;padding-bottom:10px;padding-left:30px;padding-right:30px;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:18px;font-weight:bold;color:#0E909A;text-decoration:none;">&#8595;&nbsp;Download all %%COUNT%% files (.zip)</a></td></tr></table>
<p style="margin:8px 0 0 0;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:17px;color:#8A8D91;">The Download all link is valid for 24 hours. Valid until %%EXPIRY%%. The individual links above stay available.</p>
</td></tr></table>
```

Append to `RESOURCES_TEXT`: a blank line, then `Download all %%COUNT%% files as one .zip (valid until %%EXPIRY%%): %%BUNDLE_URL%%`, then `The Download all link is valid for 24 hours. The individual links above stay available.`

## Fee line (FEE_LINE, FEE_TEXT)

Only for a template whose variables list it. `FEE_TEXT` is `The fee for this session is %%FEE%%.` with the currency symbol.

```html
<p style="margin:0 0 16px 0;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:24px;color:#393A3D;">The fee for this session is %%FEE%%.</p>
```

## Couple tip (COUPLE_TIP, COUPLE_TIP_TEXT)

Only for `online-session-link`. For an individual, set both to empty strings. For a couple, add one row to the preparation list.

```html
<tr><td width="20" valign="top" style="width:20px;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:23px;color:#0E909A;">&#10003;</td><td valign="top" style="padding-bottom:6px;"><p style="margin:0;text-align:left;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:23px;color:#393A3D;">If you&rsquo;re joining together, choose a spot where you can both be seen and heard. Joining from separate devices in the same room can cause echo.</p></td></tr>
```

`COUPLE_TIP_TEXT` is a line break, `- `, then the same sentence in plain text.

## Plain-text and HTML pairing

Every template has an HTML part and a plain-text part. A variable that appears in both has an HTML value and a plain-text twin (`BODY_1..3` and `BODY_TEXT`, `SESSION_BOX` and `SESSION_TEXT`, `RESOURCE_n` and `RESOURCES_TEXT`, `COUPLE_TIP` and `COUPLE_TIP_TEXT`, `FEE_LINE` and `FEE_TEXT`). Fill both.
