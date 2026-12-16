# IconButton

An icon-only action for compact toolbars and rows; it always has an accessible name.

- 40×40px (44 on touch), radius 10px, transparent; hover shows `surface-tint`.
- **ARIA:** native button with `aria-label` that names the object ("More actions for IND-001"). Add a tooltip with the same text on hover/focus after 500ms.
- **Don't** use for primary actions or destructive ones.
