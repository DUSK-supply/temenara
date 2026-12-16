# Reveal

Section reveal on scroll: content rises 8px and fades in once (240ms, `ease-enter`). Uses CSS scroll-driven animation (`animation-timeline: view()`) where supported, IntersectionObserver otherwise.

- Marketing pages only, and only for sections below the fold. Never in the app, never on tables or forms, never twice.
- **Reduced motion:** content is simply there.
