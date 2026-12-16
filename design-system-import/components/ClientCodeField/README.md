# ClientCodeField

The field where a client is identified. It accepts codes, not names.

- Monospace, uppercase display, letter-spaced so I/1 and O/0 stay distinct.
- If the entry looks like a personal name, a calm inline message appears in `status-caution`: it explains that Temenara works from codes, **never clears the input**, never blocks typing, and never shows a red error.
- **ARIA:** message is in `aria-describedby`; it updates politely (no live-region interruption while typing).
- The preview uses the placeholder "Example Person" only to demonstrate the warning. Never use a real-looking name in mocks.
