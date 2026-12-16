# ReadyRow

One item in the review queue ("ready for you to check"). Icon disc, title with client code, meta line, optional tabular amount, one action.

- Rows separated by hairlines; text truncates with an ellipsis and the full text in the detail view. 50+ rows virtualise (`content-visibility:auto`).
- **ARIA:** inside `role="list"`; the row's action names the item ("Check invoice for IND-001").
