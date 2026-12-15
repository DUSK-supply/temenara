# session-reminder

| Field | Value |
| --- | --- |
| Name | Session reminder |
| Subject | Reminder: our session on {{{SESSION_DATE}}} |
| From | `%%PRACTITIONER%% <%%CONTACT%%>`; reply-to `%%CONTACT%%` |
| Preheader | A reminder of our next session. |
| Heading | Session reminder |
| Footer | Top note: CONF. Bold notice: CRISIS. No Unsubscribe |
| Alignment | Centre |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| SESSION_DATE | the date we arranged |
| SESSION_BOX, SESSION_TEXT | empty |
| BODY_1 | Standard wording below, two paragraphs |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Standard wording, plain text |

Standard wording (replaced entirely by an approved custom message; it mentions the cancellation terms, so keep that idea in a custom message):

1. "Just a gentle reminder of our next session, with the details above."
2. "If you're no longer able to attend, please let me know as soon as you can. Cancellations are handled as set out in our therapy agreement."

## Layout, top to bottom

1. Heading.
2. `{{{SESSION_BOX}}}`.
3. Greeting.
4. `{{{BODY_1}}}{{{BODY_2}}}{{{BODY_3}}}`.
5. Reply line: "If you have any questions, just reply to this email."

## Plain text

```text
Hello {{{CLIENT_NAME}}},

{{{SESSION_TEXT}}}

{{{BODY_TEXT}}}

If you have any questions, just reply to this email.
```

Then the plain-text footer. Build the session box with `../blocks.md`; attach the calendar invite by default.
