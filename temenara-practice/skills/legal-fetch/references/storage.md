# Stores and folders

The practitioner's saved choice is `legal_store`, with `legal_store_path` where a path applies. Ask once, after the ethics bodies are known, and offer the default the setup already points to (a Project: `project`; a connected folder: `local_folder`; a Notion connection: `notion`).

| Store | How Claude writes | Notes |
|---|---|---|
| `project` | Write each copy as a Markdown file in the Project's files if possible. Otherwise present each file for the practitioner to add, and keep one line per document in Project memory (body, document, fetched date). | A cloud Project may not be writable. Say so and hand over the files. |
| `local_folder` | Write under the connected root: `Legal & Compliance/<folder>/<body>/`. | Needs a connected folder. Never write outside it. Show the path list first. |
| `notion` | Create or update rows in a "Legal sources" database through the Notion connector, following `${CLAUDE_PLUGIN_ROOT}/skills/notion-brain/references/notion-conventions.md`. Copy text goes in the page body. | Ask before creating the database. |
| `custom_folder` | As `local_folder`, at `legal_store_path` from the settings file. | Needs a connected folder that contains the path. |

Never claim a write that did not happen.

## Folders inside the store

- `Ethics and conduct/<body>/`: ethical framework, code of ethics, code of conduct
- `Complaints and discipline/<body>/`: complaints and fitness-to-practise procedures, sanctions
- `Registration and compliance/<body>/`: supervision, re-registration, safeguarding, service-user agreement, social media, CPD
- `Regulators and law/<country>/`: statutory regulators, data and records guidance
- `_sources/registry-snapshot.md`: registry rows used, with checked dates, plus any `unverified` rows added

In a Claude Project, these sit under the `04 Legal & Compliance` Project. These are public professional documents: no client names, client notes or clinical detail.
