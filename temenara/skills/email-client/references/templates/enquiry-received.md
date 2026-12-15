# enquiry-received

| Field | Value |
| --- | --- |
| Name | Enquiry received |
| Subject | Thank you for getting in touch |
| From | `%%PRACTITIONER%% <%%CONTACT%%>`; reply-to `%%CONTACT%%` |
| Preheader | I've received your enquiry and will reply personally. |
| Heading | Thank you for getting in touch |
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

1. "Thank you for your message. I've received your enquiry and will reply personally as soon as I can, usually within a few working days."
2. "Anything you share with me is treated confidentially, in line with the professional body's ethical framework and UK data protection law." Outside the UK, name the practice's own data law from `data_law` in the settings.

## Layout, top to bottom

Heading, greeting, `{{{BODY_1}}}{{{BODY_2}}}{{{BODY_3}}}`. No reply line.

## Plain text

```text
Hello {{{CLIENT_NAME}}},

{{{BODY_TEXT}}}
```

Then the plain-text footer.
