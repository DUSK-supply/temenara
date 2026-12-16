# Handoff: submission prep (URLs, pages, release checklist, evals)
Date (UK): 2026-12-16 01:10. Branch claude/t01-move-plugin-into-temenara. Sonnet.

## Done
- Both plugin.json: supportUrl, documentationUrl, termsOfServiceUrl added; homepage https://dusk.solutions/temenara. validate --strict passes on both.
- apps/site: /support scaffold, /terms drafted (draft banner, bracketed items). Type-check and build pass.
- CHANGELOG.md in each plugin, root README layout fixed, evals in dev-tools/evals.
- Evals (3 runs, with vs without plugin): starter 6/6 cases, mean delta +0.17, $1.38; practice 3/3, mean delta +0.33, $0.51. Skill-fired checks are indicators only.
- skill-reviewer: starter 0 high/med, ~22 low (missing trigger phrases, thin boundaries); practice 5 reference-only folders lack SKILL.md (shared with Starter), 1 broken path in design skill.

## Open
- MCP server not deployed; .mcp.json host temenara.dusklabs.app does not resolve; temenara.dusk.solutions and dusk.solutions/temenara not live (522).
- Register server separately as MCP connector at claude.ai/directory/manage once live (HTTPS, OAuth, tool annotations).
- Lintel history exists only in local branch lintel-history and old private repo; remote main is clean.
- skills-qa not installed; no solicitor review of terms.

## Next
Coordinator reports to Dan; fix low findings if wanted (design skill path).
