# client-message

A one-off personal note to one or more named clients, with no Unsubscribe link. This template exists only in the live Resend account: the earlier generator did not build it. Always call `get-template` on `client-message` and use its live variables. The details below are the usage rules recorded for it.

| Field | Value |
| --- | --- |
| Subject | The headline (`{{{HEADLINE}}}`) |
| From | `%%PRACTITIONER%% <%%UPDATES%%>`; reply-to `%%CONTACT%%` |
| Heading | The headline |
| Footer | No Unsubscribe link |
| Alignment | Centre |

## Variables

| Key | Use |
| --- | --- |
| CLIENT_NAME | Greeting name |
| HEADLINE | Headline, also the subject line |
| Message slots | The approved message, built as in `../blocks.md` (check the live template for exact slot names) |

A sign-off is part of the practitioner's own message if they want one. Send one email per client, each with their own greeting. For individual sends, use this template instead of `practice-update`.
