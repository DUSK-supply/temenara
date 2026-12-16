# Build plan

The remaining work, in order, with review gates. Each phase ends with a summary, design decisions and your approval before the next starts. Media generation runs under a hard cap of **500 Picsart credits** (balance on 15 Dec 2026: 500, plan refills 14 Jan 2027). Nothing is generated or exported for credits without a budget table you have approved.

## Picsart capability check (re-run 15 Dec 2026, after connecting the custom Picsart MCP)

Balance: **500 credits** (plan; refills 14 Jan 2027). Cap: **500, never exceeded.**

| Capability | Tool(s) in this session |
|---|---|
| Image, video, audio generation | `picsart_generate`, with `picsart_model_catalog` / `_show` / `_choose` / `_params`, `picsart_preflight` (free quotes), `picsart_job_status` |
| Background removal / replacement | `picsart_image_remove_bg`, `picsart_image_change_bg` |
| Enhancement / upscaling | `picsart_image_enhance`; video: `topaz-upscale-video`, `flux-video-upscale` via generate |
| Raster to SVG | `picsart_image_vectorize` |
| Video looks and relighting | `picsart_media_choose_video_effect`, `picsart_media_apply_video_effect` |
| Scenes, motion presets, text animations, captions, 3D | `picsart_scene_*` (incl. `_add_captions`, `_cut_parts`, `_export`, `_editor`, `_contact_sheet`) |
| Rights and provenance | `picsart_rights_record` |
| Hosting, Drive, assets | `picsart_upload_*`, `picsart_drive_*`, `picsart_asset_*` |
| Analysis | `picsart_media_probe` (free), `_video_stills`, `_describe_video` (charged), `_track_motion` |

### Models and measured prices (preflight, 15 Dec)

| Type | Model | Best for | Output | Credits |
|---|---|---|---|---|
| Image, draft | `picsart-sana-sprint-v1` | Fast composition tests | ratios to 2:1 | **0** |
| Image, draft | `seedream-5.0-flash` | Cheap tests with better texture | 1K to 2K | 1 |
| Image, final | `gpt-image-2.6-sunburst` | Most controllable, follows "no text, no people" reliably, takes reference images (up to 16) to hold a style | 1K/2K/4K, 16:9 4:3 1:1 3:2 9:16 | 2 (2K medium), 5 (4K high) |
| Image, alt final | `flux-3.1-image` | Photographic texture, wide ratio set incl. 4:5, 21:9 | up to 16MP | 2 (4MP) |
| Video, draft | `seedance-2.0-mini` | Cheap motion tests | 480p/720p | 10 (5 s, 480p) |
| Video, final | `seedance-2.5-flash` | Calm ambient loops, start-frame control | 480p/720p | 40 (8 s, 720p) |
| Video, alt | `kling-v4-flash` | Short micro-loops | n/a | 15 (5 s) |
| Video, premium | `seedance-2.5` | Not used: 144 credits for 8 s 1080p is too much of the cap | to 4K | 144 |
| Audio | `eleven-v4`, `seed-audio-1.5`, `kling-v2a` | Not used by default (no audio); proposed separately if ever wanted | | quoted on request |

**Choice:** drafts on SANA-Sprint (free), finals on GPT Image 2.6 Sunburst with the approved style frame passed as a reference image so every asset holds one look; hero at 4K high, the rest at 2K medium. Video: drafts on Seedance 2.0 Mini, finals on Seedance 2.5 Flash from an approved still as the start frame. Upscale only finals that need >2K.

### Budget (estimate; every batch is re-quoted before it runs)

| # | Batch | Tool / model | Qty | Est. credits | Running |
|---|---|---|---|---|---|
| 1 | Style frames: hero ×4, feature ×4 | SANA-Sprint | 8 | 0 | 0 |
| 1b | Style-frame confirm: 4 chosen candidates, light + dark | GPT Image 2.6, 2K medium | 8 | 16 | 16 |
| 2 | Landing hero master, light + dark (crops in code) | **Done: confirm frames H3 are already 2560×1440, reused** | 2 | 0 | 16 |
| 3 | Feature images ×7, light + dark (16:9; 4:3 cropped) | **Done** GPT Image 2.6, 2K medium, H3 as style ref | 14 | 28 | 44 |
| 4 | Safeguard compositions ×4 | **Done** GPT Image 2.6 | 4 | 8 | 52 |
| 5 | Page headers: pricing, docs, plugin, onboarding | **Done** GPT Image 2.6 | 4 | 8 | 60 |
| 6 | Banner, social, OG, cover, deck, store backgrounds (light + dark) | **Done** GPT Image 2.6 | 8 | 16 | 76 |
| 7 | Hero ambient loop: 2 drafts | Seedance 2.0 Mini, 480p 5 s | 2 | 20 | 106 |
| 8 | Hero ambient loop final, light + dark | Seedance 2.5 Flash, 720p 8 s | 2 | 80 | 186 |
| 9 | Feature micro-loops ×4 (the four strongest features) | Kling 4.0 Flash, 5 s | 4 | 60 | 246 |
| 10 | Edits: enhance/upscale, cutouts, vectorize (price shown at call) | image_enhance / remove_bg / vectorize | ~10 | 30 (reserve) | 276 |
| 11 | Scene exports: logo reveal, loading/success, section reveals, 15 to 30 s overview from real renders | scene_export | ~6 | 40 (reserve) | 316 |
| 12 | Contingency for rejects and re-rolls | any of the above | | 40 | **356** |

**Spent so far: 395 credits (images, hero loops, micro-loops, dark amber concept stills and loops, seasons loops). 105 remain. Code-built motion done (logo reveal, loader, success, reveal). Planned total now ≈ 346 of 500**, leaving ≈ 144 unallocated. Logo reveal, loading, success, empty states, error pages and all product images are built in code from the design system (0 credits). Empty-state and error illustrations stay code-drawn SVG.

## Phases

| Phase | Scope | Uses credits? | Gate |
|---|---|---|---|
| **3b** Components, rest of floor list | Select, combobox, multi-select, date and time, number/currency, textarea, file upload, search, radio, slider, stepper, chips/tags, avatar (initial codes), dialog, alert dialog, sheet (detents), drawer, popover, tooltip, menu, context menu, command menu, top nav, sidebar, tab bar, breadcrumbs, pagination, data grid (sort, filter, select, expand, resize, sticky, virtualised), calendar and diary views, waiting list with keyboard reorder, drift notification, savings calculator, connection card, permission explainer, plan and pricing, notification centre, activity log, timeline, theme switch, accordion, disclosure, code block, callout, kbd, key-value list, banner, skeleton, progress. Glass on floating chrome only. | No | Review previews |
| **2b** Icon variants | Filled and duotone variants generated from the outline paths; 16/20/32 optical sizes; integration tiles (neutral, text names) | No | Sticker sheet |
| **4a** Illustration language and data-viz kit | Code-drawn SVG illustration language from the Tend stroke (open bowls, thresholds, light, paper edges), empty states, onboarding, docs headers, 404/500/offline/maintenance, patterns and textures; data-viz palettes (categorical, sequential, diverging, colour-blind safe), axis, grid, tooltip, legend, annotation, sparkline, readiness, with text alternatives | No | Specimen pages, light and dark |
| **4b** Motion | Logo reveal (under 1s: stem draws, bowl curls, seed lands; CSS/SVG and Picsart scene), loading and success, skeleton, theme switch, live motion specimen page with reduced-motion toggle and timing inspector | Scene export only, quoted first | Scene editor, frame pair by frame pair |
| **5** Media asset library | See Media plan below | Yes, ≤500 total | Budget table, style frames, then each batch |
| **6** Navigation, flows, templates, states | All G1 to G4 templates, responsive, light and dark; flows with diagrams; every state (loading to RTL); product images rendered from real components | Device-frame finishing only, quoted | Template review |
| **7** Completeness audit | Component and template table (radius, border, shadow/flat, glass, motion token, states, themes, viewports, keyboard map, contrast verified); asset table for Part B and the media manifest; machine-readable index JSON | No | Final review |

## Media plan (Phase 5)

### Art direction (applies to every asset)

Quiet, warm daylight, desaturated and tactile, uncluttered, in the system palette (paper, ink, stone, clay, lamp). Subjects: workspaces, paper and surfaces, thresholds, doorways, windows, soft light, texture, still life, abstract enclosure and boundary forms. Light and dark variants wherever an image sits on a themed surface.

**Never:** people, faces, hands, clients, therapy rooms, couches, tissues, brains, heads, hearts, speech bubbles, leaves, lotus, stock clichés, other companies' logos or marks, gradients, glow, 3D renders, glass-morphism art, busy compositions, **any text in generated images**, fake product screenshots, or any claim that Temenara is safe, certified, approved, compliant, verified or secure.

### Manifest (to produce)

- **Hero and features:** landing hero (2560×1440 master; 16:9, 4:3, 1:1, 4:5, mobile portrait; light and dark); feature images for waiting list and diary, invoices and month-end, tax preparation, renewals and CPD, client communications, policies and drift, agents (16:9 and 4:3, light and dark); safeguard visuals (client codes, stops at risk, exact yes, things it never does) as abstract compositions; pricing, docs, plugin and onboarding headers; empty-state and error illustrations.
- **Banners and social:** website and announcement banner backgrounds, email header and footer, newsletter banner, social banners, OG 1200×630, cover 1280×640 (light/dark), slide backgrounds 16:9, store and marketplace listing images, documentation hero.
- **Product images (rendered, never generated):** hero product frame, feature cards, desktop/tablet/phone device frames, store screenshots, all from the real components with example data (IND-001, Example Therapy Practice). Picsart only for non-destructive finishing.
- **Motion:** logo reveal, hero ambient loop (6 to 10s, seamless, muted, no text), feature micro-loops (3 to 5s), section-reveal and transition clips, loading and success, 15 to 30s product overview from real renders with text-overlay captions. Each: poster, MP4 (H.264), WebM, poster as reduced-motion fallback, CSS/SVG version where practical. No audio unless proposed separately and approved. Nothing bounces, nothing flashes (≤3 flashes/s), respects reduced motion.
- **Vector:** approved illustrations as clean SVG themed with `--tmn-*`; transparent PNG/WebP cutouts where layering needs them.

### Media components (built into the system)

Hero (image, video, ambient-loop variants), feature image card, banner, announcement banner, media frame with caption, product frame, device frame, illustration slot, empty-state graphic, background texture, video player with captions and transcript, autoplay-muted loop, lightbox, logo reveal, skeleton and blur-up placeholder. Each with loading, loaded, error, offline, reduced-motion and no-permission states; responsive sources; aspect-ratio, radius and elevation tokens; focus and keyboard behaviour; light and dark.

### Technical requirements

- AVIF + WebP + JPEG fallback for photography; SVG for graphics; MP4 (H.264) + WebM for video; PNG only for transparency.
- Widths 480, 768, 1280, 1920, 2560 with `srcset`/`sizes` guidance, intrinsic dimensions, dominant-colour or blur-up placeholder. Budgets: hero ≤ ~200 KB web raster, loops ≤ ~1.5 MB.
- Alt text for every image (or marked decorative); captions and transcripts; poster for every video; load-failure fallback.
- Text over imagery: 4.5:1 against the worst-case region, with a documented scrim token (`overlay-scrim-media`, added in Phase 5 if needed).
- Naming `tmn-{category}-{subject}-{aspect}-{theme}-{size}.{ext}`. Manifest in JSON and a readable table: file, purpose, tool, model, prompt, seed/settings, dimensions, format, alt text, theme, credits, provenance (AI-generated, photographed or system-rendered), rights/disclosure flag.
- Prompt log and reusable **style recipes** stored in the system (`media/style-recipes.md`).

### Workflow and gates

1. **Budget table first** (asset, tool, model, quantity, estimated credits, running total against 500). Nothing runs until you approve it; any later batch needs its own approval and the running total can never exceed 500.
2. **Style frames:** 3 to 4 low-cost options for the hero and one feature image, shown in the system's hero and card components, light and dark. You choose a direction.
3. **Lock the style recipe** (prompt structure, palette guidance, composition rules, model, aspect handling).
4. **Batches by category:** hero and features → banners and social → motion → vector. After each: contact sheet, contrast report, file-size report, and a list of anything rejected (faces, text artefacts, clichés, off-palette colour) with the reason. Wait for approval.
5. **Finish:** media components, asset library, style recipes, manifest, usage and anti-usage guidance for builders and skills.

### Final media report will include

Approved budget, credits used and remaining against the cap; tools and models used and why; manifest with a contact sheet per category; anything not produced or needing a rights or disclosure check; a short "how to use this media library" note.
