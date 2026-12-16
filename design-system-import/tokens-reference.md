# Foundations reference

The tables an engineer or agent needs while building: contrast, radius, elevation, shadow, glass and motion. Values live in `tokens.json` (the page's view) and `tokens/temenara.tokens.json` (the DTCG source). Where this page and the tokens disagree, the tokens win and this page is a bug.

## Contrast matrix (WCAG 2.2, computed)

Every pair a component uses, in every mode. Text needs 4.5:1; large text (24px+, or 18.66px+ semibold), icons, control borders and focus rings need 3:1. Pass is WCAG 2.2 AA; APCA is not used as a pass criterion.

| Foreground | Background | Needed | Light | Dark | HC light | HC dark |
|---|---|---|---|---|---|---|
| `text-primary` | `canvas` | 4.5:1 | 14.15 | 14.50 | 18.83 | 21.00 |
| `text-primary` | `surface-base` | 4.5:1 | 15.55 | 13.16 | 18.83 | 18.83 |
| `text-primary` | `surface-tint` | 4.5:1 | 12.93 | 11.91 | 16.51 | 17.18 |
| `text-secondary` | `canvas` | 4.5:1 | 6.67 | 9.20 | 13.02 | 16.38 |
| `text-secondary` | `surface-tint` | 4.5:1 | 6.10 | 7.56 | 11.42 | 13.40 |
| `text-tertiary` | `canvas` | 4.5:1 | 4.91 | 6.18 | 10.37 | 14.26 |
| `text-tertiary` | `surface-base` | 4.5:1 | 5.40 | 5.61 | 10.37 | 12.79 |
| `text-link` | `canvas` | 4.5:1 | 6.78 | 10.62 | 11.53 | 15.51 |
| `text-link` | `surface-base` | 4.5:1 | 7.45 | 9.64 | 11.53 | 13.91 |
| `text-on-inverse` | `surface-inverse` | 4.5:1 | 14.15 | 14.50 | 18.83 | 21.00 |
| `text-on-accent` | `accent` | 4.5:1 | 5.97 | 9.05 | 9.33 | 14.46 |
| `accent` | `canvas` | 3.0:1 | 5.43 | 9.24 | 9.33 | 14.46 |
| `border-strong` | `canvas` | 3.0:1 | 3.44 | 4.82 | 18.83 | 21.00 |
| `border-strong` | `surface-base` | 3.0:1 | 3.78 | 4.37 | 18.83 | 18.83 |
| `border-focus` | `canvas` | 3.0:1 | 6.78 | 9.24 | 18.83 | 14.46 |
| `border-focus` | `surface-base` | 3.0:1 | 7.45 | 8.39 | 18.83 | 12.96 |
| `status-success` | `canvas` | 4.5:1 | 6.26 | 9.03 | 11.05 | 15.40 |
| `status-success` | `status-success-tint` | 4.5:1 | 6.08 | 7.69 | 9.75 | 10.97 |
| `status-caution` | `canvas` | 4.5:1 | 6.58 | 8.65 | 11.63 | 14.46 |
| `status-caution` | `status-caution-tint` | 4.5:1 | 6.50 | 7.36 | 10.45 | 10.28 |
| `status-info` | `canvas` | 4.5:1 | 6.44 | 8.80 | 11.72 | 15.34 |
| `status-info` | `status-info-tint` | 4.5:1 | 6.22 | 7.57 | 10.29 | 11.03 |
| `status-risk` | `surface-risk` | 4.5:1 | 8.27 | 8.11 | 10.86 | 10.31 |
| `text-primary` | `surface-risk` | 4.5:1 | 13.78 | 13.38 | 16.69 | 16.20 |
| `dataviz-2` | `surface-base` | 3.0:1 | 5.97 | 8.39 | 9.33 | 12.96 |
| `dataviz-3` | `surface-base` | 3.0:1 | 4.71 | 7.99 | 11.72 | 13.75 |
| `dataviz-4` | `surface-base` | 3.0:1 | 4.58 | 8.20 | 11.05 | 13.80 |
| `dataviz-5` | `surface-base` | 3.0:1 | 4.85 | 10.74 | 11.63 | 13.91 |

**Text on glass, worst case.** Glass is `surface-glass` (light: paper at 80%; dark: night at 78%) with `blur-glass`. Contrast is measured against the composited fill over the worst backdrop the chrome can sit on, ignoring blur (blur only helps):

| Theme | Worst backdrop | Composited fill | `text-primary` ratio |
|---|---|---|---|
| Light | pure black `#000000` | `#c4c3c2` | 8.84:1 |
| Light | ink `#1e2528` | `#cacbca` | 9.56:1 |
| Light | clay `#a4472e` | `#e5d1cb` | 10.60:1 |
| Dark | pure white `#ffffff` | `#484c4e` | 7.17:1 |
| Dark | paper `#f5f4f2` | `#464a4b` | 7.41:1 |
| Dark | lamp `#e9b35a` | `#443c2a` | 9.01:1 |

Increased-contrast modes render glass fully opaque, so the plain matrix applies.

## Radius

Concentric rule: a nested element's radius = outer radius minus the padding between them, never below `radius-xs` (4px) unless 0. Continuous corners: `corner-shape: squircle` where supported (`@supports (corner-shape: squircle)`), standard `border-radius` otherwise. The visual difference is a refinement, never load-bearing.

| Element | Token | Value | Notes |
|---|---|---|---|
| Button (all sizes), icon button | `radius-md` | 10px | Not pills: pills read as consumer marketing. |
| Split button halves | `radius-md` outer, 0 inner | 10 / 0 | |
| Text input, select, combobox, date, search | `radius-md` | 10px | |
| Textarea | `radius-md` | 10px | |
| Checkbox | `radius-xs` | 4px | |
| Radio, switch track, switch thumb, avatar, status dot | `radius-full` | 9999px | |
| Slider track / thumb | `radius-full` | | |
| Segmented control track / thumb | `radius-md` / 7px | 10 / 7 | Thumb = 10 − 3px inset. |
| Chip, badge, tag | `radius-sm` | 6px | |
| Kbd, inline code | `radius-xs` | 4px | |
| Code block | `radius-lg` | 14px | |
| Card (all kinds), stat block, plan card (app) | `radius-lg` | 14px | |
| Plan card (marketing) | `radius-2xl` | 28px | |
| Media in a card (flush) | inherits card, top only | 14px | |
| Media inset in card (16px padding) | concentric | 4px floor → `radius-xs` | 14 − 16 < 4, so 4px. |
| Table, table row, list row | `radius-none` | 0 | Tables sit inside a card; card clips. |
| Popover, menu, context menu, toast | `radius-lg` | 14px | Menu items `radius-sm` (6px) with 4px inset. |
| Tooltip | `radius-sm` | 6px | |
| Dialog, alert dialog, command menu | `radius-xl` | 20px | |
| Risk-stop card | `radius-lg` | 14px | Same as a card: it is content, not chrome. |
| Sheet (bottom) | `radius-2xl` top, 0 bottom | 28px | Matches device corner feel. |
| Drawer (side) | 0 on screen edge, `radius-xl` inner | 20px | |
| Progress track, skeleton block | `radius-xs` | 4px | Skeleton text lines `radius-sm`. |
| Focus ring | element radius + offset | e.g. 12px on a button | Ring follows the shape. |
| App icon | superellipse, n=5 | | Platform masks apply on iOS/Android. |

## Elevation and material

Content is flat. Separation comes from tint and hairlines, like a ledger page. Depth is reserved for things that float above the page because you summoned them.

| Level | Use | Surface | Border | Shadow | Glass | Stacking |
|---|---|---|---|---|---|---|
| 0 | Page | `canvas` | none | none | Forbidden | flow |
| 1 | Cards, tables, forms, risk stop | `surface-base` / `surface-tint` | `border-hairline` | none | Forbidden | flow |
| 2 | Sticky header, tab bar, sidebar over scroll | `surface-glass` (after scroll) | `border-hairline` | `shadow-overlay` on scroll only | Allowed | `z-header` |
| 3 | Popover, menu, tooltip, toast | `surface-glass` or `surface-raised` | hairline (in shadow) | `shadow-md` | Allowed | top layer |
| 4 | Sheet, drawer, command menu | `surface-glass` | hairline | `shadow-lg` | Allowed | top layer |
| 5 | Dialog, alert dialog | `surface-raised` (opaque) | hairline | `shadow-xl` + `overlay-scrim` | Forbidden | top layer |

Glass is forbidden on: data tables, forms, content cards, dialogs that ask for a decision, and risk stops. Glass recipe: `background: var(--tmn-surface-glass); backdrop-filter: blur(20px) saturate(1.4);` plus a 1px top inner highlight `inset 0 1px 0 #ffffff59` (light) / `#ffffff14` (dark). Fallbacks: no `backdrop-filter` support, `prefers-reduced-transparency: reduce`, `prefers-contrast: more` and `forced-colors` all fall back to the opaque `surface-raised`.

### Shadow tokens

| Token | Light | Dark | Increased contrast |
|---|---|---|---|
| `shadow-xs` | `0 1px 1px #1e25280d` | `0 1px 1px #00000040` | `none` / `none` |
| `shadow-sm` | `0 1px 2px #1e25280f, 0 1px 1px #1e25280a` | `0 1px 2px #00000052, 0 0 0 1px #ffffff0a` | `none` / `none` |
| `shadow-md` | `0 4px 12px -2px #1e25281a, 0 2px 4px -1px #1e25280f` | `0 6px 16px -2px #00000066, 0 0 0 1px #ffffff0f` | `0 0 0 2px #0e1214` / `0 0 0 2px #ffffff` |
| `shadow-lg` | `0 12px 32px -6px #1e252824, 0 4px 8px -2px #1e252812` | `0 16px 40px -6px #00000080, 0 0 0 1px #ffffff12` | `0 0 0 2px #0e1214` / `0 0 0 2px #ffffff` |
| `shadow-xl` | `0 24px 64px -12px #1e25282e, 0 8px 16px -4px #1e252814` | `0 28px 72px -12px #00000099, 0 0 0 1px #ffffff14` | `0 0 0 3px #0e1214` / `0 0 0 3px #ffffff` |
| `shadow-overlay` | `0 0 0 1px #1e252814, 0 16px 48px -8px #1e252829` | `0 0 0 1px #ffffff1a, 0 20px 56px -8px #0000008c` | `0 0 0 2px #0e1214` / `0 0 0 2px #ffffff` |
| `shadow-inner` | `inset 0 1px 2px #1e25280f` | `inset 0 1px 2px #00000052` | `none` / `none` |
| `shadow-focus` | `0 0 0 2px #f5f4f2, 0 0 0 4px #874129` | `0 0 0 2px #151a1c, 0 0 0 4px #e9b35a` | `0 0 0 2px #ffffff, 0 0 0 4px #0e1214` / `0 0 0 2px #000000, 0 0 0 4px #ffcf7a` |

Shadows are tinted with ink (light) and stacked ambient plus key. Dark mode adds a 1px white hairline at 4 to 8% because shadows disappear on night.

## Motion tokens

Motion explains cause and effect and confirms. It never decorates, never loops, never delays a decision. Entering surfaces decelerate, leaving surfaces accelerate, elements that stay use `ease-standard`. Animate only `transform`, `opacity`, `clip-path`, `filter` (sparingly) and registered custom properties.

| Named motion | Duration | Easing | Properties | Reduced motion |
|---|---|---|---|---|
| state-change | `duration-state` 140ms | standard | colour, background, border | instant |
| press | `duration-press` 90ms | standard | scale 0.98 | none |
| focus | 0ms | n/a | ring appears instantly | same |
| surface-enter | `duration-enter` 240ms | enter | opacity 0→1, translateY 8px→0 | opacity only, 0ms |
| surface-exit | `duration-exit` 180ms | exit | opacity, translateY 0→4px | instant |
| sheet-present | `duration-sheet` 340ms | spring (critically damped, no overshoot) | translateY 100%→0 | fade 0ms |
| sheet-dismiss | 240ms | exit | translateY | instant |
| popover / menu | `duration-tooltip` 160ms | enter | opacity, scale 0.98→1 from anchor | instant |
| tooltip | 160ms after 500ms delay | enter | opacity | instant, still delayed |
| toast | 240ms in / 180ms out | enter / exit | translateY 8px, opacity | instant |
| item-resolve | 240ms | standard | row collapses (height via interpolate-size), tick draws | instant |
| reorder | 240ms | spring | transform (FLIP) | instant |
| tab-switch | 240ms | standard | indicator translateX/width | instant |
| route-transition | `duration-route` 280ms | standard | view-transition crossfade | none |
| scroll-reveal | 240ms, once | enter | opacity, translateY 8px | none |
| value-reveal | `duration-value` 480ms | standard | count up once | final value |
| progress | linear | linear | scaleX | same, no sweep |
| skeleton | static | n/a | no shimmer by default | same |
| theme-switch | 280ms | standard | view-transition crossfade | instant |
| logo-reveal | 720ms total | enter | walls draw, room drops in | static mark |
| **risk-stop** | **0ms** | **none** | **nothing animates. Ever.** | same |

Budget: nothing in interaction over 500ms, nothing loops, no overshoot on data or decisions. Stagger (30ms) only for groups of five or more, capped at 240ms total.
