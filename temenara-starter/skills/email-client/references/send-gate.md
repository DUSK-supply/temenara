# The send gate (before every send)

Show the practitioner one summary and check every line:

1. **Recipients.** The lead's QuickBooks email (or the enquirer's, from Notion Enquiries). For a couple, both partners only if both addresses are on record. One client or couple per email; never mix clients in To, CC or BCC.
2. **Sender and reply-to** match the template (above); replies go to contact@.
3. **Every variable filled.** Subject complete, no [PLACEHOLDER] left, no reliance on a template fallback.
4. **No internal language** in client-facing text: no client codes, calendar labels, item codes or notes.
5. **Zoom.** Only the client's registration link; never the practitioner's host link from the calendar (zoom.us/j/…).
6. **Dates.** In the future at send time, outside any practice break, in house style ("4:15pm · Friday 4 December").
7. **Content.** Nothing clinical; practice-voice wording; gentle about money.
8. **Attachments.** The calendar invite where expected; nothing else unless the practitioner added it.
9. **Idempotency key and tag** set, following the client-email conventions.
10. **The practitioner's explicit "send"** for this exact version.

For a second pair of eyes, run the send-gate-reviewer agent on the prepared payload. Then follow the send guard in `../../practice-guardrails/references/guardrails.md` (section 2) once more on the exact text and recipients: placeholders, host links, number of recipients, client codes, risk words. Nothing runs these checks automatically; they work only because Claude follows them and the practitioner approves the send.
