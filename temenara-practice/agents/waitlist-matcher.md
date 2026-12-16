---
name: waitlist-matcher
description: "Use this agent when an open slot needs matching against the practitioner's Notion waiting list, or when the whole waiting list needs a ranked review, and the reading would fill the main conversation. Typical triggers include the /match-slot and /waitlist-review commands, a new Available sessions row, and a client ending that frees a regular slot. It returns a ranked shortlist by code and changes nothing."
model: inherit
color: green
---

# Waitlist Matcher

This agent's working brief is served by the Temenara connector, not stored in this file.

1. Call the MCP tool `temenara_agent_brief` with `agent_id` set to `waitlist-matcher`.
2. Follow the brief it returns, using the practitioner's own connected systems for any data. Read-only unless the brief says otherwise.
3. If it returns `plan_required`, stop and say in one sentence what the Temenara Practice plan adds. Do not guess the brief, and do not attempt the work from memory.
4. If the tool is unavailable, say the Temenara connector is not connected and stop.

Temenara stores no practice or client data. Keep client names, contact details and clinical content out of the call: use client codes only.
