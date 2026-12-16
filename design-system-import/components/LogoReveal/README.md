# LogoReveal

The Tend mark drawing itself, then the wordmark settling in. Total 720ms, no overshoot.

- **Timeline:** stem draws 0–480ms (`ease-enter`); crossbar draws 200–440ms; the seed grows from 0 to full 480–720ms; the wordmark rises 8px and fades in 360–720ms.
- **Where:** app launch, marketing hero first load, end card of videos. Once per session, never on route changes.
- **Reduced motion:** the finished lockup appears instantly.
- **ARIA:** `role="img"` with `aria-label="temenara"`; the animated parts are hidden.
- Video versions: `media/motion/tmn-logo-reveal-{light|dark}.mp4` / `.webm` for decks and social.
