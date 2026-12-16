# SuccessMark

Confirmation that an approved action finished: the circle draws (240ms) and the tick follows (180ms, from 200ms). Words always say what happened.

- Used inside ApprovalCard's done state and toasts. No confetti, no bounce, no sound by default.
- **Reduced motion:** drawn instantly. **ARIA:** `role="status"`.
