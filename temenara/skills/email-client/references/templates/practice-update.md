# practice-update (group mailing)

| Field | Value |
| --- | --- |
| Name | Practice update |
| Subject | {{{HEADLINE}}} |
| From | `%%PRACTITIONER%% <%%UPDATES%%>`; reply-to `%%CONTACT%%` |
| Preheader | An update from the practice. |
| Heading | {{{HEADLINE}}} |
| Footer | Top note: CLIENT_NOTE. Bold notice: CRISIS. With Unsubscribe |
| Alignment | Centre |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| HEADLINE | An update from the practice |
| BODY_1 | "I wanted to share a short update about the practice. If you have any questions, just reply to this email." |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Standard wording, plain text |

The Unsubscribe link only works in a group mailing. For an individual send, use `client-message` instead. Broadcast rules: see `holiday-closure.md`.

## Layout, top to bottom

Heading, greeting, message slots.

## Plain text

```text
{{{HEADLINE}}}

Hello {{{CLIENT_NAME}}},

{{{BODY_TEXT}}}
```

Then the plain-text footer with the client note, crisis line and Unsubscribe line.
