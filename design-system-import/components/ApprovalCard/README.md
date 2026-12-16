# ApprovalCard

The approve-before-action pattern. Every send, change or record update passes through it.

- **Anatomy:** pending badge ("Ready for you to check"), title, **exact-effect line** ("What this will do: …" naming recipients, amounts and what will not happen), optional detail, then Approve (verb + count), Edit first, Not now.
- **States:** pending, working (button loading "Sending"), done (tint card, tick, plain summary, Undo only if truly reversible), declined ("Left as it is. Nothing was sent."), error (InlineAlert inside, input kept).
- **Motion:** `item-resolve`: the card's height eases closed into the done row (240ms); reduced motion swaps instantly.
- **Never** a one-click "approve all" without listing each effect. Temenara never deletes, pays, moves money or submits to a tax authority, so those actions do not exist here.
- **Keyboard:** Tab through actions in order; focus moves to the done row's message after resolving. **ARIA:** done/declined use `role="status"`.
