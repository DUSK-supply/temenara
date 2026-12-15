# Loop design (adapted from ai-native-os:design-a-loop)

Fill in every line before a routine is proposed.

| Part | Question | Practice rule |
| --- | --- | --- |
| Trigger | What starts it: a time (UK) or an event? | Times avoid 00:00 to 00:10 clashes with other routines |
| Scope | One job only | One routine, one output |
| Reads | Which connectors and views | Saved views, not broad searches; never clinical sources |
| Checks | What must be true before acting | Dates in the future, outside practice breaks, no [PLACEHOLDER], no duplicates (idempotency key or a log check) |
| Output | Report, draft, or approved routine send | Reports in counts and codes; drafts never sent |
| Human gate | Where the practitioner says yes | Anything outward that is not a named standing approval waits |
| On failure | What happens when a read fails or something is unclear | Stop, change nothing, report what the practitioner needs to do |
| Evidence | How we know it worked | A line in the thread, a Notion row, or a log entry |
| Review | When the routine itself is reviewed | Quarterly, in the systems check |

Questions to settle with the practitioner: the time, where the report goes (project thread, an internal email to contact@, or a Notion page), and whether a new standing approval is wanted.
