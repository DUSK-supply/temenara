# waitlist-added

| Field | Value |
| --- | --- |
| Name | Added to waiting list |
| Subject | You're on my waiting list |
| From | `%%PRACTITIONER%% <%%CONTACT%%>`; reply-to `%%CONTACT%%` |
| Preheader | Thank you for your patience. |
| Heading | You're on my waiting list |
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

1. "Thank you for your patience. I've added you to my waiting list, and I'll be in touch as soon as a space becomes available on the days and times you shared with me."
2. "If your availability changes, or you no longer need a space, just reply and let me know. I'll only keep your details while you're on the list."

## Layout, top to bottom

Heading, greeting, message slots. No reply line.

## Plain text

```text
Hello {{{CLIENT_NAME}}},

{{{BODY_TEXT}}}
```

Then the plain-text footer.
