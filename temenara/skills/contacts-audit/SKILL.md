---
name: contacts-audit
description: Check that Notion Clients, QuickBooks contacts and the calendar agree, read-only
argument-hint: "[customers | suppliers | a client code, optional]"
---

# Contacts audit

Use the contact-standards skill to audit: $ARGUMENTS (default: customers and suppliers).

1. Hand the reading to the contacts-auditor agent (it changes nothing), or do it yourself for one code.
2. Return a short table of counts (checked, matching, differing, not verifiable) and a list of differences by client code and QuickBooks id only.
3. List what tools cannot verify (Language and the six custom fields) for the practitioner to check by hand.
4. Offer fixes as a proposed list, one row per record. Change nothing until they approve that exact list.

No names, emails or phone numbers in chat.
