#!/usr/bin/env python3
"""SessionStart hook: puts the practice ground rules in front of Claude at the
start of every session (and again after a compact or resume). Until setup is
finished it sends the practitioner to /temenara:setup instead."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import CONFIG_DIR, emit, load_practice, note, practice_ready, read_event  # noqa: E402

SETUP_NOTE = (
    "Temenara: setup has not been finished, so practice actions are paused (the guard refuses them). "
    "Before any practice task, tell the practitioner in one or two plain sentences that the plugin needs a short "
    "setup first, and offer to start it now with /temenara:setup (the practice-setup skill). Reading and "
    "answering general questions are fine meanwhile.")


def main():
    event = read_event()
    path, practice = load_practice(str(event.get("cwd") or ""))
    if not practice_ready(practice):
        emit({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": SETUP_NOTE}})
        return 0
    try:
        with open(os.path.join(CONFIG_DIR, "session-rules.md"), "r", encoding="utf-8") as handle:
            rules = handle.read().strip()
    except OSError as exc:
        note("could not read session rules (%s)" % exc)
        rules = ""
    facts = "Practice settings file: %s (practice: %s; country: %s; ethics framework: %s). Read it before using any practice fact." % (
        path, practice.get("practice_name", "[PLACEHOLDER]"), practice.get("country", "[CONFIRM]"),
        ", ".join(practice.get("ethics_bodies") or []) or "[CONFIRM]")
    emit({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": (rules + "\n\n" + facts).strip()}})
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001
        note("session start error: %s" % exc)
        sys.exit(0)
