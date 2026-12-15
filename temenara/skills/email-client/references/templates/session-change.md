# session-change

| Field | Value |
| --- | --- |
| Name | Session change |
| Subject | A change to our session on {{{ORIGINAL_DATE}}} |
| From | `%%PRACTITIONER%% <%%CONTACT%%>`; reply-to `%%CONTACT%%` |
| Preheader | Our session has moved to a new time. |
| Heading | A change to our session |
| Footer | Top note: CONF. Bold notice: CRISIS. No Unsubscribe |
| Alignment | Centre |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| ORIGINAL_DATE | the date we arranged |
| SESSION_BOX, SESSION_TEXT | empty |
| BODY_1 | Standard wording below |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Standard wording, plain text |

Standard wording (replaced entirely by an approved custom message): "Please reply to confirm this time works for you, or let me know if you'd prefer to arrange another time."

Session box label: "New session time". Calendar invite for the new time, by default.

## Layout, top to bottom

1. Heading.
2. `{{{SESSION_BOX}}}`.
3. Greeting.
4. Fixed line: "Our session on {{{ORIGINAL_DATE}}} has moved to the new time shown above."
5. `{{{BODY_1}}}{{{BODY_2}}}{{{BODY_3}}}`.
6. Reply line: "If you have any questions, just reply to this email."

## Plain text

```text
Hello {{{CLIENT_NAME}}},

{{{SESSION_TEXT}}}

Our session on {{{ORIGINAL_DATE}}} has moved to the new time above.

{{{BODY_TEXT}}}

If you have any questions, just reply to this email.
```

Then the plain-text footer.
