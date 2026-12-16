# Prompt-ready summary

Load this when applying Temenara quickly. Under 500 words. For depth, read README.md and tokens-reference.md.

**What it is.** Temenara: practice admin for UK-first private therapists. Calm, plain, British English. By DUSK Solutions.

**Reference world.** The front office of a consulting-rooms practice in a Cotswold-stone townhouse: paper ledger, window envelopes, an engraved door plate, one lamp. The front office keeps admin out of the therapy room. Build things that would belong on that desk.

**Hard rules.**
1. Never claim Temenara is safe, secure, certified, approved, compliant or verified.
2. Client codes (`IND-001`) and "Example Therapy Practice" only. Never client names.
3. Every send/change/record shows its exact effect and waits for an explicit yes. Temenara never deletes, pays, moves money or submits to a tax authority.
4. A risk stop appears instantly (no animation), opaque (no glass), on `surface-risk`, and is never one-click dismissible.
5. WCAG 2.2 AA in every theme and material. Status never by colour alone. Focus ring 2px + 2px offset, `border-focus`. Targets 24px pointer, 44px touch.
6. MTD and Self Assessment for UK users only.

**Tokens.** Load `tokens/temenara.css`; use `--tmn-*` semantic tokens only, never primitives (`--tmn-clay-500`) or raw hex.
- Ground `--tmn-canvas`; cards `--tmn-surface-base`; bands/wells `--tmn-surface-tint`.
- Text `--tmn-text-primary` / `-secondary` / `-tertiary`; links `--tmn-text-link`, underlined.
- Primary button: `--tmn-surface-inverse` fill, `--tmn-text-on-inverse` label, `radius-md` (10px), 40px high (44 touch). Secondary: transparent, 1.5px `--tmn-border-strong`.
- Accent `--tmn-accent` (clay light, lamp dark): once or twice per view; never a large fill.
- Status: `--tmn-status-{success|caution|info|risk}` on their `-tint` containers, with icon and words.
- Space on 4px: 8 / 12 / 16 / 24 / 32 / 48. Radius: 4 checkbox, 6 chips, 10 controls, 14 cards, 20 dialogs, 28 sheets, full for switches/avatars only.
- Themes: `data-theme="light|dark|hc-light|hc-dark"`; `data-density="compact"`.

**Type.** Instrument Sans: 16/1.55 body, 14 labels (500), 20/24/32 titles (600). No 700. Instrument Serif only for marketing display (≥36px, once per page). Money/dates: `tabular-nums lining-nums`. Mono for codes.

**Depth.** Content flat, separated by tint and hairlines. Shadows and glass only for floating chrome (menus, popovers, sheets, toasts, nav on scroll). Glass: `--tmn-surface-glass` + `backdrop-filter: blur(20px) saturate(1.4)`, opaque fallback for reduced transparency, increased contrast and forced colours.

**Motion.** 140ms state, 90ms press (scale 0.98), 240ms enter (decelerate), 180ms exit (accelerate), 340ms sheet (no overshoot). Nothing loops, nothing over 500ms, nothing on the risk stop. Respect `prefers-reduced-motion`.

**Voice.** Sentence case. Verb-phrase labels naming the outcome ("Send 3 invoices"). Errors say what happened and what to do, and never clear input. Banned: "Boom", "Act now", "Oops", "seamless", "effortless", "AI-powered", exclamation marks in UI.

**Avoid.** Leaves, lotus, brains, heads, hands, hearts, speech bubbles, overlapping circles, gradients, glows, pastel wellness palettes, hero metrics in app UI, pill buttons, pure white pages, pure black text, confetti.

**Identity.** Tend mark: a monoline lowercase t whose foot curls into an open bowl holding one accent seed. Wordmark: lowercase "temenara" in Instrument Serif Regular. Files in `assets/Identity/`. Min 16px icon, 120px lockup. No DUSK conventions anywhere.

**Icons and components.** Icons: `icons/sprite.svg` or `Temenara.Icon`, 1.75px stroke, currentColor. Components: `window.Temenara` (Button, TextField, ClientCodeField, ApprovalCard, RiskStop, ReadyRow, Readiness, Table and more); read each `components/<Name>/README.md` before use.
