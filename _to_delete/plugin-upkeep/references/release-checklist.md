# Release checklist

- [ ] Change agreed with the practitioner (safeguard changes: their explicit yes)
- [ ] Skills: frontmatter `name` matches the folder; description says when to use it; boundaries block present
- [ ] User-invocable skills have `argument-hint` and use `$ARGUMENTS`
- [ ] Agents: frontmatter name, description with when to invoke, model, color, tools listed
- [ ] No client names, emails, phone numbers, bank details, calendar ids or Zoom host links in any file
- [ ] Submission rules checked by reading the changed files (see step 4 of the plugin-upkeep skill)
- [ ] plugin-validator agent and `claude plugin validate .` clean
- [ ] JSON files parse; `.claude-plugin/plugin.json` version bumped; icon path exists
- [ ] README change history updated; CONNECTORS.md and integration map current
- [ ] Packaged; previous package kept with its version in the name
- [ ] Manifest rebuilt and Temenara Tools republished
- [ ] Change history in the README updated; repository tagged `v<version>`
- [ ] After install: in a new session, ask Claude whether it sees Temenara session rules (proves the hooks run)
