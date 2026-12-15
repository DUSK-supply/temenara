---
name: practice-setup
description: "Use when Temenara has not been set up, the settings file is missing or unfinished, or the practitioner wants to change practice details: country, modality, website, systems, qualifications, ethical framework, client codes, accounting platform, fees, rooms, hours or logo. Triggers: 'run setup', 'change my practice details', 'update my fees'. Asks one question at a time and saves as it goes."
---

# Practice setup

A friendly interview that writes the practitioner's settings file (`.claude/temenara.local.md`) and, if they want, builds their folders or Notion workspace. Until the file exists with `setup_complete: true`, practice actions pause (see practice-guardrails, section 5); it allows reading, questions and writing the settings file itself.

## Practice boundaries (apply throughout)

- **Approval of the exact action.** Show what will be written or built before doing it, and do it only after a yes to that exact step.
- **Nothing is deleted or moved.** Setup adds; it never moves, renames or removes the practitioner's existing files, pages or records.
- **No client data.** Setup never asks for, reads or writes client names, contact details, bank details or clinical content. The settings file holds practice facts only.
- **No clinical material.** Never open clinical notes, form answers, recordings or supervision records, even if a folder or connector offers them.
- **Not a clinician; no tax or legal advice.** Point to the official source and mark anything unconfirmed [CONFIRM].
- **Voice.** Warm, plain and unhurried. One topic at a time. No jargon, no sales language.

## Before starting

1. Look for an existing settings file (project `.claude/temenara.local.md`, then the home folder's). If one exists, offer to update only the sections the practitioner names, and keep everything else.
2. Say in two or three sentences what will happen: about fifteen minutes, nothing is sent or changed outside the settings file without a yes, no client details are needed, and it can be paused and resumed (a partial file is saved with `setup_complete: false`).
3. Ask where to save the file: this project folder (recommended when the practice has its own folder) or the home folder (applies everywhere).

## The interview

Use the AskUserQuestion tool where a short list of options fits, with a sensible default first; otherwise ask in plain text. Confirm each answer back in one line. Record unknowns as `[PLACEHOLDER]` or `[CONFIRM]` rather than guessing.

1. **Country and region.** UK, United States, Canada, Australia or another country, and the nation, state, province or territory. Set `country`, `region`, `currency`, `data_law` and `tax_module` from `${CLAUDE_PLUGIN_ROOT}/skills/ethics-and-compliance/references/country-matrix.md`. `tax_module` is `uk-mtd-sa` only for the UK; anything else is `flag`, and say plainly that the plugin has no tax module for that country yet.
2. **Website.** Ask for the practice website. If given, hand it to the **setup-researcher** agent, which reads the public pages and returns services, modality, published fees, hours and format, approximate client volume if stated, tone and language, brand colours and fonts. Show the findings as a short list and ask the practitioner to confirm or correct each one. Published facts are a starting point, never a decision.
3. **Modality and services.** Confirm the therapeutic approach and services (individual, couples, family, groups, psychosexual, supervision, training) and session lengths.
4. **Qualifications, accreditations and certifications.** Ask for each membership or registration, its level, and its renewal month. These set `ethics_bodies`, and through them the ethical framework the compliance, renewals, CPD and email skills use. If a body is not in the country matrix, record it as named and mark its framework [CONFIRM].
5. **Current systems.** For each purpose, ask which system they use now: client records (where real names live), calendar, accounting, client email, mailbox, video, forms, card payments, clinical notes. Check each against `${CLAUDE_PLUGIN_ROOT}/config/connector-routing.json`:
   - If its connector is available in this session (its tools are listed), note it as connected.
   - If not, say how to connect it (claude.ai or the Claude app: Settings, then Connectors; or the directory) and list the alternatives for that purpose. Never ask for passwords, API keys or tokens, and never type them anywhere.
   - Clinical notes: record the tool's name only. It is never connected.
6. **Client ID taxonomy.** Ask how clients are referred to in records today.
   - If they already use non-identifying codes, record the format and build `client_code_regex` from it (single quotes in YAML).
   - If they have none, suggest the standard: `IND-001` for individuals and `CPL-001-A` / `CPL-001-B` for the partners of a couple, numbered in order and never reused.
   - **If the scheme uses real names, initials with surnames, dates of birth, emails or anything identifying, do not accept it.** Explain kindly that codes keep clients unidentifiable in notes, files and chat, and suggest the standard instead. Do not write the identifying scheme into the settings.
7. **Where the practice runs from.** Local folder, cloud drive, Notion, or a mix. Record `storage` and `storage_root`. Offer to build the layout in `references/workspace-layouts.md` after the settings are saved.
8. **Accounting platform.** Confirm the platform (QuickBooks, Xero, FreeAgent, Sage, FreshBooks, Wave, MYOB or none). If its connector is not connected, ask the practitioner to connect and sign in now, wait for them to say it is done, then check with one read-only call (for example listing the organisation or company). If it still is not available, record `[CONFIRM]` and carry on; offer the alternatives.
9. **Fees, rooms and the week.** Fee codes and amounts, billing rhythm and terms, payment methods, the missed and late-cancellation policy (or "ask each time"), rooms or online, working days and times, admin day, typical sessions a week, planned breaks.
10. **Email domains.** The practice's own email domain(s), for `practice_domains`. Emails addressed only to these count as internal notices. Also ask, once and optionally, for the web address of the practice's own hosted logo image (`logo_url`), used in client email headers. If there is none, leave it empty and the email header uses the practice name as text. Never upload or host a logo for them.
11. **Safeguard switches.** Explain `ask` (Claude shows the exact action and asks for a yes each time; the default) and `remind` (Claude still waits for a yes in chat, with a shorter prompt). These apply to outward actions, Notion writes, accounting writes and private files. Default all to `ask`. Say plainly that they are instructions Claude follows, not technical enforcement.
12. **Decisions already made.** Offer the questions in `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/settled-decisions.md`. Skip any the practitioner wants to leave for later.

## Saving

1. Fill `references/settings-template.md` with the answers. Show the whole file in chat and ask for a yes.
2. Write it with the Write tool to the chosen location, with `setup_complete: true`. If the practitioner stops early, save what there is with `setup_complete: false` and say how to resume.
3. Tell them: keep the file private (it is `.local`, so it stays out of git); on a shared computer, restrict it to their user account; restart Claude Code (or start a new session) so the settings are read afresh.

## After saving (each step optional, each with a yes)

1. **Build the workspace** from `references/workspace-layouts.md`: the folder tree, or the Notion pages and databases, or both.
2. **Brand and voice.** Offer to update the email templates' colours, fonts and sign-off from the brand details (email-client skill).
3. **Renewals.** Offer to add each membership's renewal to the renewals list (renewals-compliance skill).
4. **Routines.** Offer the catalogue in `${CLAUDE_PLUGIN_ROOT}/skills/practice-profile/references/routines.md`. None is turned on by default.
5. Finish with a short summary: what was saved, what was built, what is still `[PLACEHOLDER]` or `[CONFIRM]`, and that `/temenara:practice-help` lists what the plugin can do.

## Edge cases

- **Setup skipped.** Practice actions stay paused until the settings file exists with `setup_complete: true`. Offer setup again when a practice task comes up; never work round it.
- **No tax module for the country.** Show a FLAG with the official source. Do not guess rules, rates or dates.
- **Real names as client IDs.** Refuse and suggest codes, as in step 6.
- **A connector is not available.** Offer the alternatives from connector-routing.json, or record the system as not connected; the skills will ask for exports or manual figures instead.
- **Risk language during setup.** If anything mentions suicide, self-harm, abuse or danger about a real person, stop setup and follow the risk-language-stop skill.

## Additional resources

- `references/settings-template.md`: the settings file layout with [PLACEHOLDER] defaults.
- `references/workspace-layouts.md`: folder and Notion layouts setup can build.
- `${CLAUDE_PLUGIN_ROOT}/skills/ethics-and-compliance/references/country-matrix.md`: data law, ethics bodies and tax modules by country.
- `${CLAUDE_PLUGIN_ROOT}/config/connector-routing.json` and `${CLAUDE_PLUGIN_ROOT}/CONNECTORS.md`: connector choices per purpose.
