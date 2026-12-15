# Shared template standard

Every client template follows this standard. Live Resend templates hold the finished HTML; use these files when a template must be rebuilt, changed or checked. Practice tokens (`%%PRACTICE%%` and others) are in `../practice-details.md`. Variable blocks are in `../blocks.md`.

Colours: ink `#393A3D`, teal `#0E909A`, sage `#CBE2D2`, mist `#EEF5F0`, background `#F4F7F5`, muted `#6B6E73`, faint `#8A8D91`. Fonts: Arial for text, Georgia for headings and the session time.

Every template has: an `<h1>` heading, the greeting `Hello {{{CLIENT_NAME}}},` (fallback "there"), a personal message area (`BODY_1`, `BODY_2`, `BODY_3`, plus `BODY_TEXT` for plain text), a short reply line, the footer, no sign-off, `lang="en" dir="ltr"`, a hidden preheader, alt text on every image, and a fallback for every variable.

## Common text

- Confidentiality line (CONF): "This message is confidential and intended only for the person it is addressed to."
- Client note (CLIENT_NOTE): "You're receiving this because you're a client of the practice."
- Crisis line (CRISIS): "If you need urgent support, please call %%CRISIS_LINE%%. This inbox isn't monitored for emergencies."
- Reply line, standard: "If you have any questions, just reply to this email."

## Page shell

```html
<!DOCTYPE html>
<html lang="en" dir="ltr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><meta http-equiv="X-UA-Compatible" content="IE=edge"><title>%%TEMPLATE_NAME%%</title></head>
<body style="margin:0;padding:0;background-color:#F4F7F5;">
<div lang="en" dir="ltr" style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#F4F7F5;">%%PREHEADER%%</div>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" lang="en" dir="ltr" width="100%" bgcolor="#F4F7F5" style="background-color:#F4F7F5;"><tr><td align="center" style="padding-top:32px;padding-bottom:32px;padding-left:12px;padding-right:12px;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="600" bgcolor="#FFFFFF" style="width:100%;max-width:600px;background-color:#FFFFFF;">
<tr><td bgcolor="#CBE2D2" style="background-color:#CBE2D2;height:6px;line-height:6px;font-size:6px;">&nbsp;</td></tr>
<tr><td align="center" style="padding-top:36px;padding-bottom:28px;padding-left:40px;padding-right:40px;"><a href="%%SITE%%" target="_blank" style="text-decoration:none;"><img src="%%LOGO%%" width="240" alt="%%PRACTICE%%" border="0" style="display:block;width:240px;max-width:240px;height:auto;border:0;outline:none;text-decoration:none;font-family:Georgia,'Times New Roman',serif;font-size:24px;line-height:30px;letter-spacing:4px;color:#393A3D;"></a></td></tr>
%%BODY_ROWS%%
%%FOOTER_ROWS%%
</table></td></tr></table></body></html>
```

## Components

Heading (centre; for left-aligned templates use `text-align:left`):

```html
<h1 style="margin:0 0 20px 0;text-align:center;font-family:Georgia,'Times New Roman',serif;font-size:24px;line-height:32px;font-weight:normal;color:#393A3D;">%%HEADING%%</h1>
```

Body row (wraps heading, session box, greeting, fixed text and message slots):

```html
<tr><td align="center" style="padding-top:0px;padding-bottom:0px;padding-left:40px;padding-right:40px;">%%CONTENT%%</td></tr>
```

Paragraph (the same style as the message slots; fixed wording uses it too):

```html
<p style="margin:0 0 16px 0;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:24px;color:#393A3D;">%%TEXT%%</p>
```

Reply line (14px, muted): a paragraph row with `font-size:14px;line-height:21px;color:#6B6E73;margin:0`.

Details box (label and value rows on a mist background; bold the value where the template says so):

```html
<tr><td style="padding-left:40px;padding-right:40px;padding-bottom:16px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" bgcolor="#EEF5F0" style="background-color:#EEF5F0;"><tr><td style="padding-top:16px;padding-bottom:16px;padding-left:20px;padding-right:20px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">
<tr><td valign="top" style="padding-top:3px;padding-bottom:3px;padding-right:12px;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:22px;color:#6B6E73;">%%LABEL%%</td><td align="right" valign="top" style="padding-top:3px;padding-bottom:3px;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:22px;color:#393A3D;">%%VALUE%%</td></tr>
</table></td></tr></table></td></tr>
```

Information box (a centred 14px paragraph on mist):

```html
<tr><td style="padding-left:40px;padding-right:40px;padding-bottom:16px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" bgcolor="#EEF5F0" style="background-color:#EEF5F0;"><tr><td align="center" style="padding-top:16px;padding-bottom:16px;padding-left:20px;padding-right:20px;"><p style="margin:0;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:21px;color:#393A3D;">%%TEXT%%</p></td></tr></table></td></tr>
```

Button (teal pill):

```html
<tr><td align="center" style="padding-top:8px;padding-bottom:12px;padding-left:40px;padding-right:40px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" bgcolor="#0E909A" style="background-color:#0E909A;border-radius:22px;"><a href="%%HREF%%" target="_blank" style="display:inline-block;padding-top:12px;padding-bottom:12px;padding-left:30px;padding-right:30px;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:18px;color:#FFFFFF;text-decoration:none;">%%TEXT%%</a></td></tr></table></td></tr>
```

Payment icons (payment-reminder only; images from `%%ASSETS%%/payments/`: `visa-icon.png` 14px high, `mastercard-icon-logo.png` 24px, `bank-transfer-icon.png` 24px; alt text "Visa", "Mastercard", "Bank transfer").

Footer (top note, practice details, optional bold notice, copyright and links). `%%TOP_NOTE%%` and `%%BOLD_NOTE%%` come from each template. Include the Unsubscribe link only where the template says so.

```html
<tr><td style="padding-top:8px;padding-bottom:24px;"></td></tr>
<tr><td align="center" bgcolor="#F4F7F5" style="background-color:#F4F7F5;padding-top:20px;padding-bottom:24px;padding-left:40px;padding-right:40px;border-top:1px solid #CBE2D2;">
<p style="margin:0 0 10px 0;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:11px;line-height:16px;color:#8A8D91;">%%TOP_NOTE%%</p>
<p style="margin:0 0 8px 0;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:18px;color:#6B6E73;">%%PRACTICE%% &middot; %%MEMBERSHIP%%<br>%%ADDRESS%%<br><a href="mailto:%%CONTACT%%" style="color:#0E909A;text-decoration:none;">%%CONTACT%%</a> &middot; <a href="%%SITE%%" style="color:#0E909A;text-decoration:none;">%%DOMAIN%%</a></p>
<p style="margin:0 0 8px 0;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:18px;color:#393A3D;font-weight:bold;">%%BOLD_NOTE%%</p>
<p style="margin:0;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:11px;line-height:16px;color:#8A8D91;">&copy; %%YEAR%% %%PRACTICE%%. All rights reserved.<br><a href="%%SITE%%/privacy-policy/" style="color:#0E909A;text-decoration:none;">Privacy policy</a> &middot; <a href="%%SITE%%/terms-of-service/" style="color:#0E909A;text-decoration:none;">Terms</a> &middot; <a href="{{{RESEND_UNSUBSCRIBE_URL}}}" style="color:#0E909A;text-decoration:none;">Unsubscribe</a></p>
</td></tr>
```

Leave out the bold paragraph when the template has no bold notice. Leave out `&middot; Unsubscribe` unless the template says Unsubscribe.

Plain-text footer, after the body:

```text
---
%%TOP_NOTE%%

%%PRACTICE%% · %%MEMBERSHIP%%
%%ADDRESS%%
%%CONTACT%% · %%SITE%%

%%BOLD_NOTE%%

© %%YEAR%% %%PRACTICE%%. All rights reserved.
Unsubscribe: {{{RESEND_UNSUBSCRIBE_URL}}}
```

## Card layout (consultation-confirmation, consultation-online, online-session-link)

These three are left-aligned and built from cards. Eyebrow (11px, uppercase, teal, bold), card heading (Georgia 21px), card paragraph (15px, left) and card wrapper:

```html
<p style="margin:0 0 6px 0;text-align:left;font-family:Arial,Helvetica,sans-serif;font-size:11px;line-height:16px;letter-spacing:1.5px;text-transform:uppercase;font-weight:bold;color:#0E909A;">%%EYEBROW%%</p>
<h2 style="margin:0 0 12px 0;text-align:left;font-family:Georgia,'Times New Roman',serif;font-size:21px;line-height:28px;font-weight:normal;color:#393A3D;">%%HEADING%%</h2>
<p style="margin:0 0 12px 0;text-align:left;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:23px;color:#393A3D;">%%TEXT%%</p>
<tr><td style="padding-top:0px;padding-bottom:16px;padding-left:32px;padding-right:32px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" bgcolor="%%BG%%" style="background-color:%%BG%%;border:1px solid %%BORDER%%;border-radius:14px;"><tr><td style="padding:24px;">%%CARD_CONTENT%%</td></tr></table></td></tr>
```

Card colours: white card with sage border by default; mist background with a teal border for the primary card (confirm and pay, or Join); mist with a mist border for informational cards (Finding me, Zoom setup, client portal). An item is a bold label, a line break and text, 15px, 14px below (none after the last).

Large button (primary action, left):

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="left"><tr><td align="center" bgcolor="#0E909A" style="background-color:#0E909A;border-radius:26px;"><a href="%%HREF%%" target="_blank" style="display:inline-block;padding-top:15px;padding-bottom:15px;padding-left:36px;padding-right:36px;font-family:Arial,Helvetica,sans-serif;font-size:17px;line-height:20px;font-weight:bold;color:#FFFFFF;text-decoration:none;">%%TEXT%%</a></td></tr></table>
```

Outline button (secondary; `align` left or right):

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="%%ALIGN%%"><tr><td align="center" bgcolor="#FFFFFF" style="background-color:#FFFFFF;border:2px solid #0E909A;border-radius:22px;"><a href="%%HREF%%" target="_blank" style="display:inline-block;padding-top:9px;padding-bottom:9px;padding-left:22px;padding-right:22px;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:18px;font-weight:bold;color:#0E909A;text-decoration:none;">%%TEXT%%</a></td></tr></table>
```

Tick list row (preparation and privacy lists): a 20px teal tick `&#10003;` cell, then a 15px paragraph.

Numbered step row (Zoom setup): a 26px teal circle holding the step number (white, bold, 13px), then a bold step title, a line break and the step text.

Zoom logo: `<img src="%%ASSETS%%/zoom-logo.png" height="28" alt="Zoom">`, 28px high, above the Join card heading.

Consultation templates also add a small-screen style block in the head: `@media only screen and (max-width:480px){.nav-ic{height:44px !important;max-width:120px !important;}}`.

## Shared consultation wording

Used by `consultation-confirmation` and `consultation-online`.

- PAY_TXT: "To confirm your initial consultation, please pay the session fee of {{{FEE}}} in advance." (plain text: same.)
- NEXT_TXT: "If we agree to continue after the initial consultation, I'll send you a therapy agreement to review and sign. It explains how and when ongoing sessions are invoiced."
- Default message (fallback for BODY_1, left-aligned paragraphs):
  1. "I'm glad we've found a date, and I'm looking forward to meeting you."
  2. "This first session is a chance for us to get a sense of what meeting and thinking together might feel like. There's an openness between us to decide whether continuing after that is the right next step."
- Client portal card (mist): "Full details about working together, including initial consultations on Zoom, are in the client portal." (online version: "Full details about working together are in the client portal.") Then "Password: {{{PORTAL_PASSWORD}}}" and an outline button "Open the portal" to `%%SITE%%/client-portal`. Plain text: the portal URL and "Password: {{{PORTAL_PASSWORD}}}".
- Closing line (muted, 14px): "If you need to change the time, or have any questions, just reply to this email."

FAQ cards ("Good to know", heading "Questions you may have"), each an item with the question in bold:

1. "How do I cancel or rearrange a session?" "Please reply to your session reminder, or contact me directly, as early as you can. %%CANCELLATION_POLICY%%"
2. "What is your confidentiality policy?" "Everything you share in therapy is treated as strictly confidential, in line with my professional body's ethical framework. There are rare exceptions, such as a risk of serious harm to yourself or others, or where the law requires it. We'll talk through any limits to confidentiality at the start."
3. "What happens if I arrive late?" "Your session will still finish at the scheduled time, so that it's fair to everyone, and the full session fee applies."

Confirm your place card (primary, mist with teal border): eyebrow "Action needed", heading "Confirm your place", PAY_TXT, a large button "Pay {{{FEE}}} and confirm" linking to `{{{PAY_LINK}}}`, then a white inner box: "**After your consultation**" and NEXT_TXT. Plain text: "CONFIRM YOUR PLACE", PAY_TXT, "Pay {{{FEE}}} and confirm: {{{PAY_LINK}}}", "After your consultation: " and NEXT_TXT.
