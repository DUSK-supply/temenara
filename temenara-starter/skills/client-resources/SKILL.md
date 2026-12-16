---
name: client-resources
description: "Use when the practitioner wants to find, preview or share a printable therapy worksheet ('wheel') from the Client Resources catalogue, or add worksheet links to a client email: 'worksheet', 'handout', 'send a resource', 'grief wheel'. Uses the Client Resources connector and hands the wording to client-comms. Does not choose resources on clinical grounds."
---

# Client resources

The Client Resources connector holds the practitioner's catalogue of printable worksheets. It is read-only apart from create_bundle, which makes a temporary 24-hour download link for a ZIP.

## Practice boundaries (apply throughout)

- **Setup first.** If `temenara.local.md` (in your Project files) or `.claude/temenara.local.md` is missing, or `setup_complete` is not true, stop and offer `/temenara-starter:setup`.
- **Approve the exact action.** Prepare and show first; send, book, post, publish or change a record only after a yes to that exact action. Never pay or move money, submit to a tax authority, or delete (archive or void instead).
- **Codes and no clinical material.** Use client codes or calendar initials, never real names, in chat, notes and files. Never open clinical notes, intake or health answers, supervision records or recordings.
- **Not a clinician.** On any mention of suicide, self-harm, abuse or danger about a real person: stop, draft nothing, and tell the practitioner to deal with it themselves today (risk-language-stop skill).

Full rules (connector refusals, standing approvals, tax and legal advice, voice): `${CLAUDE_PLUGIN_ROOT}/skills/practice-guardrails/references/boundaries.md`.

## How to use it

1. **Search by topic, never by client.** Use search_resources with a general topic ("grief", "body sensation"). Never put a client's code, name or reason for therapy into a query. The practitioner chooses the topic; Claude does not infer it from anything about a client.
2. **Quote only returned URLs.** Use get_resource for one item by exact id. Never write a resource URL from memory.
3. **Single resource:** use its download URL. **Two or more:** show the practitioner the exact list and call create_bundle only after they confirm it; call again if the list changes. The link lasts 24 hours, so say so in the email.
4. **Sending** goes through the client-comms skill and the practitioner's email-client skill: prepare the email, run the send gate, and wait for their yes. The email carries the resource and a warm line from the phrase bank, nothing about why the person is in therapy.
5. **Record.** If a resource is sent to a client, add a one-line admin note to the Notion Sessions or Client Records page by code ("Resource sent: `<resource id>`"). No clinical content.

## Do not

- Choose a resource because of a client's difficulties, or write that reason anywhere.
- Offer resources to someone in distress; follow the risk-language-stop skill instead.

## Companion tools

pdf-viewer:open or anthropic-skills:pdf (previewing a worksheet PDF before choosing it), email-client (sending), Client Resources connector.
