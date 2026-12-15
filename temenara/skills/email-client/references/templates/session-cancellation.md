# session-cancellation

| Field | Value |
| --- | --- |
| Name | Session cancellation |
| Subject | Our session on {{{SESSION_DATE}}} is cancelled |
| From | `%%PRACTITIONER%% <%%CONTACT%%>`; reply-to `%%CONTACT%%` |
| Preheader | An update about our session. |
| Heading | Session cancelled |
| Footer | Top note: CONF. Bold notice: CRISIS. No Unsubscribe |
| Alignment | Centre |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| SESSION_DATE | the date we arranged (the cancelled date) |
| SESSION_BOX, SESSION_TEXT | empty (the next session, if there is one) |
| BODY_1 | Standard wording below, two paragraphs |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Standard wording, plain text |

Standard wording (replaced entirely by an approved custom message):

1. "I'm sorry for any disruption this causes. You won't be charged for this session."
2. "If you'd find it helpful to meet before our next session, just reply and I'll do my best to offer another time."

The standard wording says "You won't be charged". If the client cancelled, or any charge applies, the practitioner must give a custom message. Ask who cancelled before using the standard wording.

Next-session box label: "Our next session", with a calendar link.

## Layout, top to bottom

1. Heading.
2. Greeting.
3. Fixed line: "I'm writing to let you know that our session on {{{SESSION_DATE}}} is cancelled."
4. `{{{BODY_1}}}{{{BODY_2}}}{{{BODY_3}}}`.
5. `{{{SESSION_BOX}}}` (the box comes after the message in this template).
6. Reply line: "If you have any questions, just reply to this email."

## Plain text

```text
Hello {{{CLIENT_NAME}}},

I'm writing to let you know that our session on {{{SESSION_DATE}}} is cancelled.

{{{BODY_TEXT}}}

{{{SESSION_TEXT}}}

If you have any questions, just reply to this email.
```

Then the plain-text footer.
