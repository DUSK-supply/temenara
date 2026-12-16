# Journey templates

Layouts for M12. Alignment diagrams are conversation tools: keep them rough and useful. Personas are types, never real clients. Examples use `IND-000` and `CPL-000-A` only.

## Default journeys and phases

1. **Enquiry to first session:** finding you, enquiry, waiting list or consultation, assessment and contract, first session.
2. **Ongoing client cycle:** booking, session, invoicing and payment, review, ending, aftercare and referral.
3. **Practitioner year (only if asked):** weekly rhythm, month end, renewals and CPD, tax year.

## File header (both files)

```
---
generated: "YYYY-MM-DD"
from_settings_version: 2
review_by: "YYYY-MM-DD"
journey: "enquiry-to-first-session"
---
```

## Journey map

Persona: [type, for example "individual adult client, IND-000 style"].

| Phase | Client actions | Thoughts and feelings | Pain points | Opportunities |
|---|---|---|---|---|
| [phase] | [what the client does] | [in the practitioner's words] | [what goes wrong] | [what could help] |

## Service blueprint

One column per phase. Rows are swimlanes, top to bottom.

| Lane | [phase 1] | [phase 2] |
|---|---|---|
| Client actions | | |
| Frontstage (what the client sees) | | |
| Line of visibility | | |
| Backstage (practitioner actions) | | |
| Support (systems and connectors) | | |
| Temenara skills | | |

## Skills lane: where to link

Link each backstage step to a real skill. Starter skills: `waiting-list`, `waitlist-review`, `consultation-options`, `new-client`, `client-comms`, `email-client`, `open-slots`, `match-slot`, `client-lifecycle`, `client-resources`, `ending-client`, `referral-draft`, `referrals-out`, `renewals`, `cpd-check`, `weekly-rhythm`. Skills in the Practice plugin (name them only when it is installed): `monthly-invoicing`, `month-end-close`, `renewals-compliance`, `year-end-pack`. If no skill fits, write "none yet".
