# holiday-closure (group mailing)

| Field | Value |
| --- | --- |
| Name | Holiday closure |
| Subject | Practice closure: {{{CLOSURE_DATES}}} |
| From | `%%PRACTITIONER%% <%%UPDATES%%>`; reply-to `%%CONTACT%%` |
| Preheader | Dates the practice will be closed. |
| Heading | Practice closure |
| Footer | Top note: CLIENT_NOTE. No bold notice. With Unsubscribe |
| Alignment | Centre |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| CLOSURE_DATES | over the holiday period (a phrase, for example "from Monday 21 December to Friday 1 January") |
| RETURN_DATE | my return |
| BODY_1 | "I won't be checking emails while I'm away, but I'll reply to any messages when I'm back." |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Standard wording, plain text |

Sent as a Resend broadcast to the "Current clients" segment. Broadcasts do not take variables: fetch the template HTML and text and fill every variable yourself, using `{{{contact.first_name|there}}}` for the name and leaving `{{{RESEND_UNSUBSCRIBE_URL}}}` untouched.

## Layout, top to bottom

1. Heading, greeting.
2. Fixed paragraph: "The practice will be closed {{{CLOSURE_DATES}}}, and sessions will resume as usual from {{{RETURN_DATE}}}."
3. `{{{BODY_1}}}{{{BODY_2}}}{{{BODY_3}}}`.
4. Support box (information box): "If you need support while I'm away, you can call the Samaritans on 116 123 (free, 24 hours a day), contact NHS 111, or call 999 in an emergency." This is the UK wording. Outside the UK, swap in the equivalent lines for the practice's country (the same ones as `%%CRISIS_LINE%%`).

## Plain text

```text
Hello {{{CLIENT_NAME}}},

The practice will be closed {{{CLOSURE_DATES}}}, and sessions will resume as usual from {{{RETURN_DATE}}}.

{{{BODY_TEXT}}}

(the support box wording)
```

Then the plain-text footer with the client note and the Unsubscribe line.
