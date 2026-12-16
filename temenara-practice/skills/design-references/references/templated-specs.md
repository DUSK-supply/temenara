# Templated specs
Read this when writing a design brief, or reviewing a layout against the rules.

## Brief template
```text
Purpose: <one line>
User: <who opens it, when>
Primary question: <the one thing it answers>
Data: <what it shows; where it comes from; aggregates or codes only>
Layout: <grid, regions, reading order>
Components: <cards, tables, charts, each with why>
States: <loading, empty, partial, error>
Copy: <labels and messages in the Temenara voice>
Accessibility: <keyboard, focus, contrast pairs, text for charts>
Tokens: <paper, ink, slate, clay, night, lamp, stone>
Out of scope: <what it will not show or do>
```

## Tokens
| Token | Light | Dark |
|---|---|---|
| background | `paper` #F5F4F2 | `night` #171C1F |
| text | `ink` #1E2528 | `stone` #D8D2C8 |
| secondary text | `slate` #4F5B60 | `stone` at 80 percent |
| accent | `clay` #A4472E | `lamp` #E9B35A |

Accents only, never large fills. Contrast (WCAG 2.2 AA): ink on paper 14.15, slate on paper 6.37, clay on paper 5.43, stone on night 11.43, lamp on night 9.05, paper on clay 5.43.

## Worked examples (codes only)
1. Waiting-list board. Question: "Who has waited longest?" Table: code, weeks waiting, next action date. Three count cards: waiting, new this week, due this week. States: empty ("Nobody is waiting.").
2. Month-end checklist. Question: "What is left to do?" Ordered list with a tick, a code or invoice number, an amount where relevant. One progress line in words ("4 of 9 done").
3. Renewals tracker. Question: "What is due next?" Table sorted by date: body, item, due date, status. Overdue first, in words as well as colour.

## Review mode
List findings by impact. Each: the rule it breaks (file and heading) and one specific fix.

## Sources and dates
Distils `/design:design-handoff`. Checked 15 Dec 2026.
