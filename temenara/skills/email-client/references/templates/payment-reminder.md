# payment-reminder

| Field | Value |
| --- | --- |
| Name | Payment reminder |
| Subject | A gentle reminder about your invoice |
| From | `%%PRACTITIONER%% <%%INVOICES%%>`; reply-to `%%CONTACT%%` |
| Preheader | A gentle reminder about an outstanding invoice. |
| Heading | A gentle reminder |
| Footer | Top note: CONF. Bold notice: "Questions about this invoice? Just reply to this email." No Unsubscribe |
| Alignment | Centre |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| INVOICE_NUMBER | See your invoice |
| DUE_DATE | See your invoice (for example "17 December") |
| AMOUNT | See your invoice (with the currency symbol) |
| PAY_LINK | `mailto:%%CONTACT%%` (the "View and pay" link from the accounting system) |
| BODY_1 | "If anything is making payment difficult at the moment, please reply and let me know, and we can talk about it." |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Standard wording, plain text |

Amount, due date and pay link come from the accounting system (read the invoice, then the "View and pay" link from its PDF). Tone is gentle by default; a firmer message must stay non-judgemental. Never mention the client's circumstances.

## Layout, top to bottom

1. Heading, greeting.
2. Fixed paragraph: "This is a gentle reminder that the invoice below is now past its due date. If you've already paid, thank you, and please disregard this email."
3. Details box: "Invoice number" `{{{INVOICE_NUMBER}}}`; "Due date" `{{{DUE_DATE}}}`; "Amount outstanding" `{{{AMOUNT}}}` (bold).
4. Button "View and pay invoice" to `{{{PAY_LINK}}}`, then the payment methods line (see `_shared.md`).
5. `{{{BODY_1}}}{{{BODY_2}}}{{{BODY_3}}}`.

## Plain text

```text
Hello {{{CLIENT_NAME}}},

This is a gentle reminder that the invoice below is now past its due date. If you've already paid, thank you, and please disregard this email.

Invoice number: {{{INVOICE_NUMBER}}}
Due date: {{{DUE_DATE}}}
Amount outstanding: {{{AMOUNT}}}

View and pay: {{{PAY_LINK}}}

{{{BODY_TEXT}}}
```

Then the plain-text footer.
