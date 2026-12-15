---
name: match-slot
description: "Use when an open slot needs matching to the best-fitting people on the waiting list. Reads the list and calendar. Does not offer the slot or contact anyone; hand over to waiting-list."
argument-hint: "<slot, e.g. 'Wed 10:00 room A weekly' or an Available sessions row>"
---

# Match slot

Use the waiting-list skill's matching steps for this slot: $ARGUMENTS

If no slot is given, list the Available sessions rows with Status Available and ask which one.

1. Fit candidates on Enquiry type, Format, Preferred days and Preferred times; rank by longest wait.
2. Present up to three candidates by code with reasons and doubts. Flag reduced-rate requests for the practitioner's decision.
3. When the practitioner picks one, prepare a single summary of the email and the Notion changes for their approval. Apply nothing until they say yes.

For a long list, the waitlist-matcher agent can do the reading and return the ranked shortlist.
