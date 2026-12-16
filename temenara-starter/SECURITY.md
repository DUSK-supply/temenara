# Security

Temenara's safeguards are written as instructions in its skills and policy files (`config/`). If you find a way round one, for example a delete, payment, tax submission or send that is not refused or asked about, or a clinical source the guard lets Claude read, please report it privately.

Email [support@dusk.solutions](mailto:support@dusk.solutions) with "Temenara security" in the subject. Describe the steps and the tool call involved. Please do not include client names, contact details or clinical content.

We aim to reply within five working days. Fixes ship as a new version with a note in the README change history.

## What leaves your machine

The plugin ships no hooks or scripts. Its `.mcp.json` names one remote server, the Temenara connector, which uses OAuth and holds no key in any file. Nothing is sent to it until you connect it in Claude. After that, a tool call carries only the IDs, dates and amounts that tool's schema allows, never client names or notes, and Temenara stores none of it.
