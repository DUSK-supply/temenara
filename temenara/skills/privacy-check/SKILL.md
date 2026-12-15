---
name: privacy-check
description: "Use when checking a file, folder, draft or practice habit (calendar titles, file names, notes, email subjects) for names, contact details, clinical content or risk wording, and saying whether clients stay unidentifiable: 'privacy check', 'is this ok privacy-wise', before sharing anything. Does not give legal advice; hand over to ethics-and-compliance."
argument-hint: "<file path, folder, or 'this draft'>"
---

# Privacy check

Run the privacy-reviewer agent on: $ARGUMENTS (if "this draft" or empty, the most recent draft in this conversation).

- Report by line or section and category only (name, email, phone, address, clinical, risk wording, client code in client-facing text). Never repeat the sensitive content itself.
- If risk wording about a real person is found, follow the risk-language-stop skill.
- Suggest fixes (replace with code or initials, remove, move to the right system) and change nothing until the practitioner says so.
