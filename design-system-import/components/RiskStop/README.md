# RiskStop

Appears when a note or message mentions risk to a real person. It stops the flow and hands it back.

- **Instant and static:** no entry animation, no transition, no motion token but `duration-instant`. It is not glass, not a toast, not a dismissible banner.
- **Opaque** `surface-risk` with 2px `status-risk` border (3px CanvasText in forced colours), octagon pause icon, title "I've stopped here. This one is yours to handle today."
- **Never one-click dismissible.** Handing back needs a confirmation checkbox, then a button. After handing back, the client stays paused until the practitioner marks it handled.
- Says what Temenara did not do (drafted, sent, changed nothing). Gives no clinical advice.
- **ARIA:** `role="alert"` once on appearance; focus moves to its title. Esc does not close it.
