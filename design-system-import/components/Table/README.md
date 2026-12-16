# Table

Rows of records. Flat inside a hairline frame, radius 14 on the frame and 0 on rows. Never glass.

- Header on `surface-tint`, sticky; sortable headers show direction with an icon and `aria-sort`. Numbers right-aligned, tabular. Comfortable 14px cell padding; `dense` 8px.
- Row hover uses a 4% state layer. Selection, expand, column resize and virtualisation arrive with the data-grid in Stage 3b.
- **ARIA:** native table, `<caption>` (visually hidden if a heading names it), `scope="col"`.
