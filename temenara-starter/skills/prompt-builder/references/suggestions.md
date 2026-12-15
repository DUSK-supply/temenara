# Suggestions
Read this when the practitioner asks what would help their practice next, or `suggest-tools` runs.

## Inputs (profile keys)
`country`, `region`, `modality`, `services`, `ethics_bodies`, `accounting`, `scheduling`, `email_sending`, `storage`, `records_system`, `video`, `forms`, `card_payments`, `legal_store`, and whether the practice is solo or a group.

## Method

1. Build a need list from the table below. Each need names the profile fact behind it.
2. Compare each need with the tool list (`manifest-sources.md`). Mark it covered, partly covered or a gap.
3. For gaps, search only what you can see: your own skills and plugin listing, and the connector directory through the tools you hold (`SearchPlugins`, `SearchSkills`, `SuggestConnectors` where present). Use generic search words ("UK bookkeeping connector"), never practice details.
4. For each suggestion say: what it would do for the practice, the profile fact that prompted it, its status (`found in the directory on <date>` or `not confirmed, search for "<words>"`), what it would read or write, and the privacy question to ask first.
5. Never name a plugin, skill or connector from memory as if it exists. Never install anything. Link the directory and leave installing to the practitioner.
6. Show at most six, ranked by effort saved, lowest risk first. If nothing was found, say so plainly.

## Need table (a prompt to check, never a claim)

| Profile fact | Need | Look for |
|---|---|---|
| `country: UK` and `tax_module: uk-mtd-sa` | MTD and Self Assessment preparation | The accounting connector the practice uses; `/temenara-practice:tax-mtd-self-assessment` covers preparation on the Practice plan |
| `accounting` set, no matching connector seen | Read-only bookkeeping access | That vendor's connector in the directory |
| `scheduling` or `video` set, not seen | Diary and video links | That vendor's connector |
| `ethics_bodies` set, `legal_store` not set | Saved ethics and compliance documents | `legal-sources` (this plugin) |
| `storage: notion` | Practice knowledge base | The Notion connector; the `notion-brain` skill |
| `services` includes couples or psychosexual | Referral wording and resources | `referral-draft`, `client-resources` (this plugin) |
| Solo, no supervision log skill seen | CPD and supervision hours | `cpd-check` (this plugin) before anything external |
| `country` outside the UK | Local tax, data law, body registry | The `legal-sources` registry for that country; say where it has gaps |
| `modality` and `ethics_bodies` | CPD providers, accreditation reminders | Official body CPD pages from the registry; recommend no vendor |
| Group practice | Shared diary and room booking | A calendar connector with a shared view |

## Honesty
Suggestions come from profile facts held locally. Search words never include names, codes or fees. A suggestion is a pointer to check, not an endorsement.
