# Contact audit checks

Run each check per Active client in Notion Clients; report differences by code and QuickBooks id only.

| # | Check | Source of truth |
| --- | --- | --- |
| 1 | Active Notion client has exactly one active QuickBooks customer (A, plus a sub-customer for B), except individuals billed on a couple's invoice | Notion Clients, with Notes holding the QuickBooks id |
| 2 | No active QuickBooks customer without an Active Notion row (test customers excepted, listed separately) | Notion |
| 3 | Company equals the code without A/B | Taxonomy |
| 4 | Display name is not a code, not blank; print-on-cheque name is not a code | Taxonomy |
| 5 | Notes match the template and agree with Notion on slot, frequency, room or Zoom, rate and RR | Notion |
| 6 | Payment method and the payment terms in the settings agree with Notion Payment method and Payment terms | Notion |
| 7 | Mobile holds any 07 or 447 number | Taxonomy |
| 8 | Fee code and Fee (£) agree with the rate in QuickBooks Notes | Fee schedule |
| 9 | Notion Calendar label agrees with the session calendar event titles for the next two weeks | Notion and calendar |
| 10 | Recurring templates exist only for current clients | QuickBooks |
| 11 | Suppliers: no supplier shares a name with an active customer; the supervisor has a Notion record | QuickBooks, Notion |
| 12 | Not verifiable by tools: Language and the six custom fields; list them for the practitioner | n/a |

Report counts before and after any fix, and the exact number of records checked.
