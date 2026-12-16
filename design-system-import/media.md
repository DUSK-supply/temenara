# Media library

AI-generated photography for marketing surfaces, made with the Picsart connector under a 500-credit cap. All product imagery is rendered from real components, never generated. Recipe and prompts: `media/style-recipes.md`. Full machine-readable manifest: `media/manifest.json`.

**Credits:** 395 spent of 500 (images 76, loop test 55, hero dark 40, micro-loops 60, dark amber stills 14, scene loops 60, seasons loops 90). 105 remain against the cap.

## Using the images

- Files: `media/web/` holds the 1920 px set of every crop (AVIF, WebP, JPEG). The full responsive set (480, 768, 1280, 1920, 2560 wherever the crop allows; 474 files) ships as `temenara-media-batch3.zip` for your CDN, same names: `tmn-{category}-{subject}-{aspect}-{theme}-{width}.{ext}`. Hero also has 1x1, 4x5 and 9x16 crops.
- Serve with `<picture>`: AVIF, then WebP, then JPEG; `sizes="(min-width: 1200px) 1200px, 100vw"` for heroes, `sizes="(min-width: 768px) 50vw, 100vw"` for feature cards. Always set `width="2560" height="1440"` (or the crop's ratio) to stop layout shift, and use the `dominant_colour` as the placeholder background.
- Swap light and dark with `<source media="(prefers-color-scheme: dark)">` or by theme attribute.
- Text goes on the left 45%. Light images sit at 4.59 to 5.23:1 for ink text: fine for headings, apply `overlay-scrim-media` under body text smaller than 18px. Dark images are 9:1 or better.
- Alt text is in the manifest. On marketing pages where the headline carries the meaning, mark the image decorative (`alt=""`).
- **Never** put product UI, numbers or claims into these images, crop out the subject, or tint them with the accent.

## Contact sheet and report (batch 3)

| Asset | Theme | Worst text contrast | 1920 AVIF / WebP / JPEG (KB) | Dominant |
|---|---|---|---|---|
| tmn-feature-agents-16x9-dark | dark | 10.19:1 | 34 / 43 / 105 | `#413933` |
| tmn-feature-agents-16x9-light | light | 5.07:1 | 50 / 53 / 155 | `#a99379` |
| tmn-feature-comms-16x9-dark | dark | 9.97:1 | 29 / 34 / 95 | `#3c3935` |
| tmn-feature-comms-16x9-light | light | 4.93:1 | 52 / 56 / 160 | `#ae9b83` |
| tmn-feature-diary-16x9-dark | dark | 9.15:1 | 35 / 40 / 112 | `#463d35` |
| tmn-feature-diary-16x9-light | light | 4.66:1 | 59 / 61 / 174 | `#ab977f` |
| tmn-feature-invoices-16x9-dark | dark | 9.95:1 | 32 / 41 / 106 | `#3c3835` |
| tmn-feature-invoices-16x9-light | light | 5.11:1 | 62 / 69 / 180 | `#ae9a81` |
| tmn-feature-policies-16x9-dark | dark | 9.13:1 | 31 / 30 / 101 | `#51473d` |
| tmn-feature-policies-16x9-light | light | 4.96:1 | 51 / 39 / 146 | `#b5a38b` |
| tmn-feature-renewals-16x9-dark | dark | 9.31:1 | 27 / 34 / 95 | `#423c36` |
| tmn-feature-renewals-16x9-light | light | 4.59:1 | 57 / 64 / 164 | `#a9967e` |
| tmn-feature-tax-16x9-dark | dark | 9.98:1 | 28 / 31 / 93 | `#413b35` |
| tmn-feature-tax-16x9-light | light | 5.23:1 | 50 / 50 / 153 | `#ae9a81` |
| tmn-hero-wall-16x9-dark | dark | 9.2:1 | 27 / 28 / 92 | `#48403b` |
| tmn-hero-wall-16x9-light | light | 4.63:1 | 54 / 59 / 166 | `#a89884` |

Rejected in this batch: none. Earlier rejects are listed in the style recipes.

## Provenance and rights

Every image here is **AI-generated** (Picsart, GPT Image 2.6 Sunburst). They show no people, no third-party marks and no text. Before publishing, check the disclosure rules of each platform you post to, and keep the manifest with the files.

## Batch 4 to 6: safeguards, headers, backgrounds

Direction from review: avoid objects, prefer spaces, thresholds, reflections and views through openings, with varied directional light and discreet topical markers. Exact crops added: banners 3:1 (2560×853), announcement 8:1 (2560×320), email 3:1 (1200×400), social 3:1 (1500×500) and 4:1 (1584×396), Open Graph 1200×630, cover 1280×640. Full responsive set: `temenara-media-batch4-6.zip` (462 files).

| Asset | Theme | Worst text contrast (left zone) | 1920 AVIF / WebP / JPEG (KB) | Scrim |
|---|---|---|---|---|
| tmn-bg-announcement-16x9-light | light | 5.04:1 | 41 / 30 / 133 | not needed |
| tmn-bg-banner-16x9-dark | dark | 9.32:1 | 18 / 17 / 68 | not needed |
| tmn-bg-banner-16x9-light | light | 5.93:1 | 22 / 16 / 93 | not needed |
| tmn-bg-cover-16x9-dark | dark | 9.11:1 | 29 / 33 / 102 | not needed |
| tmn-bg-cover-16x9-light | light | 4.72:1 | 46 / 46 / 146 | recommended for text under 18px |
| tmn-bg-email-16x9-light | light | 4.93:1 | 41 / 38 / 133 | recommended for text under 18px |
| tmn-bg-slides-16x9-light | light | 7.16:1 | 20 / 14 / 88 | not needed |
| tmn-bg-social-16x9-light | light | 5.15:1 | 64 / 77 / 190 | not needed |
| tmn-header-docs-16x9-light | light | 4.88:1 | 58 / 61 / 171 | recommended for text under 18px |
| tmn-header-onboarding-16x9-light | light | 5.07:1 | 57 / 64 / 169 | not needed |
| tmn-header-plugin-16x9-light | light | 3.51:1 | 51 / 55 / 153 | required for text on the left (or set text on the right / outside the image) |
| tmn-header-pricing-16x9-light | light | 4.78:1 | 57 / 56 / 163 | recommended for text under 18px |
| tmn-safeguard-codes-16x9-light | light | 2.72:1 | 53 / 57 / 163 | required for text on the left (or set text on the right / outside the image) |
| tmn-safeguard-exact-yes-16x9-light | light | 1.07:1 | 48 / 58 / 163 | required for text on the left (or set text on the right / outside the image) |
| tmn-safeguard-never-16x9-dark | dark | 8.95:1 | 18 / 19 / 81 | not needed |
| tmn-safeguard-stop-16x9-dark | dark | 10.09:1 | 24 / 24 / 84 | not needed |

**Flags:** `safeguard-exact-yes` (1.07:1), `safeguard-codes` (2.72:1) and `header-plugin` (3.51:1) have their subject on the left, so text must sit on the right, outside the image, or over `overlay-scrim-media`. `bg-announcement` came back as wall light rather than the floor reflection briefed; usable, but close to `bg-banner-light`: a candidate to vary later. No rejects.

## Motion: ambient loops

Files in `media/motion/`: `tmn-loop-{subject}-{theme}.mp4` (H.264, muted, faststart), `.webm` (VP9) and `-poster.jpg` (first frame, identical to the last, so the loop and the poster match).

| Loop | Model | Seam (first vs last frame) | Flash check | MP4 / WebM (KB) | Status |
|---|---|---|---|---|---|
| tmn-loop-feature-comms-light | wan-2.7-i2v | 3.07 | pass | 319 / 154 | approved |
| tmn-loop-feature-diary-light | wan-2.7-i2v | 3.75 | pass | 351 / 191 | approved |
| tmn-loop-feature-invoices-light | wan-2.7-i2v | 3.94 | pass | 513 / 244 | approved |
| tmn-loop-feature-policies-light | wan-2.7-i2v | 3.91 | pass | 428 / 148 | REJECTED: sheet curls off the wall; use the still |
| tmn-loop-hero-seed-dark | seedance-2.5-flash | 1.34 | pass | 504 / 80 | approved |
| tmn-loop-hero-seed-light | seedance-2.5-flash | 1.73 | pass | 743 / 204 | approved |
| tmn-loop-hero-wan-light | wan-2.7-i2v | 3.94 | pass | 444 / 198 | test only: seam 3.9, superseded by Seedance |
| tmn-loop-hero-wildcard-text-dark | local compositing (Pillow + ffmpeg), Instrument Serif / Instrument Sans | 1.37 | pass | 717 / 178 | approved |
| tmn-loop-hero-wildcard-text-light | local compositing (Pillow + ffmpeg), Instrument Serif / Instrument Sans | 1.91 | pass | 892 / 325 | approved |

**Usage**

```html
<video class="tmn-loop" autoplay muted loop playsinline preload="none"
  poster="media/motion/tmn-loop-hero-seed-light-poster.jpg" aria-hidden="true">
  <source src="media/motion/tmn-loop-hero-seed-light.webm" type="video/webm">
  <source src="media/motion/tmn-loop-hero-seed-light.mp4" type="video/mp4">
</video>
```

- Loops are decoration: `aria-hidden="true"`, no controls, no audio, and the headline lives in HTML over them, never baked in (the wildcard is the one exception, for social and decks where HTML text is impossible).
- `@media (prefers-reduced-motion: reduce)` and `prefers-reduced-data`: do not load the video; show the poster (a `<picture>` of the matching still).
- Pause when off screen (IntersectionObserver) and give a visible pause control if the loop runs longer than 5 seconds next to reading content (WCAG 2.2.2).
- Budgets met: every loop under 1.5 MB as MP4, under 350 KB as WebM.

**Wildcard:** `tmn-loop-hero-wildcard-text-{light|dark}` sets the headline over the Seedance loop in the system's own type, with the focus word **outside** in Instrument Sans SemiBold against Instrument Serif. Words rise 10px and fade in on a 0.35s stagger, hold, then fade out before the loop point so the seam stays clean. Built in code at 0 credits, so the copy can be changed and re-rendered for free.

**Rejected:** `feature-policies` (the pinned sheet curls off the wall). Re-roll for 15 credits or use the still.

## Dark amber concept loops (preferred direction)

Your preferred direction: graphite-blue darkness with warm amber light. Use these on dark surfaces, as hero alternates, on section dividers, for social and decks. Each one: a GPT Image 2.6 still, then a Wan 2.7 loop with that still as both first and last frame. All are muted and pass the flash check.

| Loop | Length | Seam | MP4 / WebM (KB) | Note |
|---|---|---|---|---|
| tmn-loop-desert-dark | 5 s | 2.04 | 159 / 54 | approved; a small bright flare flickers on one crest mid-loop |
| tmn-loop-clouds-dark | 5 s | 1.59 | 148 / 53 | approved |
| tmn-loop-lake-dark | 5 s | 1.99 | 241 / 143 | approved |
| tmn-loop-forest-dark | 5 s | 1.38 | 446 / 162 | approved; light shafts swell strongly mid-loop (no flash) |
| tmn-loop-seasons-valley-dark | 10 s | 2.38 | 883 / 680 | approved with flag: a small pale shape appears in summer; greens graded down |
| tmn-loop-seasons-tree-dark | 10 s | 2.69 | 830 / 631 | approved: strongest seasons loop |
| tmn-loop-seasons-wood-dark | 10 s | 2.31 | 1218 / 899 | approved with flag: sky brightens to daytime blue mid-loop; greens graded down |

Seasons loops pass through a whole year in ten seconds and return to winter. Video models push spring and summer to saturated green, so they're graded down (saturation 0.72, a slight warm shift) to stay in palette. **Use the tree first**; the valley and wood work as alternates.

## Code-built motion

| Asset | Where | Cost |
|---|---|---|
| `LogoReveal` component, plus `media/motion/tmn-logo-reveal-{light,dark}.mp4/.webm/-poster.jpg` | App launch, hero first load, video end cards | 0 |
| `Loader` component (the Tend stroke traces, the seed holds still) | Unknown waits over ~400ms | 0 |
| `SuccessMark` component (circle draws, then the tick) | Done states, toasts | 0 |
| `Reveal` component (scroll-driven, IntersectionObserver fallback) | Marketing sections below the fold | 0 |

All four respect `prefers-reduced-motion` and are driven by the motion tokens.
