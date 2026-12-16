# TextField

A labelled single-line input with helper, error and counter slots.

- Height 40px, radius 10px, 1.5px `border-strong`; hover darkens border; focus shows ring plus ink border; error 2px `status-risk` border with icon and words (never colour alone).
- **Errors** say what happened and what to do, and never clear what was typed. Validate on blur or submit (`:user-invalid`), not on every keystroke.
- **Read-only:** tint fill with dashed border, still focusable and copyable. **Disabled:** tint, `text-disabled`; say why nearby.
- Set `inputmode`, `autocomplete` and `enterkeyhint` for the data (decimal for money, `off` for client codes).
- **ARIA:** native `<label for>`; message linked with `aria-describedby`; `aria-invalid` on error. Counter is visible text, not announced on every key.
