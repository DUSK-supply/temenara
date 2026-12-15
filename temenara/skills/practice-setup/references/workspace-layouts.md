# Workspace layouts

What setup offers to build once the settings file is saved (the guard allows building only after that). Show the layout first and build only with the practitioner's yes. Never move or rename anything that already exists: add alongside it, and list what was created.

## Local folder or cloud drive

Root: the folder the practitioner names (for example `~/Documents/Practice` or a folder inside their Google Drive, OneDrive, Dropbox or iCloud Drive sync folder). Folder names use codes only, never client names.

```text
Practice/
  00 Inbox/                    new files land here, then get filed
  01 Admin/                    policies, templates, insurance, registrations
  02 Clients/                  one folder per client code (IND-001, CPL-001), admin documents only
  03 Finance/                  one folder per tax year, exports, receipts
  04 Professional/             memberships, CPD and supervision log (own learning only)
  05 Compliance/               data protection, requests and incidents, retention reviews
  06 Website and marketing/    copy, images, brand
  07 Resources/                worksheets and handouts for clients
  99 Archive/                  nothing is deleted; old files move here
  README.md                    what goes where (written by setup)
```

- Clinical notes do not go in this tree. They stay in the practitioner's clinical notes tool, which is never connected.
- If the practitioner keeps restricted client records in a folder, suggest a name the guard already refuses to open, such as `Client_Records_RESTRICTED` or `Clinical_Notes`, so Claude can never read it by accident.
- Cloud drive: confirm the provider's data-processing terms suit health information under the practitioner's data law [CONFIRM]; the practitioner decides.

## Notion

Build the layout in `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/notion-map.md` in a teamspace the practitioner names (default "Practice HQ"):

1. Confirm the teamspace exists and the Notion connector can see it (a search).
2. Show the pages and databases to be created, with their fields.
3. With a yes, create the pages first, then each database with its fields and options, then the views. Each create is one approved step.
4. Add a Change Log row for the build.
5. Offer to list the database ids in the settings file's Systems section.

Real client names go only in Clients and Enquiries. If the practitioner's Notion plan or region does not suit health information under their data law, say so and let them choose [CONFIRM].

## A mix

Common mixes: Notion for enquiries, renewals and the knowledge base, with a local or cloud folder for documents and finance exports. Record which system holds what in the settings file's Systems table, so every skill knows where to look.
