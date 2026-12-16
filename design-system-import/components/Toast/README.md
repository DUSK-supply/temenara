# Toast

Brief confirmation of something the practitioner just did. Floating chrome, so glass is allowed (shown over a split ink/paper backdrop).

- Bottom of screen (above the tab bar on mobile), radius 14, `shadow-md`, glass with opaque fallbacks. Enters 240ms, exits 180ms; hover or focus pauses dismissal; 6s minimum, longer with an action.
- Never used for errors that need action, decisions, drift notices or risk.
- **ARIA:** `role="status"`; never steals focus.
