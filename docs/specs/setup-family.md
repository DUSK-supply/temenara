# Design: setup family (D-08, enhancements 13.2 and 13.4)

Status: design for T11 and T12 (Sonnet builds). Author: T10 (Opus). Date: 15 Dec 2026.
Brainstorming was self-directed: the brief, the report, the existing skills and `docs/specs/legal-fetch.md` stood in for the conversation. Every call below is reversible and is listed in section 9 for the decision log.
Read first: `temenara/skills/setup/SKILL.md`, `temenara/skills/practice-setup/SKILL.md`, `temenara/skills/practice-profile/SKILL.md`, `docs/specs/legal-fetch.md`, `docs/specs/size-budget.md`.

## 0. Answer

- **D-08 resolved: keep three skills, give each one job.** `setup` is the only entry point and a short router. `practice-setup` is the interview engine and the only writer of the profile. `practice-profile` is read-only lookup. No merge, no rename: `/temenara:setup` stays the command, and no other skill's links break.
- **13.4:** the first-run interview is a resumable, module-by-module flow driven by what the profile already holds. It replaces the session-start hook. It ends by saving the profile, then optionally builds journey maps and service blueprints as Markdown.
- **13.2:** setup checks where the practitioner is working before the interview. Outside a Claude Project it stops and recommends one (name, "What do you want to work on?" answer, Claude-only or one local root folder, context docs, one master project or a suite of seven). They can choose to continue anyway.
- **13.1:** legal fetch stays as designed in `legal-fetch.md`. Setup asks one question (`legal_store`) in the qualifications module and offers the fetch after saving. It never runs inside the interview.
- **Packaging:** everything here is **core** (`temenara`). About 13.6 KiB added, under the 14 KiB cap in `size-budget.md`. Only the visual rendering of journey maps is studio material (section 6).
- **Settings live in the practice profile, not `userConfig`.** Cowork ignores `userConfig`, so nothing in this family depends on it.

## 1. D-08: roles of the three skills

| Skill | Job | Writes the profile | Size target |
|---|---|---|---|
| `setup` | Entry point for `/temenara:setup [part]`. Reads state, picks one of five routes (section 2.1), hands over. Holds the first-run instruction that replaces the session-start hook. | No | 2.4 KiB (now 0.9) |
| `practice-setup` | Interview engine: modules, saving, resuming, post-save offers. | Yes, the only skill that does | 9.6 KiB (now 9.1) |
| `practice-profile` | Look up practice facts. Finds the profile. Offers `/temenara:setup` when it is missing. | No | 4.4 KiB, small edit |

Rules that stop the overlap returning:
1. Any request to set up, change or resume goes to `setup`. `setup` never asks interview questions itself.
2. `practice-setup` is only ever entered through `setup`. Its description keeps its triggers (so Claude can route to it when asked "update my fees") but its first line says: if invoked directly, run the `setup` routing first.
3. `practice-profile` never writes. Where it finds a missing value it names the value and offers `/temenara:setup <part>`.
4. The session-start rule already lives in `practice-guardrails/references/guardrails.md` section 1 and in `practice-profile` ("Session start"). Keep both. Add the same one-line instruction as the first line of `setup`. Never claim it runs automatically.

## 2. 13.4: adaptive first-run interview

### 2.1 Routing in `setup` (first instruction in the skill)

1. Find the profile with the lookup order in section 5.1.
2. Choose the route:

| State | Route |
|---|---|
| Argument given (`fees`, `accounting`, `legal`, `journeys`) | Run that module only (section 2.3). Show the changed lines. Save after a yes. |
| No profile, working place not yet checked | Run module M0 (section 4). |
| No profile, place settled | Full interview from M1. |
| Profile exists, `setup_complete: false` | Resume at the first module with an empty field. Say what is already saved. |
| Profile complete | One-line summary per module, ask which to change. Then offer anything not done: legal fetch, journeys, routines. |

3. Hand over to `practice-setup` with the route and the module id. Say in two lines what will happen: about fifteen minutes, nothing leaves the profile file without a yes, no client details, can pause and resume.

### 2.2 Interview rules (cold-start pattern)

Borrowed from the cold-start interview approach: read what exists first, then ask only for gaps.

1. **Read before asking.** Start from the profile, the practitioner's website (via the `setup-researcher` agent, already specified) and any documents they point at (policies, contracts, brand sheet, accreditation letters). Never ask what these answer. Show each prefilled value as a proposal to confirm or correct, never as fact.
2. **One question at a time.** Use `AskUserQuestion` where a short list fits, default first. Otherwise plain text. Confirm each answer back in one line.
3. **Skip rule.** A module is skipped when every field it owns is neither `[PLACEHOLDER]` nor `[CONFIRM]`. State that it was skipped and why, in one line.
4. **Save as you go.** After each module, write the profile with `setup_complete: false`. The first write needs a yes to the exact file path and to the whole file shown once. After that, show only the changed lines and save on a yes.
5. **Resume.** Resuming is the same as running again: the skip rule finds the first gap. No extra state is stored.
6. **Unknowns stay visible.** Write `[CONFIRM]` or `[PLACEHOLDER]`, never a guess. Offer "ask me later" on any question.
7. **Question budget.** Aim for 25 or fewer questions in a full run. Offer defaults for fees structure, rooms, week, safeguard switches and decisions.
8. **Privacy.** Never ask for client names, contact details, bank details, passwords or API keys. Client examples use IDs only (`IND-000`, `CPL-000-A`, `CPL-000-B`). Refuse identifying client-code schemes as today.
9. **Risk language** stops setup and goes to `risk-language-stop`, as today.

### 2.3 Modules

Fields are those in `settings-template.md`. New fields are marked **new**. Existing step numbers refer to the current `practice-setup` steps, so T11 reorders and does not rewrite them.

| Id | Module | Existing step | Fields owned | Skip when |
|---|---|---|---|---|
| M0 | Where you are working | new | `working_mode`, `project_plan` (**new**) | `working_mode` set |
| M1 | Country and region | 1 | `country`, `region`, `currency`, `data_law`, `tax_module` | all set |
| M2 | Website and prefill | 2 | `website`, prefilled values for M3 to M8 | `website` set or declined |
| M3 | Modality and services | 3 | `modality`, `services` | both set |
| M4 | Qualifications, bodies, legal store | 4 | `ethics_bodies`, `legal_store`, `legal_store_path` (**new**) | all set |
| M5 | Current systems and accounting | 5, 8 | `records_system`, `scheduling`, `email_sending`, `mailbox`, `video`, `accounting` | all set |
| M6 | Client ID taxonomy | 6 | `client_code_*`, `client_code_regex` | all set |
| M7 | Where the practice runs from | 7 | `storage`, `storage_root` | both set |
| M8 | Fees, rooms and the week | 9 | fees table, rooms, working pattern | table filled |
| M9 | Email domains and logo | 10 | `practice_domains`, `logo_url` | `practice_domains` set |
| M10 | Safeguard switches | 11 | `safeguards` block | block set |
| M11 | Decisions already made | 12 | Decisions section | answered or deferred |
| M12 | Journeys and blueprints | new, optional | files, not fields (section 2.5) | files exist, or declined |

Changes to existing steps:
- **M4:** after bodies are confirmed, ask once: "Where should saved legal documents go?" Offer `project`, `local_folder`, `notion`, `custom_folder`, with the default from M0 and M5 (section 3 of `legal-fetch.md`). Save the answer. For `custom_folder`, ask for the path and save it in `legal_store_path` (see section 9, open item 2). Do not fetch now.
- **M5 and the accounting sign-in wait:** unchanged.
- **M10:** the wording that safeguards are instructions Claude follows, not enforcement, stays. Remove the "restart so safeguards pick up the change" line from `setup` (T07 already notes the comment in `settings-template.md`).
- **After saving**, the offers become this ordered list, each with a yes: 1 build the workspace, 2 legal fetch (`legal-sources` skill, resumable, from T13), 3 brand and voice, 4 renewals, 5 routines, 6 journeys and blueprints (M12 if skipped), 7 Project recommendation recap if M0 recorded `working_mode: project` but the Project does not exist yet.

### 2.4 Replacing the session-start hook

The hook did four things. Each now has a plain-instruction home:

| Old hook job | Now |
|---|---|
| Find and load profile and settings | First line of `setup`, `practice-profile` "Session start", `practice-guardrails` guardrails section 1 (exists) |
| Run first-install setup if missing | `setup` route "No profile": offer, do not force. Practice actions stay paused until `setup_complete: true` (existing rule) |
| Load session rules | Read `config/session-rules.md` (exists) |
| Nudge on stale or unfinished setup | `setup` route "Profile exists, incomplete" |

State plainly in `setup` that these are instructions Claude follows, not automatic checks.

### 2.5 M12: journey maps and service blueprints (optional)

Method from `/design-skills:journey-mapping`: alignment diagrams are conversation tools, so keep them rough and useful. Output is Markdown tables, written to the practitioner's store (never to `temenara/`).

Journeys offered, in order (default: the first two):
1. **Enquiry to first session.** Phases: finding you, enquiry, waiting list or consultation, assessment and contract, first session.
2. **Ongoing client cycle.** Phases: booking, session, invoicing and payment, review, ending, aftercare and referral.
3. **Practitioner year.** Phases: weekly rhythm, month end, renewals and CPD, tax year. Only if asked.

For each journey, produce two artefacts:
- **Journey map** (persona, phases, client actions, thoughts and feelings, pain points, opportunities). Persona is a type ("individual adult client", "couple"), never a real client.
- **Service blueprint** with swimlanes: client actions, frontstage (what the client sees), line of visibility, backstage (practitioner actions), support (systems and connectors), and **Temenara skills used**. The last lane links each backstage step to a real skill or command (`waiting-list`, `new-client`, `monthly-invoicing`, `ending-client`, `renewals-compliance`, and so on) so the blueprint doubles as a "what can Claude help with here" map.

Interview for M12: at most six questions per journey, each prefilled from the profile and shown as a proposal (modality, services, fees, systems, notice and cancellation policy, how enquiries arrive). Ask for pain points in the practitioner's own words, one at a time. Skip phases that do not apply (for example no waiting list).

Saving: `Practice HQ/Journeys/<journey>-map.md` and `<journey>-blueprint.md` in the chosen store (taxonomy in section 3.5). Header on each file: `generated`, `from_profile_version`, `review_by`. A rendered visual version is a studio artefact (section 6), not part of core.

Ship one reference, `practice-setup/references/journey-templates.md` (about 2.4 KiB): the two table layouts, the default phases and the skill-link lane, with `IND-000` style placeholders only.

## 3. 13.2: Claude Project recommendation

### 3.1 When it runs

Module M0, before any questions that save data.

1. Ask once: "Are you working inside a Claude Project?" Do not claim to detect it. If the practitioner is not sure, say how to tell (a Project has its own name and files panel; a plain chat does not).
2. If yes: record `working_mode: project` and carry on. If the Project clearly has files (setup can see them), say so and use them.
3. If a local folder is connected and the practitioner says it is their one organised practice folder: record `working_mode: folder`. Carry on.
4. If no: **stop and recommend** (section 3.2). Offer two exits: "I'll set up a Project and come back" (nothing saved), or "Continue here anyway" (`working_mode: chat`, section 3.4).

### 3.2 What the recommendation says

Shown as one short message, then details only if asked. Content, from `references/project-recommendation.md`:

1. **Why:** a Project keeps setup documents, practice details and project memory together, so Claude builds personalised references over time instead of starting cold each chat.
2. **Name:** suggest "Private Practice" (or "<practice name> HQ" if the practitioner prefers). Show the exact text to paste.
3. **"What do you want to work on?" answer**, one editable paragraph, for example: "Running my private practice: waiting list, diary, invoices, tax preparation, renewals, compliance and client communications. Use the Temenara plugin. Use client IDs and initials only, never names." Built from the profile where it exists.
4. **Claude-only or one local root folder.** Recommend Claude-only unless the practice already keeps one well-organised business folder. If a folder: connect that single root only, never a drive or home folder, and offer the layout in `workspace-layouts.md`. Mark clearly that clinical notes and client records folders stay unconnected.
5. **Context documents to add** (blank or practice-level only): contracts and agreements (blank templates), brand assets, accreditation and certification documents, policies, client handbook, templates and forms, insurance and registration summaries. **Never add:** client records, clinical notes, completed forms, signed documents carrying client names, supervision records or recordings.
6. **One master project or a suite** (section 3.3).
7. **Custom instructions seed** (about 1.2 KiB, in the reference file): practice name, country, client ID scheme, "use the Temenara plugin", "ask before sending or changing anything", "not legal, clinical or tax advice", "codes and initials only".

### 3.3 Master project or suite

Recommendation: **start with one master project (`01 Private Practice HQ`)**. Move to a suite when the practitioner wants separation, mainly for privacy: only project 06 holds client IDs and referral notes, so the others never see them.

Each project below carries its own instructions seed, skills and commands to invoke, context docs, artefacts (studio), databases and scheduled tasks. T12 writes one compact table row per project, not a page.

| # | Project | Main skills and commands | Context docs | Scheduled tasks (offered, never default) | Artefacts (studio) |
|---|---|---|---|---|---|
| 01 | Private Practice HQ | `practice-hub`, `practice-profile`, `practice-help`, `monday-brief`, `friday-wrapup`, `weekly-rhythm`, `automations`, `systems-health` | profile, brand, handbook | weekly brief | tools dashboard |
| 02 | Finance & Bookkeeping | `monthly-invoicing`, `month-end-close`, `finance-summaries`, `tax-mtd-self-assessment`, `mtd-check`, `year-end-pack`, `contacts-audit` | fee schedule, accounting export notes, tax calendar | month-end, quarterly MTD | finance dashboard |
| 03 | Schedule & Planning | `open-slots`, `match-slot`, `capacity-planner`, `waiting-list`, `waitlist-review`, `weekly-rhythm` | working pattern, room list | weekly slot review | capacity view |
| 04 | Legal & Compliance | `ethics-and-compliance`, `legal-sources`, `policy-check`, `privacy-check`, `renewals-compliance`, `risk-language-stop` | policies, accreditation docs, saved legal copies | legal sources check (monthly) | renewals tracker |
| 05 | CPD & Training | `cpd-check`, `renewals-compliance`, `knowledge-base` | CPD log (own learning only), accreditation CPD rules | CPD review (quarterly) | CPD tracker |
| 06 | Clients & Referrals | `new-client`, `client-lifecycle`, `ending-client`, `client-comms`, `email-client`, `referral-draft`, `referrals-out`, `client-resources`, `consultation-options`, `practice-voice` | contract and consent templates, handbook, referral partner list (professional contacts only) | none | pipeline view |
| 07 | Support & Knowledge | `practice-help`, `knowledge-base`, `sops-and-runbooks`, `practice-search`, `find`, `notion-brain`, `website-domain-email`, `plugin-upkeep` | SOPs, how-to notes | plugin upkeep check | knowledge index |

`legal-sources` does not exist until T13 lands. T12 marks it "(when installed)".

Project 06 privacy rule (stated in its instructions seed): client IDs `IND-000` and `CPL-000-A` / `CPL-000-B`, initials for calendar events, never names, clinical notes or health details in skills, examples, handoffs or memory. Referral notes hold professional contacts and reasons in non-clinical terms.

Folders and Projects are different axes. The Project numbers 01 to 07 name Claude Projects. The local folder tree in `workspace-layouts.md` (00 Inbox to 99 Archive) is unchanged. T12 adds a four-line cross-reference, nothing more.

### 3.4 "Continue here anyway" (`working_mode: chat`)

My call. A hard stop with no way forward would block a practitioner who cannot create a Project (plan or admin limits). So:
- Setup warns once: the profile cannot be saved as a file, and memory may not carry over.
- Run the interview as normal. At the end, show the whole profile as one Markdown block and tell them to save it as `temenara.local.md` in a Project, a folder or their home folder, and to paste it at the start of future chats.
- Practice actions stay paused until the profile is present and complete (existing rule).

### 3.5 Taxonomy used for saved documents

One taxonomy for the store chosen in M4 (extends `legal-fetch.md` section 4 and stays inside it):
`Practice HQ/` (profile, journeys, handbook), `Legal & Compliance/` (legal copies, policies), `Finance/`, `Schedule/`, `CPD/`, `Clients & Referrals/` (templates only, IDs only). Folder names in a store are plain words. Numbered Project names appear only as Project names.

## 4. M0 in `setup`: what is stored

`working_mode: project | folder | chat` and `project_plan: master | suite | undecided`. Nothing else. The Project name and the "What do you want to work on?" text are shown and are not stored (the practitioner owns them in the Project).

## 5. Where the profile lives

### 5.1 Lookup order (all skills read the same file)

1. `temenara.local.md` in the Project's files (when `working_mode` is `project`).
2. `.claude/temenara.local.md` in the connected root folder or project folder.
3. `.claude/temenara.local.md` in the home folder.

The file name and the YAML keys stay as they are, so no other skill changes. T11 updates only the lookup text in `practice-profile` and `practice-setup` ("Before starting", item 1 and 3). T05 is told that the README line about `.claude/temenara.local.md` needs "or in your Project files".

### 5.2 Where setup writes

Ask where to save, once (existing step), with the default taken from M0: Project files, then connected folder, then home. If Claude cannot write to a Project's files in this surface, show the file and ask the practitioner to add it, as in `legal-fetch.md` section 4. Never claim a write that did not happen.

### 5.3 `userConfig` is not used

Cowork ignores `userConfig` and sensitive options are not substituted into skill text. All setup answers are practice facts, not credentials, and go in the profile. `userConfig` stays reserved for T05's manifest needs (none required by this family).

## 6. Core or studio, with sizes

| Piece | Where | KiB added | Notes |
|---|---|---|---|
| `setup/SKILL.md` router | core | 1.5 | 0.9 to 2.4 |
| `practice-setup/SKILL.md` modules, M0, M4, M12, post-save list | core | 0.5 net | after boundaries dedup; move field detail into the protocol file |
| `practice-setup/references/interview-protocol.md` | core | 3.2 | rules in 2.2, module table 2.3, skip and save logic, resume examples |
| `practice-setup/references/journey-templates.md` | core | 2.4 | section 2.5 |
| `practice-setup/references/project-recommendation.md` | core | 4.4 | section 3, seed text, table, 6 lines of copy |
| `settings-template.md` new fields | core | 0.6 | `working_mode`, `project_plan`, `legal_store`, `legal_store_path` |
| `practice-profile/SKILL.md` lookup text | core | 0.3 | |
| README setup lines (T05) | core | 0.7 | |
| **Total** | | **13.6** | cap 14.0, plan was 18 |

Studio (not built here): rendered journey and blueprint view, per-project dashboards in the table above, and the "What do you need to do?" prompt builder (all `practice-tools.md`). Setup must work with studio absent, and mention the tools dashboard only when it is installed.

If T11 to T13 run over the cap, cut in this order: journey templates to a single example, project table to names plus main skills, interview-protocol examples.

## 7. Build tickets (Sonnet)

Common rules: UK spelling, no em dashes, terse imperative lines, no client data or real names in examples, frontmatter values containing `: ` or `#` double-quoted, description starts "Use when", no scripts, hooks, shell lines or tool grants. Measure KiB before and after. Run `python3 dev-tools/check_plugin.py temenara`, then `plugin-dev:skill-reviewer` and `legal-builder-hub:skills-qa` on each changed skill.

**T11: build the interview** (owns: `temenara/skills/setup/SKILL.md`, `temenara/skills/practice-setup/SKILL.md`, `temenara/skills/practice-setup/references/interview-protocol.md` (new), `references/journey-templates.md` (new), `references/settings-template.md`, `temenara/skills/practice-profile/SKILL.md`. Not to touch: `project-recommendation.md`, `legal-sources/**`, `plugin.json`, README, CONNECTORS, agents, config.)
1. Rewrite `setup` as the router in section 2.1 and 2.4 -> verify: five routes, first line is the profile and session check, no interview questions, 2.4 KiB or less, states "instructions Claude follows".
2. Create `interview-protocol.md` from sections 2.2 and 2.3 -> verify: module table complete, each field in `settings-template.md` owned by exactly one module.
3. Edit `practice-setup/SKILL.md`: add M0 and M12, reorder steps to M1 to M11, add the M4 legal-store question and the ordered post-save list, add the section 5.1 lookup text, point to the protocol and journey files, drop the restart-for-safeguards line -> verify: no step lost against the current 12, size 9.6 KiB or less, practice boundaries block unchanged.
4. Create `journey-templates.md` from section 2.5 -> verify: skill names in the blueprint lane all exist in `temenara/skills/`.
5. Add four fields to `settings-template.md` with comments -> verify: YAML parses, values with `: ` quoted.
6. Edit `practice-profile/SKILL.md` lookup order only -> verify: still read-only, no write instruction.
7. Dry runs, written into the handoff: (a) new user in plain chat, (b) new user in a Project, (c) resume after stopping at M5, (d) complete profile with argument `fees`, (e) practitioner supplies identifying client codes. Verify each follows the route and refuses (e).
8. Size and lint -> verify: net addition under 6.5 KiB for T11 files, checker and reviewers pass.

**T12: build the Project recommendation** (owns only `temenara/skills/practice-setup/references/project-recommendation.md`, new. Not to touch: everything else.)
1. Write sections 3.2, 3.3 and 3.5 as one reference, with the instructions seed, the "What do you want to work on?" template and the seven-row table -> verify: 4.4 KiB or less, seven rows, `IND-000`, `CPL-000-A`, `CPL-000-B` appear, no real names, no health detail.
2. Verify every skill named exists in `temenara/skills/` (mark `legal-sources` "(when installed)") -> verify: grep list, zero unknown names.
3. Add the four-line folders-versus-Projects cross-reference -> verify: matches `workspace-layouts.md`.

**T13: legal fetch** is specified in `legal-fetch.md` and is unchanged except: T13 does not edit `practice-setup/SKILL.md`. T11 owns the hand-over line (post-save list item 2 and the M4 question). T13 supplies the skill name `legal-sources` and the profile fields `legal_store` and `legal_store_path`, which T11 adds to `settings-template.md`.

Order: T11, T12 and T13 run in parallel (disjoint files). Then one consistency check (Coordinator or a small Sonnet ticket): every skill that reads the profile still finds it by the section 5.1 order; grep for `.claude/temenara.local.md` outside the lookup text and report each hit to the owner.

## 8. Anti-goals and acceptance

Anti-goals: setup that asks what the profile already answers; a hard stop outside a Project with no way forward; any text that says a safeguard is enforced; client names anywhere; a guess saved as fact; setup that writes outside the profile and the chosen store.

Acceptance (for G3): the five dry runs pass; each changed skill passes skill-reviewer and skills-qa; checker reports no new warnings; total non-image text still under the 480 KiB internal fail line; `docs/specs/setup-family.md` section 9 items logged by the Coordinator.

## 9. Calls made, and open items

Calls made (log these):
1. D-08: three skills kept, roles per section 1. Reason: merging churns links and the command name; the overlap was one of responsibilities, not content.
2. M0 asks rather than detects whether a Project is in use. Reason: Claude cannot reliably tell.
3. "Continue here anyway" exit added to the stop. Reason: section 3.4.
4. Recommend one master Project first, suite on request, with privacy as the reason to split.
5. Legal fetch runs after saving, never inside the interview; only `legal_store` is asked in M4.
6. No new state field for resuming: the skip rule on empty fields is enough.
7. Profile file name and keys unchanged; only the lookup order grows (section 5.1).
8. Journeys: Markdown only in core, default two journeys, blueprint lane links to real skills.

Open items for the Coordinator:
1. Confirm "continue anyway" is acceptable. Default applied: yes.
2. **Conflict with `legal-fetch.md` L4:** `custom_folder` there needs a `userConfig` option (`legal_docs_folder`). Cowork ignores `userConfig`. Recommend dropping the option and storing the path in the profile as `legal_store_path`. Default applied here: profile field. The owner of `legal-fetch.md` and T05 should update their text.
3. Studio split undecided: nothing in this family depends on it. If Dan chooses the split, the studio plugin should check for these core skills by name only.
4. The README still says the settings file is `.claude/temenara.local.md` (T05).
5. `ip-legal:cold-start-interview` was not readable in this session. The pattern in section 2.2 comes from the skill's description and the privacy-legal equivalent, not from its source text. T11 may refine against it if available.
6. Not run: skill-reviewer, skills-qa and the checker. This is a docs-only design, so there is nothing in `temenara/` to validate.
