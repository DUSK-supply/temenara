---
name: website-domain-email
description: "Use when making read-only checks and advice on the practice's website, domain, DNS, email routing and deliverability (SPF, DKIM, DMARC, bounces, spam), and accessibility and copy reviews of the website, forms and templates. Triggers: 'is the website up', 'emails going to spam', 'check the domain'. Changes nothing."
argument-hint: "<what to check: website, domain, email, accessibility or copy>"
---

# Website, domain and email

Requires temenara-starter (install it alongside): this file relies on its `practice-guardrails`, `setup` skills.

Request: $ARGUMENTS

The practice website, domain and DNS sit behind Cloudflare; practice email is sent through Resend from invoices@, contact@ and updates@. Claude checks and explains; the practitioner's administrator makes any change in Cloudflare, Resend or the website once the practitioner agrees.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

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
