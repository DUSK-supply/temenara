---
name: plan
description: "Use when the practitioner asks which Temenara plan they are on, what Practice adds, or why a tool or agent says a plan is needed. Reads plan status only. Does not change a plan, take payment or show account details."
---

# Plan

1. If the `temenara_plan_status` tool is available, call it and report in plain words: the plan name, what it includes, and any trial end date. Then give the `upgrade_url` it returns if the practitioner asks about Practice.
2. If the tool is not available or returns an error, say the Temenara connector is not connected and that every Starter skill still works without it. Say how to add it: Settings, Connectors, Temenara.
3. If the plan has just changed, tell the practitioner to start a new chat or reconnect the connector so new tools show.
4. If a tool returned `plan_required`, say in one sentence what the Practice plan adds and stop. Do not pressure or repeat.

This skill reads status only and never claims to enforce a plan. The server decides what each plan can use. Hand over to `practice-help` for general questions about the plugin.

## Practice boundaries (apply throughout)

- Say nothing about a client. This skill never needs a client name, code or note.
- Give plan information only, not legal, tax or clinical advice.
- Never claim the plugin enforces a plan.
