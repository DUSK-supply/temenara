# Cards
Read this when a view has several similar items and you are choosing between a card and a list.

## Anatomy
Title, value or summary, one line of context, one action. Nothing else.

## States
Default, hover and focus (visible ring), selected, empty ("Nothing here yet. Add one."), loading, error with a next step.

## Card or list
| Use a card when | Use a list or table when |
|---|---|
| Items differ in kind or need a summary | Items share fields and are compared |
| There are fewer than about 12 | There are many, or order matters |
| One action per item | The practitioner scans one column |

A card is wrong when it only repeats a table row. Use a table.

## Rules
- Surface: white at 60 percent over `paper`, 1 px `stone` border (light); `ink` over `night`, 1 px `slate` border (dark).
- Whole-card click targets need a visible name for screen readers.
- No client names. Use codes (`IND-001`).
- Motion only to explain a change, 150 to 200 ms, off under reduced motion.

## Sources and dates
Distils `/design-skills:interaction-design` and `/dashboard-design:data-display`. Checked 15 Dec 2026.
