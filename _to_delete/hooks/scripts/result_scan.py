#!/usr/bin/env python3
"""PostToolUse hook: after Claude reads a client-facing source (Notion, the
calendar, mail, QuickBooks memos or a file), look for risk language. If any
is found, add a factual note that the practice's stop rule applies. Never
blocks and never repeats the text it found.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (PLUGIN_ROOT, compile_all, emit, flatten, load_config,  # noqa: E402
                    matched_terms, normalise_tool, note, read_event)


def main():
    event = read_event()
    tool = normalise_tool(event.get("tool_name"))
    if not tool:
        return 0
    risk = load_config("risk-terms.json")
    if not any(re.search(p, tool) for p in risk.get("scan_result_tools", [])):
        return 0
    if tool == "read":
        path = str((event.get("tool_input") or {}).get("file_path", ""))
        if path.startswith(PLUGIN_ROOT) or any(re.search(p, path) for p in risk.get("skip_read_paths", [])):
            return 0  # the plugin's own instructions name these words on purpose
    result = event.get("tool_response")
    if result is None:
        result = event.get("tool_result")
    text = result if isinstance(result, str) else flatten(result)
    terms = matched_terms(compile_all(risk.get("terms")), text)
    if not terms:
        return 0
    message = (
        "Temenara note: the result of %s contains risk language (%s). The practice's stop rule "
        "(risk-language-stop skill) applies if it concerns a real person: the current task stops, nothing is drafted, "
        "the text is not quoted, assessed or summarised, and the practitioner is told where it is (system, date, client code) "
        "so they can deal with it personally today. If it is only a policy title or a template's support wording, that is "
        "said briefly and the task continues." % (event.get("tool_name"), ", ".join(terms)))
    emit({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": message}})
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001
        note("result scan error: %s" % exc)
        sys.exit(0)
