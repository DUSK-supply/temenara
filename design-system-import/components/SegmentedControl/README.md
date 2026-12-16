# SegmentedControl

Switches between 2 to 5 views of the same content.

- Track tint with 3px inset, radius 10; thumb radius 7 (concentric), `surface-base` with `shadow-xs`. Thumb slides on `tab-switch` (240ms) when motion allowed.
- **Keyboard:** arrows move between options (roving tabindex). **ARIA:** `radiogroup` with `radio` options.
