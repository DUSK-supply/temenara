---
name: setup
description: "Use when the practitioner wants to set up or update Temenara for their practice (about 15 minutes), or change one part such as fees or accounting. Starts the practice-setup interview. Does not change connectors or send anything."
argument-hint: "[optional: the part to change, e.g. 'fees' or 'accounting']"
---

# Practice setup

Run the practice-setup skill's interview for: $ARGUMENTS

- With no argument and no settings file, run the whole interview from the start.
- With no argument and an existing settings file, show a one-line summary of each section and ask which to change.
- With an argument, update only that part, show the changed lines, and save after a yes.

Never ask for client names, contact details, bank details, passwords or API keys. Save only with a yes, then remind the practitioner to restart Claude Code (or start a new session) so the safeguards pick up the change.
