# session-resources

| Field | Value |
| --- | --- |
| Name | Session resources |
| Subject | Resources ahead of your next session |
| From | `%%PRACTITIONER%% <%%CONTACT%%>`; reply-to `%%CONTACT%%` |
| Preheader | Your resources for our next session. |
| Heading | Your therapeutic {{{RESOURCE_WORD}}} |
| Footer | Top note: CONF. Bold notice: "These resources are for personal use only." No Unsubscribe |
| Alignment | Centre |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| RESOURCE_WORD | resources |
| SESSION_BOX, SESSION_TEXT | empty |
| BODY_1 | Standard wording below, as one paragraph |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Standard wording, plain text |
| RESOURCE_1 to RESOURCE_6, DOWNLOAD_ALL | empty |
| RESOURCES_TEXT | Please reply to this email if you need the download links. |

Standard wording (replaced entirely by an approved custom message): "Here are some resources to look at before we meet. You can download each one using its button below." For one resource: "Here is a resource to look at before we meet. You can download it using the button below."

## Layout, top to bottom

1. Heading.
2. `{{{SESSION_BOX}}}` (optional; a session date and time, label empty).
3. Greeting.
4. `{{{BODY_1}}}{{{BODY_2}}}{{{BODY_3}}}`.
5. Resource area: `{{{RESOURCE_1}}}` to `{{{RESOURCE_6}}}` then `{{{DOWNLOAD_ALL}}}`, in one row.
6. Reply line: "If a download doesn't work, just reply to this email and I'll send it another way."

## Plain text

```text
Hello {{{CLIENT_NAME}}},

{{{SESSION_TEXT}}}

{{{BODY_TEXT}}}

{{{RESOURCES_TEXT}}}

If a download doesn't work, just reply to this email and I'll send it another way.
```

Then the plain-text footer. Details: `../resources-and-bundles.md` for finding resources and the 24-hour bundle, `../blocks.md` for the cards.
