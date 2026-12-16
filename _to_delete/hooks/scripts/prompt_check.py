#!/usr/bin/env python3
"""UserPromptSubmit hook: never blocks the practitioner's message.

Adds a short factual note for Claude when their message
  - mentions suicide, self-harm, abuse or danger (the practice's stop rule), or
  - contains email addresses or phone numbers (they stay out of notes and files).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import compile_all, emit, identifiers, load_config, matched_terms, merged_settings, note, read_event  # noqa: E402


def main():
    event = read_event()
    prompt = str(event.get("prompt") or event.get("user_prompt") or "")
    if not prompt.strip():
        return 0
    risk = load_config("risk-terms.json")
    policy = load_config("tool-policy.json")
    notes = []

    terms = matched_terms(compile_all(risk.get("terms")), prompt)
    if terms:
        notes.append(
            "Temenara note: this message contains risk language (%s). The practice's stop rule "
            "(risk-language-stop skill) applies when such words concern a real person, such as a client or an "
            "enquirer: the current task stops, nothing is drafted, nothing is assessed, quoted or summarised, and "
            "the practitioner is told in two or three plain sentences to deal with it personally today. Generic wording, such as "
            "a policy title or a template's support box, is fine to work on, without any clinical or crisis advice."
            % ", ".join(terms))

    settings, _ = merged_settings(event.get("cwd") or os.getcwd())
    emails, phones = identifiers(prompt, policy.get("allowed_email_domains", []) + (settings.get("practice_domains") or []))
    if emails or phones:
        notes.append(
            "Temenara note: this message contains %d email address(es) and %d phone number(s). They are used "
            "only for the step the practitioner asked for (for example an approved email) and are not copied into notes, "
            "files, task names, summaries or memory; the person is referred to by client code or initials."
            % (emails, phones))

    if notes:
        emit({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": "\n\n".join(notes)}})
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001
        note("prompt check error: %s" % exc)
        sys.exit(0)
