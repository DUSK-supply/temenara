---
name: ethics-and-compliance
description: This skill should be used for the practice's professional ethics and compliance obligations - the ethical framework of each professional body in the settings (for example BACP, UKCP, COSRT, ACA, APA), ICO registration and data protection fee, UK GDPR for special category data, processor agreements (DPAs), record keeping and retention, data-rights requests, breaches, complaints, contracts with suppliers, policy reviews and regulatory change. Trigger phrases include "am I compliant", "BACP framework", "COSRT", "ICO", "GDPR", "DPA", "data processing agreement", "retention", "privacy notice", "complaint", "review this contract", "policy review" and "what's changed in the rules".
argument-hint: "<the obligation, policy, contract or question>"
---

# Ethics and compliance

Request: $ARGUMENTS

Claude checks obligations, finds gaps, keeps the evidence trail in Notion and prepares questions. Claude also writes and revises policy drafts, but only the practitioner approves a version, and none of this is legal advice. Dates and renewals are tracked by the renewals-compliance skill; this skill covers what the obligations are and whether the practice meets them.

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

## Sources, checked on the day

Professional and legal requirements change. Before stating a requirement, check the body's own published page (WebSearch then WebFetch, or the uk-legal connector for legislation) and quote it with the page and the date checked. If a page can't be reached, write [CONFIRM requirement]. For a wider question, call the deep-research skill. The obligations the practice tracks are listed in `references/obligations.md`; data protection specifics are in `references/data-protection.md`.

## Compliance check (a proposed change or a new system)

1. Describe the change in one paragraph, with no client names.
2. List the obligations it touches (from obligations.md), each with its source.
3. For each: met, gap, or [CONFIRM], with the evidence (Notion page, policy, DPA status).
4. Suggest next steps and who acts. Record the check in Notion Legal & compliance and add a Change Log row on the practitioner's yes.

Method from legal:compliance-check and operations:compliance-tracking, adapted to a UK sole practitioner.

## Policy review (/policy-check)

Follow the renewals-compliance skill's policy steps for dates and status. For substance, compare each policy with the ethical framework of each professional body in the settings, the COSRT Code, UK GDPR and PECR, and how the practice actually works. For facts that must agree across policies, templates and the website, run the consistency-checker agent.

## Policy lifecycle and drift

Claude writes policies and legal documents (new ones, rewrites and drift fixes) as drafts for the practitioner's review. The lifecycle, in Notion (notion-brain skill, `${CLAUDE_PLUGIN_ROOT}/skills/notion-brain/references/notion-conventions.md`):

1. **Draft.** A new Notion page for the next version: the full wording, Version, Status Draft, Change notes (each edit, its reason and its source), and a link to the version it replaces. Structure and method from regulatory-legal:policy-redraft and privacy-legal:policy-monitor; voice from the practice-voice skill (warm, plain, no legalese where avoidable). Every legal or professional requirement it relies on is checked on the day and cited in the Change notes. [CONFIRM] marks facts only the practitioner knows.
2. **Review.** the practitioner reads it; Claude makes their changes.
3. **Approved.** Only on their explicit yes for that version: the draft becomes Active with its Effective and Review dates, the previous version becomes Superseded and moves to Archive with its dates, and the Policy register row points to the new version. One Change Log row records it.
4. **Published.** A public or client-facing document (privacy notice, cookies, website terms, client terms) goes on the website or to clients only on their separate yes; the practitioner's administrator updates the website.

Never overwrite, supersede, archive or publish without their approval, and never delete a version.

**Drift.** The monthly "Policy drift check" scheduled task (20th, 08:13) uses the policy-drift-watcher agent to compare every Active policy with how the practice works now (suppliers and platforms, payment providers, fees and services, forms, templates, procedures, the website, Notion decisions and the Change Log) and with changes at the professional bodies, the data regulator and official sources for the country. Where a policy no longer fits, it creates the next version as a Draft (step 1) and reports it; the practitioner then reviews and approves as above. Until approved Active versions exist, it reports drift only.

## Processor agreements and contracts

- Status of each processor agreement lives on the Notion page "Processor agreements check" in the Data register (statuses Filed, To file, To request, None offered, Not needed, Check).
- To review a DPA or supplier terms, call privacy-legal:dpa-review or legal:review-contract, then summarise for the practitioner: what the supplier does with data, where it is stored, sub-processors, breach notice, deletion, and any red flags. Questions only, not advice.
- Check each clinical notes app's terms for where health data is stored and whether sync is on. Never open the notes.

## Data-rights requests, breaches and complaints

Statutory clocks are in `${CLAUDE_PLUGIN_ROOT}/skills/renewals-compliance/references/statutory-clocks.md`. Tell the practitioner at once, prepare the Requests & incidents row with the client code only, and never contact the ICO, the person, an insurer or a professional body. For an acknowledgement draft they asked for, legal:legal-response can help with structure; they edit and sends it themselves through the email-client skill.

## Regulatory change

Quarterly, or when the practitioner asks: check the professional bodies, the data regulator and official sources for the country for changes since the last check (privacy-legal:reg-gap-analysis method), list what affects the practice, and add tasks in Notion on their yes.

## Companion tools

legal:compliance-check, operations:compliance-tracking, legal:legal-risk-assessment, legal:review-contract, legal:legal-response, privacy-legal:dpa-review, privacy-legal:customize (one-time profile set-up), privacy-legal:reg-gap-analysis, privacy-legal:policy-monitor, regulatory-legal:policy-redraft (draft structure and mark-up). Agents: policy-drift-watcher (monthly drift sweep), deep-research, uk-legal connector. Agents: compliance-auditor (full read-only sweep), consistency-checker, privacy-reviewer.

## Additional resources

- `references/obligations.md`: the obligations register with sources to check.
- `references/data-protection.md`: UK GDPR and ICO points for a solo therapy practice.
