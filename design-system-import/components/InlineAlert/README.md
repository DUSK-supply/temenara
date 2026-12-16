# InlineAlert

A calm message inside the page, tied to what it describes. Tinted container, icon, title and body; never a red banner.

- Tones: info, caution, success. Risk has its own component (RiskStop) and never uses this.
- **ARIA:** static text by default; `role="status"` only when it appears in response to an action.
