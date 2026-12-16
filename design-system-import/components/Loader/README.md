# Loader

Indeterminate loading: the Tend stroke traces and releases on a 1.6s cycle with the seed held still. Always paired with words.

- Use only when the wait is unknown and over ~400ms; prefer skeletons for content and the Readiness bar for known progress.
- **Reduced motion:** the stroke is shown whole and still; the words carry the state.
- **ARIA:** `role="status"`, polite; the label says what is loading ("Preparing month-end").
- This is the one looping animation the system allows, and only while something is genuinely loading.
