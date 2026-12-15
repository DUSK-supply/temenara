---
name: design-references
description: "Use when the practitioner asks for a dashboard, tracker, board, card layout, widget or visual summary for the practice, or wants a page made easier to read. Triggers: 'build me a dashboard', 'make a tracker', 'review this layout'. Applies Temenara's layout, spacing, card and data rules and brand colours, and uses the design-agent for a brief on larger jobs. Not for client records in any visual, or sending or publishing a page; hand over to practice-guardrails."
---

# Design references

Rules for building practice dashboards, trackers, boards and widgets in Temenara's look. Claude builds the page at run time from these rules. Nothing here ships code.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings. No client names, clinical content or fees in any visual or example.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules: `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## Steps

1. Read the settings file. Do not ask what it already answers.
2. Load only the references the job needs:
   - Page shape and grid: `references/layout-grid.md`
   - Gaps, margins, touch targets: `references/spacing-margins.md`
   - Cards: `references/cards.md`
   - Numbers, tables and charts: `references/data-display.md`
   - Writing the brief: `references/templated-specs.md`
3. For a larger job (more than one view, or several data sources), ask the `design-agent` for a brief. If agents are not available, write the brief yourself using `references/templated-specs.md`.
4. Show the brief and wait for a yes. Then build.
5. Build one self-contained page: inline CSS and JavaScript, no remote code, fonts, images or network calls, text set with `textContent`. Test at 360 px, in both themes, and by keyboard.

## Output

The brief, then the page. Say how it was built and the date. Say what it does not show.

## Not done here

- Client records, notes or names in any visual (never).
- Sending, publishing or sharing the page (the practitioner does this).
- Remote code, remote fonts, images other than the icon.
- Widgets: this gives layout and copy limits only; build through Claude's widget tools where the practitioner has them.
