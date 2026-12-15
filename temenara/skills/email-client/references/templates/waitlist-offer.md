# waitlist-offer

| Field | Value |
| --- | --- |
| Name | Waiting list space offer |
| Subject | A space has become available |
| From | `%%PRACTITIONER%% <%%CONTACT%%>`; reply-to `%%CONTACT%%` |
| Preheader | I can now offer you an initial consultation. |
| Heading | A space has become available |
| Footer | Top note: CONF. Bold notice: CRISIS. No Unsubscribe |
| Alignment | Centre |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| OFFER_DETAILS | To be confirmed (the offered day, time and frequency, as plain text) |
| RESPOND_BY | Within the next week (a short date from `../blocks.md`) |
| BODY_1 | "I'm pleased to let you know that I can now offer you an initial consultation." |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Standard wording, plain text |

Keep any custom wording free of pressure.

## Layout, top to bottom

1. Heading, greeting, message slots.
2. Details box: "Offered time" (bold) with `{{{OFFER_DETAILS}}}`; "Please reply by" with `{{{RESPOND_BY}}}`.
3. Fixed paragraph (15px): "Please reply to accept, or let me know if this time doesn't suit you. If I haven't heard from you by the date above, I may offer the space to the next person waiting, and you're welcome to stay on the list."

## Plain text

```text
Hello {{{CLIENT_NAME}}},

{{{BODY_TEXT}}}

Offered time: {{{OFFER_DETAILS}}}
Please reply by: {{{RESPOND_BY}}}

Please reply to accept, or let me know if this time doesn't suit you. If I haven't heard from you by the date above, I may offer the space to the next person waiting, and you're welcome to stay on the list.
```

Then the plain-text footer.
