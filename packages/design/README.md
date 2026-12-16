# @temenara/design

Source: `design-system-import/` (the only design source). All names are `--tmn-*`.
- `tokens.css`: copy of `design-system-import/tokens/temenara.css` (prefixed, light/dark/high contrast).
- `components.css`: `design-system-import/components/bundle.css` with every `var(--x)` rewritten to `var(--tmn-x)` so components follow the same themes. Regenerate when the import changes.
- `fonts.css`, `fonts/`, `icons/sprite.svg`, `identity/`.
