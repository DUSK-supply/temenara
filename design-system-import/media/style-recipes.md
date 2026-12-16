# Media style recipes

The locked recipe for every generated image. Chosen 16 Dec 2026 from four style frames: **H3, light and wall**. Reuse these prompts verbatim, swapping only the [SUBJECT] clause, and pass the hero master of the same theme as the first reference image so every asset holds one look.

## Recipe A: Light and wall (locked)

**Model:** `gpt-image-2.6-sunburst`, 2K, quality medium (hero and large banners: 4K high). 16:9 generated; 4:3, 1:1, 4:5 and portrait cut in code from the master, with the subject kept right of centre.
**Reference:** first `imageUrls` entry = `tmn-hero-wall-16x9-light` (or `-dark`). Prompt opens "IMAGE 1 is the style reference: match its light, palette, texture and restraint; do not copy its composition."

**Light:**
> Editorial photograph: soft low morning daylight in a quiet Cotswold-stone house. [SUBJECT]. Smooth limewashed plaster and pale limestone, warm off-white tones, cool graphite shadow, desaturated, fine natural texture, large calm empty area on the left for type. 50mm lens, natural light only. Strictly no people, no hands, no plants, no flowers, no text, no letters, no numbers, no logos, no screens.

**Dark:**
> Editorial photograph at dusk: the same quiet Cotswold-stone house in deep cool graphite-blue evening shade, a soft pool of warm amber lamplight from an unseen lamp. [SUBJECT]. Low-key, desaturated, fine natural texture, large dark empty area on the left for type. Strictly no people, no hands, no plants, no visible lamp, no text, no letters, no numbers, no logos, no screens.

**Composition rules:** subject in the right 55%; left 45% kept quiet for type; one subject only; architecture and light as the hero, objects small and sparse; horizon and verticals true; never centred symmetry.

**Palette check:** dominant tones within paper `#f5f4f2`, stone `#ece9e4`, limestone, graphite `#1e2528`, night `#151a1c`; amber only as light (dark), terracotta at most one small object.

**Text over image:** measure worst-case contrast in the text zone. Below 4.5:1, apply `overlay-scrim-media` (light: paper at 55% as a left-to-right fade over the text zone; dark: night at 55%). Measured: hero light 4.59:1 (passes, scrim recommended for body text under 18px), hero dark 8.49:1.

## Rejected in the style round

| Frame | Why |
|---|---|
| H1 Threshold door | Too derelict and gloomy; reads as abandoned, not tended |
| H2 Window desk | Dried stems on the desk (plants banned) |
| F1 Letter tray | Potted plant and black letterbox bars |
| F3 Envelopes and dish | Flower sprigs (plants banned) |
| H4, F4, F2 | Good, kept as alternates for paper-led spot images; not the main recipe |

## Prompt log

| Asset | Model | Prompt | Credits |
|---|---|---|---|
| Drafts H1 to F4 (8) | picsart-sana-sprint-v1 | see build-plan batch 1 | 0 |
| Confirm frames (8) | gpt-image-2.6-sunburst 2K medium | as above, per frame | 16 |

| Batch 4 to 6 (16): safeguards ×4, headers ×4, backgrounds ×8 | gpt-image-2.6-sunburst 2K medium, H3 light/dark ref | Spaces, thresholds, reflections, views through openings; per-asset subject clauses in manifest purposes | 32 |

## Recipe A, spaces variant (batch 4 to 6)

Same light, palette and exclusions as Recipe A, with the subject clause describing a **space or relationship** rather than an object: enfilades of doorways, an archway joining rooms, a door ajar or closed with light at its edges, stairs, corridors, an open window to rooftops, a mirror reflecting an out-of-frame window. Vary the light direction per asset. Topical markers stay discreet (a blank card on a far sill, a bar of light stopping at a threshold).
