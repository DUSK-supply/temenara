# Interview protocol

Read by practice-setup. Rules first, then the module table, then resume examples.

## Rules

1. **Read before asking.** Start from the settings file, the practitioner's website (setup-researcher agent) and any document they point at (policies, contracts, brand sheet, accreditation letters). Never ask what these answer. Show each prefilled value as a proposal to confirm or correct, never as fact.
2. **One question at a time.** Use AskUserQuestion where a short list fits, default first. Otherwise plain text. Confirm each answer in one line.
3. **Skip rule.** Skip a module when every field it owns is neither `[PLACEHOLDER]` nor `[CONFIRM]`. Say it was skipped and why, in one line.
4. **Save as you go.** After each module write the settings file with `setup_complete: false`. The first write needs a yes to the exact path and to the whole file shown once. After that, show only the changed lines and save on a yes.
5. **Resume.** Resuming is running again: the skip rule finds the first gap. No extra state is stored.
6. **Unknowns stay visible.** Write `[CONFIRM]` or `[PLACEHOLDER]`, never a guess. Offer "ask me later" on any question.
7. **Budget.** Aim for 25 questions or fewer in a full run. Offer defaults for fees structure, rooms, week, safeguard switches and decisions.
8. **Privacy.** Never ask for client names, contact details, bank details, passwords or API keys. Examples use IDs only: `IND-000`, `CPL-000-A`, `CPL-000-B`. Refuse identifying client-code schemes.
9. **Risk language** stops setup and goes to the risk-language-stop skill.

## Modules

Each settings field belongs to exactly one module. Step numbers are those in practice-setup.

| Id | Module | Step | Fields owned | Skip when |
|---|---|---|---|---|
| M0 | Where you are working | new | `working_mode`, `project_plan` | `working_mode` set |
| M1 | Country and region | 1 | `country`, `region`, `currency`, `data_law`, `tax_module`, `vat_or_sales_tax_registered` | all set |
| M2 | Website and prefill | 2 | `website`, `practice_name`, `practitioner_name` | `website` set or declined |
| M3 | Modality and services | 3 | `modality`, `services` | both set |
| M4 | Qualifications, bodies, legal store | 4 | `ethics_bodies`, `legal_store`, `legal_store_path`, memberships table | all set |
| M5 | Systems and accounting | 5, 8 | `records_system`, `scheduling`, `email_sending`, `mailbox`, `video`, `forms`, `card_payments`, `accounting` | all set |
| M6 | Client ID taxonomy | 6 | `client_code_individual`, `client_code_couple`, `client_code_regex` | all set |
| M7 | Where the practice runs from | 7 | `storage`, `storage_root` | both set |
| M8 | Fees, rooms and the week | 9 | fees table, rooms, working pattern | table filled |
| M9 | Email domains and logo | 10 | `practice_domains`, `logo_url` | `practice_domains` set |
| M10 | Safeguard switches | 11 | `outward_actions`, `notion_writes`, `accounting_writes`, `private_files` | switches set |
| M11 | Decisions already made | 12 | Decisions section | answered or deferred |
| M12 | Journeys and blueprints (optional) | new | files, not fields | files exist or declined |

M0 and M12 are described in practice-setup. The brand and voice section of the file is filled in the post-save offers, not in a module.

## Resume examples

- Stopped after M5: the file has `setup_complete: false`, M1 to M5 filled. Running setup again says "Saved so far: country, website, modality, bodies, systems." and opens M6.
- Argument `fees` on a complete file: run M8 only, show the changed table rows, save on a yes.
- Practitioner offers `jsmith-ind` as a client code: refuse, explain codes keep clients unidentifiable, propose `IND-001`, write nothing identifying.

## M0 detail

1. Ask: "Are you working inside a Claude Project?" If unsure, say a Project has its own name and files panel and a plain chat does not.
2. Yes: `working_mode: project`. A connected folder the practitioner calls their one organised practice folder: `working_mode: folder`. Save `project_plan` as `master`, `suite` or `undecided` after the recommendation.
3. No: stop. Give the recommendation, then two exits. "I will set up a Project and come back": save nothing. "Continue here anyway": `working_mode: chat`.
4. Chat mode: warn once that the file cannot be saved and memory may not carry over. Run the interview. At the end show the whole file as one Markdown block and ask them to save it as `temenara.local.md` in a Project, folder or home folder, and paste it at the start of future chats. Practice actions stay paused until the file is present and complete.
5. Store nothing else from M0. The Project name and "What do you want to work on?" text belong to the practitioner.

## M12 detail

1. Journeys, in order: enquiry to first session; ongoing client cycle; practitioner year (only if asked). Default the first two.
2. At most six questions per journey, each prefilled from the settings and shown as a proposal: modality, services, fees, systems, notice and cancellation policy, how enquiries arrive.
3. Ask for pain points in the practitioner's own words, one at a time. Skip phases that do not apply, for example no waiting list.
4. Write `<journey>-map.md` and `<journey>-blueprint.md` to `Practice HQ/Journeys/` in the chosen store, never into the plugin. Header: `generated`, `from_settings_version`, `review_by`.
5. Personas are types ("individual adult client", "couple"), never real clients.

## After saving (full detail)

1. **Build the workspace** from `references/workspace-layouts.md`: the folder tree, or the Notion pages and databases, or both.
2. **Legal sources.** Offer the legal-sources skill to list or save each body's official documents. It is resumable.
3. **Brand and voice.** Offer to update the email templates' colours, fonts and sign-off from the brand details (email-client skill).
4. **Renewals.** Offer to add each membership's renewal to the renewals list (renewals skill).
5. **Routines.** Offer the catalogue in `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/routines.md`. None is turned on by default.
6. **Journeys and blueprints** (step 13), if skipped.
7. **Project recap**, if M0 recorded `working_mode: project` but the Project does not exist yet.
8. Finish with a short summary: what was saved, what was built, what is still `[PLACEHOLDER]` or `[CONFIRM]`, and that `/temenara-starter:practice-help` lists what the plugin can do.
