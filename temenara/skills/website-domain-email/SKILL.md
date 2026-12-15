---
name: website-domain-email
description: This skill should be used for read-only checks and advice on the practice's website, domain, DNS, email routing and email deliverability (SPF, DKIM, DMARC, bounces, spam), and for accessibility and copy reviews of the website, forms and email templates. Trigger phrases include "is the website up", "DNS", "Cloudflare", "emails going to spam", "bounced", "DMARC", "check the domain", "accessibility", "is the site accessible" and "website copy".
argument-hint: "<what to check: website, domain, email, accessibility or copy>"
---

# Website, domain and email

Request: $ARGUMENTS

The practice website, domain and DNS sit behind Cloudflare; practice email is sent through Resend from invoices@, contact@ and updates@. Claude checks and explains; the practitioner's administrator makes any change in Cloudflare, Resend or the website once the practitioner agrees.

## Practice boundaries (apply throughout)

- **Setup first.** Practice facts come from the practitioner's settings file (`.claude/temenara.local.md`; see the practice-profile skill). If it is missing or `setup_complete` is not true, stop and offer `/temenara:setup`.
- **Approval of the exact action.** Prepare and show first. Send, book, post, publish or change a status only after the practitioner has approved that exact action. Standing approvals cover only their named scheduled routines (see the practice-guardrails skill).
- **Money and tax stay with the practitioner.** Never pay, refund or move money, and never submit anything to a tax authority (HMRC, IRS, CRA, ATO or any other).
- **Nothing is deleted.** Archive, void or mark inactive instead, with their approval. If a connector or the app refuses or asks, accept that; never work round it with another tool, the shell or a direct API call to a practice system.
- **Codes, initials and aggregates.** Real names and contact details stay in the client record system named in the settings, the accounting system and the approved email itself. Chat, notes, files, task names, summaries and memory use client codes (the scheme in the settings, for example IND-001 or CPL-001-A/B) or calendar initials.
- **No clinical material.** Never open clinical notes, health or intake form answers, supervision records, session recordings or transcripts, or form answers (Tally or similar), and never write about why someone is in therapy.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).
- **No tax or legal advice.** Point to the official source (gov.uk, irs.gov, canada.ca, ato.gov.au or the professional body) and mark anything unconfirmed [CONFIRM].
- **Voice.** Warm, plain and unhurried, with no sales language or pressure (practice-voice skill). Unconfirmed details stay as [PLACEHOLDER] fields.

## Checks

Work through `references/checks.md`. In short:

1. **Website up and correct.** Fetch the public pages (WebFetch): home, About, fees, contact, privacy notice. Note broken links and outdated facts; compare fees and terms with the knowledge-base skill.
2. **DNS and email authentication.** Cloudflare connector reads only (`search`, `docs`, and `execute` with read calls, and ask the practitioner before each call; never make a write call). Check MX, SPF, DKIM for Resend, DMARC policy and reporting address, and the Resend domain status (`list-domains`, `get-domain`).
3. **Deliverability.** Resend `list-emails` and `get-email` for recent bounces, complaints and suppressions (counts only); `list-suppressions`. Never remove a suppression without the practitioner's yes.
4. **Accessibility.** Key pages, forms and email templates against WCAG 2.2 AA with design:accessibility-review or design-skills:accessibility-audit: contrast, headings, link text, alt text, form labels, focus order, plain language.
5. **Copy.** design:ux-copy for buttons, labels and form messages, in practice-voice: warm, plain, no sales language.

## Output

A short report: what is fine, what needs fixing (most important first), and who fixes it (the practitioner's administrator, the practitioner, or a template change through the email-client skill). No client data appears in this work.

## Companion tools

cloudflare:cloudflare (product guidance; read-only here), resend:email-best-practices (folded in), resend:resend, design:accessibility-review, design-skills:accessibility-audit, design:ux-copy, website-design:review-page (layout review on request). Agent: website-checker for the full read-only sweep.

## Additional resources

- `references/checks.md`
