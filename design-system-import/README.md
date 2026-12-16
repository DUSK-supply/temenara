# Temenara

> Practice admin for therapists, kept firmly outside the therapy room.

Temenara runs the business side of a solo or small therapy practice: waiting list, diary, invoices, month-end, tax preparation, renewals and CPD. It is a web app with a companion plugin, **Temenara for Claude**. By DUSK Solutions. In development.

This file is the brand book and the entry point for anyone, human or agent, building with the system. Read it first. The values live in `tokens.json`; the reasons live here.

## Overview

### The reference world

**The front office of a consulting-rooms practice in a converted Cotswold-stone townhouse, the kind found on any quiet street in Stroud, Cheltenham or Bath.**

You know the place. An engraved plate by the door lists the practitioners. Inside there is a small front office: a desk with an appointment ledger ruled in pencil, a wire tray of window envelopes, a box file for each month, a printed fee schedule pinned beside the kettle. Through the next door is the consulting room, and the front office never goes in there. Its whole job is to keep the paperwork out, so the room can stay what it is.

That is Temenara. *Temenos* is the Greek for a set-apart precinct; Jung used it for the protected space where therapy happens. Temenara is the front office that guards it. Everything in this system follows from that picture:

- **Paper, not screens.** The canvas is a warm off-white sheet, never pure white. Ink is a cool graphite, never pure black. Content sits flat on the page, separated by ruled hairlines and the slightly darker tint of a ledger's header row, the way a well-kept book is organised.
- **Held, not enclosed.** The mark is a single stroke that curls round to hold one seed, open at the top. Temenara holds the admin so the practitioner can tend the work. In the product this is literal: every send, change or record update stops at the threshold, shows exactly what it will do, and waits for the practitioner's yes.
- **A lamp in the window.** One warm accent, used rarely. In light mode it is *clay*, the colour of an old terracotta floor tile; in dark mode it is *lamp*, the amber of a desk light left on after the last client. It marks the one thing on a screen that matters most, and nothing else.
- **Quiet competence.** Type is a calm grotesque at reading sizes with modest steps between them. Motion is brief and mechanical, like a drawer closing. There is no seduction in it, because the reader is a clinician between sessions who wants the admin done and the screen closed.

### Audience and emotional response

Therapists, counsellors and psychotherapists in private practice, first in the UK, then the US, Canada, Australia and the EU. They are not technical, are short of time, and are rightly cautious about anything that touches clients.

The response we design for is **relief with no surprises**: *"that's handled, and nothing happened that I didn't agree to."* Not delight, not excitement. A practitioner should be able to open Temenara at 18:50 between a supervision call and supper, clear three invoices, and leave without their pulse changing.

### What the system deliberately avoids

Naming the reference already rules most of this out. A front-office ledger does not glow. The list exists because AI-generated software drifts towards these by default:

- **Wellness clichés.** No leaves, lotus, brains, heads, hands, hearts, speech bubbles, overlapping circles, sunrise gradients, sage-and-lilac pastels or "breathe" copy. Temenara is not a wellbeing app; it is admin that keeps out of the wellbeing.
- **SaaS dashboard theatre.** No hero metrics in 96px type inside the app, no gradient cards, no glowing charts, no confetti on paid invoices.
- **Alarm.** Nothing red and flashing. Even a risk stop is deep clay on a warm ground, static and steady, because a frightened user makes worse decisions.
- **Urgency and hype.** No countdowns, "act now", streaks or badges for using the product.
- **Claims of safety.** The interface never says Temenara is safe, secure, certified, approved, compliant or verified. It describes what it does ("uses client codes, never names").

## Principles

1. **Ask at the door.** Every action that sends, changes or records shows its exact effect in plain words and waits for an explicit yes. Temenara never deletes, pays, moves money or submits to a tax authority.
2. **Stop for people.** Any mention of risk to a real person stops the flow, instantly and without animation, and hands it back to the practitioner. The stop is never one-click dismissible.
3. **Codes, not names.** Examples, screenshots and copy use client codes (`IND-001`) and "Example Therapy Practice". Never client names.
4. **Flat content, floating chrome.** The page is paper. Only things you summon (menus, sheets, dialogs) lift off it.
5. **Scarcity makes meaning.** One accent, used once per view where possible. Its rarity is what lets it say "this one".
6. **Calm is accessible.** WCAG 2.2 AA is the floor in every theme and on every material, glass included. Status is never colour alone.

## Voice

Warm, plain and unhurried, in British English. Sentence case. Verb-phrase labels that name the outcome. No sales language, urgency or hype.

| Do | Don't |
|---|---|
| "Uses client codes, never names." | "Fully GDPR-compliant." |
| "Three invoices are ready for you to check." | "Boom! Invoices done!" |
| "This can wait until Monday." | "Act now before it's too late." |
| "I've stopped here. This one is yours to handle today." | "Risk detected. Escalating." |
| "Prepares your MTD figures for you to review and submit." | "Files your taxes automatically." |
| "Send 3 invoices" | "Submit" / "OK" |

Canonical terms: *client code*, *practitioner*, *review queue*, *ready for you to check*, *waiting list*, *diary*, *month-end*. Making Tax Digital and Self Assessment appear for UK users only.

## Identity

### The mark: Tend

A lowercase **t** drawn in one continuous stroke. The stem comes down, and instead of a hooked foot it curls round and up into an open bowl. Inside the bowl sits a single **seed** in the accent colour. The crossbar reaches out to the left only, like a gate standing open.

What it means: *temenos* is a set-apart, tended place. The stroke is the practitioner's attention, curving round to hold one thing safely: the seed is the work of the consulting room, which Temenara keeps the admin away from. The bowl is open at the top, so it holds without enclosing. Nothing in it is a block, a square, a wall or a box, and it shares no geometry with DUSK.

- Monoline on a 64-unit grid, stroke 7.5u, round caps and joins. Stem at x 25; bowl radius ~14.5u; the bowl ends at about two o'clock, leaving a clear opening.
- The seed (radius 5.2u) sits slightly above the bowl's centre, so it reads as held, not dropped.
- Stroke in `text-primary`; seed in `accent` (clay on light, lamp on dark). One-colour use is fine.
- At 16px the stroke is ~1.9px and the opening still reads. Clear space: one stroke width plus the seed's diameter on every side. Minimum: 16px for the icon; 120px wide for the horizontal lockup.
- **Don't** close the bowl, fill it, add a second seed, outline the stroke, put it in a circle, rotate it, or set it in a different weight.

Directions explored (`assets/Explorations/mark-directions.svg`); the enclosure and drystone marks are retired:

| Direction | Idea | Verdict |
|---|---|---|
| **A · Tend** | A t whose foot curls into an open bowl holding a seed | **Chosen.** Monogram and meaning in one stroke. Curved, ownable, not a block. Holds at 16px. |
| B · Sill | A round-arched doorway with a lamp in the arch | Rejected. Arches are common in property, church and wellness marks; at 16px it reads as the letter n. |
| C · Fold | A ribbon folding back to make a sheltered pocket | Rejected. Reads as the letter Z or a "sleep" glyph; the fold feels mechanical, not tended. |

**Originality check (documented, not legal clearance).** Compared by eye against SimplePractice, Jane, Cliniko, Power Diary, WriteUpp, Practice Better, Headway, Alma, TherapyNotes, Pabau and Halaxy, and the sector's usual vocabulary (leaves, heads, hands, hearts, lotus, speech bubbles, overlapping circles). None uses a monoline t curling into a bowl with an inner dot. Nearest generic forms: the Tumblr "t" (solid, no bowl) and "t + dot" app monograms; the open bowl and held seed distinguish Tend. Formal trademark clearance is separate.

### Wordmark

"temenara", lowercase, in **Instrument Serif** Regular, outlined to paths so no font ships with the logo. Lowercase echoes the mark's lowercase t and keeps the name soft-spoken: a practice, not a corporation.

- Tracking +0.006em, slightly open, like letters engraved on a plate.
- Kerning `te` −6, `ra` −6, `ar` −2 units, to even the repeated *a-r-a*.
- Regular weight only. The monoline mark and the fine serif share a quiet, drawn quality.
- Construction lines in `assets/Explorations/wordmark-construction.svg`.

### Lockups

All in `assets/Identity/`, as outlined SVG, ink (light ground) and reversed (dark ground) versions:

| Lockup | File | Rule |
|---|---|---|
| Horizontal | `lockup-horizontal-*` | Default. Mark height = 1.4 × cap height; gap = 0.42 × mark height. |
| Stacked | `lockup-stacked-*` | Square formats, splash, avatars with the name. |
| Icon only | `mark-*`, `icon-tile-*` | Under 120px wide, app icons, favicons. |
| temenara for Claude | `lockup-for-claude-*` | The plugin. "for Claude" in Instrument Sans Regular, `text-secondary`. |
| Endorsed | `lockup-endorsed-*` | "by DUSK Solutions" in Instrument Sans Regular at 30% of the wordmark size, `text-secondary`, aligned to the wordmark's left edge. Optional, for legal and about pages only. The product carries no DUSK mark, palette, type or icon conventions. |

Tinted use: the mark may sit on `surface-tint` or `accent-tint` in ink. Never put the full-colour mark on clay or lamp. Misuse examples arrive with Stage 2's specimen page.

## Colour

A single-ink-plus-accent system, in four modes: light, dark, increased-contrast light and increased-contrast dark. Ramps are generated by rule in OKLCH (see Design decisions), then the semantic layer picks from them and is the only layer components may use.

- **Paper** (`canvas` light, `#f5f4f2`) is the page. Warm, never pure white. Cards on it are white (`surface-base`), which reads as a fresh sheet laid on the desk.
- **Ink** (`text-primary`, `#1e2528`) carries type, icons, rules and the primary button. Cool graphite, never pure black.
- **Tint** (`surface-tint`) is the ledger's header row: alternating bands, wells, selected rows.
- **Clay** (`accent`, `#a4472e`) is the light-mode accent: the seed in the mark, the current step, one series in a chart, the focus ring's colour family. Scarce by rule: never a large fill, never more than once or twice per view, never on body text except links.
- **Lamp** (`accent`, `#e9b35a` in dark) is the dark-mode accent with the same job.
- **Status** colours (sage, lamp-amber, slate, deep clay) are calm, always paired with an icon and words, and live in tinted containers rather than loud fills.

The primary action is **ink on paper**, a black-and-white button, not a coloured one. Colour is saved for meaning.

## Typography

**Instrument Sans** (variable, 400 to 700) is the workhorse for all interface text. **Instrument Serif** appears only in the wordmark and in marketing display sizes, as the engraved door plate does: once, large, at the front. A system monospace carries client codes and code. All three are under the SIL Open Font License (Instrument Sans/Serif) or system-provided.

- Body is 16px/1.55 in the app, 18px/1.6 in long-form docs.
- Steps are modest: an app page title is 2× body, not 5×.
- Money and dates always use tabular, lining figures.
- Headings use `text-wrap: balance`; body uses `text-wrap: pretty`.
- No weights above 600 anywhere. No italics in UI except quoted client-code-free example text.
- **Focus words.** In headings and subtitles, set the one or two words that carry the feature or the notable fact more distinctly, so the eye lands on them: in Instrument Sans headings use SemiBold 600 against a Regular 400 line ("Invoices **ready for you to check**"); in Instrument Serif display lines, set the focus words in Instrument Serif *Italic* or switch them to Instrument Sans SemiBold. One focus phrase per heading, never the whole line, never colour alone (clay is not a substitute for weight). Screen readers get the plain sentence: use `<strong>` only when the emphasis is meaningful, otherwise a styled `<span>`.

## Space, shape and depth

A 4px base. Comfortable density by default; compact for tables and power users. Corners are softened, not rounded off: 10px on controls, 14px on cards, 20px on dialogs, with continuous (squircle) corners where the browser supports them. Content is flat; only summoned chrome floats, and only floating chrome may be glass. Full tables in **Foundations reference**.

## Do's and Don'ts

- **Do** make the primary button ink on paper. Colour on a button means something special, and almost nothing is.
- **Do** keep clay and lamp scarce. If two things on a screen are accent-coloured, one of them is wrong.
- **Do** show the exact effect before any action: "Send 3 invoices to IND-001, IND-004 and IND-009 by email."
- **Do** let a page end two-thirds of the way down. Empty paper is correct.
- **Do** use client codes in every example, mock, screenshot and test fixture.
- **Don't** use glass on tables, forms, content cards, decision dialogs or risk stops.
- **Don't** animate the risk stop, delay it, or give it a single dismiss button.
- **Don't** use pure white `#ffffff` as the page or pure black as text.
- **Don't** use Instrument Serif in the app UI, or any size of it under 36px.
- **Don't** use weight 700, all-caps headings, or more than one overline per section.
- **Don't** use pills for buttons. Pills are for switches, avatars and status dots.
- **Don't** say safe, secure, certified, approved, compliant or verified about Temenara.
- **Don't** draw leaves, brains, hands, hearts, speech bubbles or lotus flowers. Anywhere.

## Iconography

69 original icons in `icons/`, drawn for this product's actual tasks: diary, waiting list, invoices, month-end, tax preparation, renewals, CPD, policies, agents, connections, client codes, sessions, supervision, drift, read-only, risk stop and more. Sticker sheet: `assets/Icons/sticker-sheet.svg`.

- **Grid:** 24px with 2px padding (live area 20px); also used at 16, 20 and 32px, with the 1.75px stroke kept (1.5px at 16px).
- **Stroke:** 1.75px, round caps, round joins, 2px corner radius on rectangles, open forms where possible. Drawn in `currentColor` so they inherit text colour.
- **Optical alignment:** circles at r 8.5 to match 17px squares visually; arrows sit 0.5px off centre towards their direction.
- **Variants:** outline is the system default. Filled and duotone arrive in Stage 2b, generated from the same paths.
- **Groups:** Navigation, Actions, Status, Objects, Data, Files. Integration tiles use neutral tiles with text names; third-party logos are never redrawn.
- **Accessibility:** decorative icons get `aria-hidden`; an icon that is the only content gets a label (`role="img"` + `aria-label`, or the button's `aria-label`). Status icons always sit with words.
- **Files:** individual SVGs `icons/svg/*.svg`, sprite `icons/sprite.svg` (`<use href="#tmn-invoice">`), data `icons/icons.json`, and the `Icon` React component in the bundle.
- **Never:** couches, tissues, heads, brains, leaves, hands, hearts, speech bubbles, lotus, padlocks or shields (they imply "secure").

## Components

20 components in the bundle (`window.Temenara`), each with a live preview showing its states and a README with dimensions, states, keyboard map and ARIA pattern: Button, IconButton, TextField, ClientCodeField, Checkbox, Switch, SegmentedControl, Tabs, Badge, Card, StatBlock, InlineAlert, **ApprovalCard**, **RiskStop**, ReadyRow, Readiness, Table, Toast, EmptyState and Icon. The rest of the floor list (selects, combobox, date, dialogs, sheets, menus, command menu, navigation, data grid and more) follows in Stage 3b.

## Files for builders

| Need | File |
|---|---|
| Tokens as the page reads them | `tokens.json` |
| DTCG 2025.10 source (primitive → semantic → component) | `tokens/temenara.tokens.json` |
| CSS custom properties (`--tmn-*`, cascade layers, `light-dark()`, fallbacks, forced-colors) | `tokens/temenara.css` |
| Tailwind v4 theme | `tokens/tailwind-theme.css` |
| TypeScript token names | `tokens/temenara.tokens.d.ts` |
| Contrast, radius, elevation, shadow, motion tables | `tokens-reference.md` |
| Why each choice was made | `design-decisions.md` |
| Short version for skills (under 500 words) | `prompt-summary.md` |
| Logos, lockups, icon tiles | `assets/Identity/` |
| Fonts (woff2, OFL) | `fonts/` |
| Icons (SVG, sprite, JSON) | `icons/` |
| Components (bundle, CSS, types) | `components/` |

Naming: `category-role-state` in the page (`text-secondary`, `duration-enter`), `--tmn-*` in CSS, dotted paths in DTCG (`semantic.color.text-secondary`). Components alias semantic tokens and never primitives.

*Status: Stage 1 (identity, tokens) revised; Stage 2 (icons) and Stage 3a (core and domain components) delivered. Remaining: illustration and data-viz kit, the rest of the components, navigation, templates, states and the completeness audit.*
