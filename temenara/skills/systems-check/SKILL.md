---
name: systems-check
description: "Use when the practitioner wants a quick read-only health check of routines, connectors and key settings, optionally for one area. Reports PASS or FLAG and changes nothing. Hand over to systems-health for fuller checks."
argument-hint: "[area, optional: routines, notion, quickbooks, resend, stripe, website]"
---

# Systems check

Use the systems-health skill to run its checks for: $ARGUMENTS (default: all areas).

- Read only. PASS, FLAG (with owner) or SKIP for each check.
- End with a short "Needs action" list, most urgent first.
- Fix nothing in this command. Offer the fixes and wait for the practitioner (or the practitioner's administrator, for system settings).
