---
name: practice-help
description: "Use when the practitioner asks what Temenara can do or which skill or command fits: 'help', 'what can you do'. Shows the options only. Hand over to practice-hub to route a real task."
argument-hint: "[topic, optional: e.g. waiting list, money, renewals]"
---

# Practice help

Explain Temenara to the practitioner in plain, warm language. If a topic is given ("$ARGUMENTS"), answer for that topic only.

1. One sentence on what the plugin is: practice admin help for the practice, business side only, with approval before anything leaves the conversation.
2. A short table of the commands that fit, with one line each:
   - Week: /monday-brief, /friday-wrapup
   - Waiting list and diary: /waitlist-review, /match-slot, /open-slots, /consultation-options
   - Clients: /email-client, /new-client, /ending-client, /contacts-audit, /resources
   - Professional: /renewals, /cpd-check, /policy-check
   - Money and tax: /month-summary, /year-end-pack, /mtd-check
   - Referrals and knowledge: /referral-draft, /find
   - Checks: /systems-check, /privacy-check
   - Not sure where to start: /practice-hub (routes any practice task)
   - Notion, SOPs and automations: /notion-brain, /sops-and-runbooks, /automations
   - Books and compliance: /monthly-invoicing, /month-end-close, /ethics-and-compliance
   - Website and email set-up: /website-domain-email
   - The plugin itself: /plugin-upkeep
3. Two lines on safety: Claude asks before any send, booking, invoice, payment-related step, Notion status change or publish; never deletes, pays or submits to a tax authority; stops and hands over on any mention of risk.
4. Where the settings are: the plugin's config/settings.json (ask or remind switches, standing approvals for the scheduled routines). See the README for details.

Keep it to one screen. No client names or codes. The full routing table is in the practice-hub skill, and which installed skills each one calls on is in `${CLAUDE_PLUGIN_ROOT}/skills/practice-hub/references/integration-map.md`.
