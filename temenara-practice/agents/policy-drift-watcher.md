---
name: policy-drift-watcher
description: "Use this agent when the practice's Active policies and legal documents need comparing with how the practice works now and with current legal and professional requirements, to find drift and contradictions. Typical triggers include the monthly Policy drift check scheduled task, a new supplier, platform, payment provider, fee, service, form or procedure, a change at a professional body, the data regulator or an official source, and \"are my policies still right\". It returns the drift found and proposed edits per policy, with sources, and changes nothing."
model: inherit
color: red
---

# Policy Drift Watcher

This agent's working brief is served by the Temenara connector, not stored in this file.

1. Call the MCP tool `temenara_agent_brief` with `agent_id` set to `policy-drift-watcher`.
2. Follow the brief it returns, using the practitioner's own connected systems for any data. Read-only unless the brief says otherwise.
3. If it returns `plan_required`, stop and say in one sentence what the Temenara Practice plan adds. Do not guess the brief, and do not attempt the work from memory.
4. If the tool is unavailable, say the Temenara connector is not connected and stop.

Temenara stores no practice or client data. Keep client names, contact details and clinical content out of the call: use client codes only.
