# announcement (group mailing)

| Field | Value |
| --- | --- |
| Name | Announcement |
| Subject | {{{HEADLINE}}} |
| From | `%%PRACTITIONER%% <%%UPDATES%%>`; reply-to `%%CONTACT%%` |
| Preheader | News from the practice. |
| Heading | {{{HEADLINE}}} |
| Footer | Top note: "You're receiving this because you're a client of, or have enquired with, the practice." No bold notice. With Unsubscribe |
| Alignment | Centre |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| HEADLINE | News from the practice |
| BUTTON_TEXT | Visit my website |
| BUTTON_LINK | `%%SITE%%` |
| BODY_1 | "I wanted to share some news about the practice. You can find out more using the button below." |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Standard wording, plain text |

Ask the practitioner to confirm the button link opens correctly. Broadcast rules: see `holiday-closure.md`.

## Layout, top to bottom

Heading, greeting, message slots, then a button (see `_shared.md`) with `{{{BUTTON_TEXT}}}` linking to `{{{BUTTON_LINK}}}`.

## Plain text

```text
{{{HEADLINE}}}

Hello {{{CLIENT_NAME}}},

{{{BODY_TEXT}}}

{{{BUTTON_TEXT}}}: {{{BUTTON_LINK}}}
```

Then the plain-text footer with the announcement top note and Unsubscribe line.
