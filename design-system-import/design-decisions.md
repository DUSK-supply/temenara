# Design decisions

Every departure from the references, and every addition beyond the brief, with the reason. Stage 1 entries below; later stages append.

## Departures from BRAND.md

| # | BRAND.md said | System does | Why |
|---|---|---|---|
| D1 | Mark: walled square, doorway gap, inner square | **Retired.** So is the interim drystone mark. Replaced by **Tend**: a monoline lowercase t whose foot curls into an open bowl holding one accent seed | You asked for a mark with no blocks or squares, standalone from DUSK in every way. Tend is curved, monoline, a monogram, and carries the temenos idea (a tended, set-apart place) without enclosure. |
| D1b | Wordmark in Instrument Sans SemiBold | **lowercase "temenara" in Instrument Serif Regular** | Lowercase matches the mark's t; the fine serif matches the monoline stroke. Soft-spoken, not corporate. |
| D2 | Colour `slate #4F5B60` for secondary text | `text-secondary #4f5856` (light) | Moved onto the generated neutral ramp's hue path so secondary text is a true sibling of ink; contrast rises 6.37 → 6.67:1. |
| D3 | `night #171C1F` dark canvas | `canvas` dark `#151a1c`, surfaces `#1c2326` / `#232b2e` | A slightly deeper ground gives two visible surface steps above it in dark mode without shadows. |
| D4 | `stone #D8D2C8` dark body text | `text-primary` dark `#ece9e4` | 11.43:1 was fine but stone read muddy on large passages; the lighter warm stone gives 14.5:1 and calmer long reading. Stone survives as `border`/ramp reference. |
| D5 | Clay as button fill ("paper on clay") | Primary button is **ink**; clay is not a fill | Your standing preference for black-and-white buttons, and the scarcity rule. Clay as a fill would spend the accent on every screen. |
| D6 | One family, Instrument Sans only | Adds **Instrument Serif** (wordmark and marketing display only) and a system mono | The reference world has an engraved door plate: one display voice at the front of the house. Kept out of the app. Mono gives client codes a fixed, unambiguous shape (I vs 1, O vs 0). |
| D7 | Accents "never large fills" | Kept, and extended to a per-view rule (one, at most two) | Makes the rule testable in review. |

## Departures from glossgenius.md (inspiration)

| Took | Left | Why |
|---|---|---|
| Warm near-black instead of #000; flat cards; tint alternation instead of shadows; 1.5px control borders; one rationed accent | 96 to 144px display numerals in product UI; pill buttons; 0.8 line-height display; decorative gradient washes; illustration palette (coral, apricot, lavender) | GlossGenius sells to salon owners and performs confidence. Temenara's users want calm. Big stacked numerals are theatre; pills read as consumer marketing; gradients violate the paper reference. |

## Additions beyond the brief (Stage 1)

| # | Addition | Why |
|---|---|---|
| A1 | Named reference world (Cotswold-stone consulting-rooms front office) | PHILOSOPHY.md: a point, not a region. It carries the negative constraints for free. |
| A2 | `surface-risk`, `status-risk` as separate tokens | The risk stop must never borrow error styling; it has its own calm, opaque ground. |
| A3 | `accent-tint`, `highlight`, `selection` tokens | Selected nav, saved-just-now wash, and text selection all needed defined values. |
| A4 | `state-layer` colour + numeric opacities (6/10/12/16%) | Interaction states defined by number, not by hand-picked hover colours per component. |
| A5 | Worst-case glass legibility table | Glass is tested against black, white and both accents, not a pleasant photo. |
| A6 | `duration-instant` reserved for the risk stop | Encodes the product rule in the token set, so a builder cannot pick a "fast" animation for it. |
| A7 | Size-adjusted fallback face (`Instrument Sans Fallback`) | Prevents layout shift while the web font loads. |
| A8 | Increased-contrast themes swap shadows for solid 2 to 3px outlines | Shadows carry little information for low-vision users; outlines do. |
| A9 | Concentric radius rule with a 4px floor | Removes guesswork on nested corners. |

## Rules used to generate ramps

OKLCH, 11 steps (50 to 900). Lightness steps fixed: 97.2, 94.8, 91.5, 87.2, 78, 66.5, 55.5, 46, 37, 27, 21.5%. Chroma follows a half-sine bell peaking at step 400 to 500 (neutral max 0.012; clay and lamp 0.13; sage 0.07; slate 0.06), so the extremes stay quiet. Hue shifts linearly across the ramp (neutral 95° → 222°: warm paper at the light end, cool graphite at the dark end; clay 48° → 36°; lamp 85° → 70°), the way real pigments darken towards a deeper hue. All steps are inside sRGB; P3 values are not needed for these chromas and are noted as a future option.

Semantic values are picked from the ramps, then nudged where needed to hit a contrast target. Nudged values (marked in `tokens.json` usage only where relevant) are: `text-tertiary`, `border-strong`, `surface-tint`, and the brand anchors `ink`, `paper`, `clay`, `lamp`, kept exact for continuity with BRAND.md.

## Prose and tokens disagreements flagged

- **None open.** One resolved: BRAND.md described clay as a button fill ("paper on clay, 5.43:1") while also saying "accents only, never large fills". Resolved in favour of the scarcity rule (D5).
- **Format note, not a disagreement:** the design-system page cannot display a `motion` family, so motion is stored as `duration` and `easing` families in `tokens.json`, with full named-motion recipes in `tokens-reference.md` and the DTCG file.

## Stage 1 revisions (identity)

- Round 1: BRAND.md enclosure retired. Round 2: Coping (drystone wall) retired, as blocky and too close to house conventions. Round 3: **Tend** chosen from Tend, Sill and Fold.
- The endorsement "by DUSK Solutions" is now optional (legal and about pages only), and the product uses no DUSK mark, palette, type or icon conventions.

## Stage 2 and 3a additions

| # | Decision | Why |
|---|---|---|
| A10 | 69 topical icons, 1.75px stroke, round caps, open forms | Matches the mark's monoline, rounded drawing; 1.75 holds at 16px better than 2px and is lighter than 1.5px on paper. |
| A11 | Risk stop icon is a pause-octagon, not a warning triangle or exclamation | Communicates "stopped" without alarm. |
| A12 | No padlock or shield icons | Would imply "secure", a banned claim. |
| A13 | "Session" is a closed door, not a chair or couch | The couch is a banned therapy cliché; a closed door is the reference world. |
| A14 | Buttons use a currentColor state layer (+8% hover, +14% pressed) | One rule for every variant and theme, instead of hand-picked hover colours. |
| A15 | RiskStop hand-back needs a checkbox then a button | Satisfies "never one-click dismissible" without trapping the practitioner. |
| A16 | ClientCodeField warns on name-like text in caution, never error, never clears | Calm inline guidance per spec; red would shame and clearing would lose work. |
| A17 | Tabs underline is one of the accent's allowed uses | It marks "you are here", which is what the accent is for. |
