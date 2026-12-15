# CLAUDE.md

Behavioral guidelines to reduce common LLM coding mistakes. Merge with project-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

---

**These guidelines are working if:** fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.

## Agent skills

### Issue tracker

Local markdown: issues and specs live as files under `.scratch/`. See `docs/agents/issue-tracker.md`.

### Triage labels

Default five-role vocabulary (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `CONTEXT.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

## UI work

Applies to any screen, page, dashboard or artefact. Plugin files stay Markdown-only; UI rules apply to `apps/` and to artefacts Claude builds at run time.

### Reuse first
- Reuse existing components and design tokens. Name the files you will reuse before editing.
- Never create a second version of an existing component. Extend it or ask.
- Tokens come from `temenara-brand-package/` (BRAND.md) and the dusk-design packages where they apply. No new palettes, fonts or spacing scales.
- Light backgrounds (#F5F4F2 or #FFFFFF), black and white buttons, minimal colour. Premium and minimal, with motion only where it explains something.

### One job per screen
- Every screen has one main job. Make that action the most visible thing; everything else is quieter.
- One primary button per view. Secondary actions look secondary.

### Design every state
- Empty, loading, error, long text, many items, small screens.
- Show state in words, not only colour: "Overdue", not just a red dot.
- Errors say what happened and what to do next, in plain language.

### Accessibility
- WCAG 2.2 AA: text contrast 4.5:1 (3:1 for large text and UI edges), visible focus ring, touch targets at least 24px.
- Every control works by keyboard, in a sensible tab order. Labels on all inputs.
- Respect `prefers-reduced-motion`. No auto-playing motion.

### Practice data
- Mock and demo data uses IDs and initials only (IND-000, CPL-000-A, CPL-000-B). Never realistic client names, clinical notes or health details.

### References
- When a layout decision is unclear and UXKIN is connected, look up real references first (`find_ui_references`, `find_ui_materials`, `get_journey`) and say which ones you used.
- Use `/uxkin:no-ui-slop` when building or restyling screens. If UXKIN is not connected, say so and continue from the brand package.

### Done means
- Rendered, not just written.
- Checked at 390px and 1440px wide: no horizontal scroll, nothing clipped.
- Usable by keyboard end to end.
- Report what you checked and what you did not.
