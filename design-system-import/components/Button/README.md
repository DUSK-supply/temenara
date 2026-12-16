# Button

Starts an action, named by its outcome ("Send 3 invoices", never "Submit").

- **Variants:** `primary` (ink fill, one per view), `secondary` (1.5px border-strong outline), `tertiary` (tint fill, low emphasis), `text` (underlined link-style).
- **Sizes:** sm 32px (pointer only; becomes 40px on touch), md 40px (44px on touch), lg 44px. Radius `radius-md` 10px; small 6px.
- **States:** default, hover (+8% state layer), pressed (scale 0.98, +14%), focus-visible (2px `border-focus` ring, 2px offset), loading (spinner, `aria-busy`, label changes to the present participle, e.g. "Sending"), disabled (tint fill, `text-disabled`; prefer explaining why nearby).
- **Flat:** no shadow. Never glass. Motion: `state-change` 140ms, `press` 90ms; reduced motion removes the scale and the spinner spin.
- **Keyboard:** Tab to focus; Enter and Space activate. **ARIA:** native `<button>`; `aria-busy` while loading.
- **Content:** sentence case, verb first, under 4 words where possible. Never "OK", "Yes", "Submit" on a decision.
- **Don't** colour a button with clay or lamp. **Don't** place two primaries side by side.
