# waitlist-checkin

| Field | Value |
| --- | --- |
| Name | Waiting list check-in |
| Subject | Are you still hoping for a space? |
| From | `%%PRACTITIONER%% <%%CONTACT%%>`; reply-to `%%CONTACT%%` |
| Preheader | Checking in about your place on my waiting list. |
| Heading | Checking in |
| Footer | Top note: CONF. Bold notice: CRISIS. No Unsubscribe |
| Alignment | Centre |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| BODY_1 | Standard wording below, two paragraphs |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Standard wording, plain text |

Standard wording (replaced entirely by an approved custom message):

1. "You've been on my waiting list for a while, and I wanted to check whether you'd still like a space with me."
2. "Please reply to let me know if you'd like to stay on the list, and whether your preferred days and times have changed. If you no longer need a space, that's absolutely fine; just let me know and I'll remove your details."

## Layout, top to bottom

Heading, greeting, message slots. No reply line.

## Plain text

```text
Hello {{{CLIENT_NAME}}},

{{{BODY_TEXT}}}
```

Then the plain-text footer.
