# Connectors

Temenara Practice uses the same connectors as Temenara Starter. The full guide, with the guard for every category, is in the Starter plugin's `CONNECTORS.md`. Install `temenara-starter` first.

## The ones Practice leans on

| Category | Used for | Guard |
| --- | --- | --- |
| Accounting | Invoices, contacts, reports, bank feed, month end, tax figures | Reads silent. Draft invoices and contact changes ask. Deletes, bill payments and transfers refused. |
| Payments | Card payouts and fees, for the books | Reads silent. Charges, refunds and subscriptions refused. |
| Practice management | Optional mirror of diary and clients | Reads only. |
| Records and notes | Wait list, renewals, policies, change log | Reads silent. Writes ask. Deletes refused. |
| Calendar and email | Capacity scans, reminders, client emails | Reads silent. Every send asks and gets the email review. |
| Tax | Deadlines and readiness (UK module) | Reads silent. Submissions to any tax authority refused. |
| Legal and compliance sources | Official ethics, complaints and compliance pages | Read-only. Read from the official pages. |

## How to connect

Add your own `[accounting connector]`, `[calendar connector]` and so on in Claude (Settings, then Connectors) and sign in in the vendor's window. This plugin never asks for passwords, API keys or tokens. Vendors for each category are listed in the Starter plugin's connector routing file.
