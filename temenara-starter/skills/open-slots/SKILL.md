---
name: open-slots
description: "Use when the practitioner wants open slots by day, time and room type from the session calendar. Read-only. Hand over to capacity-planner for capacity questions."
argument-hint: "[window, e.g. 'next 4 weeks' or 'January']"
---

# Open slots

Use the capacity-planner skill to show free time for: $ARGUMENTS (default: the next four weeks).

- Count fortnightly-held slots as alternate-week availability and monthly ones as three weeks in four.
- Show the summary line and the table (free every week, alternate weeks, one-off dates; what each slot can be offered as).
- Busy non-client events are just "busy". No client names; codes aren't needed.
- Offer to record regular open slots in Notion Available sessions, and do so only after the practitioner's yes.

For a long window, use the capacity-scanner agent to do the reading.
