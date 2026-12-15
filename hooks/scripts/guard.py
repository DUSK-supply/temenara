#!/usr/bin/env python3
"""PreToolUse guard for Temenara.

Decides, before a tool runs, whether it is:
  deny   - never done by Claude here (deleting, paying, tax submission,
           clinical folders, Zoom recordings, Tally answers ...)
  ask    - an outward action that the practitioner confirms in the app
  remind - (when a switch in the settings says so) no prompt, but a note to
           Claude that their yes to the exact action is still needed
  allow  - left to the normal permission flow (no output)

Until setup is finished (a practice settings file with setup_complete: true,
see common.settings_paths), practice actions are refused and only reading,
asking and writing the settings file itself go through.

Rules live in config/tool-policy.json, switches and standing approvals in
config/settings.json (overridden by the practitioner's settings file), protected folders in config/protected-paths.json and
risk words in config/risk-terms.json. This script never prints "allow":
staying silent keeps the app's own permission checks in place.
"""
import os
import re
import shlex
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (SETTINGS_NAME, compile_all, domain_allowed, emit, flatten, identifiers,  # noqa: E402
                    load_config, matched_terms, merged_settings, normalise_tool, note,
                    practice_ready, read_event, recipient_groups)

WRITE_TOOLS = ("write", "edit", "multiedit", "notebookedit")
PATH_KEYS = {
    "read": ("file_path",), "write": ("file_path",), "edit": ("file_path",), "multiedit": ("file_path",),
    "notebookedit": ("notebook_path",), "notebookread": ("notebook_path",),
    "glob": ("pattern", "path"), "grep": ("path", "glob"), "ls": ("path",), "bash": ("command",),
}
DELETE_RE = re.compile(r"(?:^|[;&|(]|\s)(?:rm|rmdir|shred|unlink)\s+([^;&|\n]*)")
FIND_DELETE_RE = re.compile(r"\bfind\s+([^;&|\n]*?)\s-delete\b")
SWITCH_NAMES = {"outward_actions", "notion_writes", "accounting_writes", "private_files"}
SETUP_WRITE_TOOLS = WRITE_TOOLS + ("bash",)
SETTINGS_SUFFIX = "/.claude/" + SETTINGS_NAME
SETUP_REASON = ("Setup is not finished, so practice actions are paused. Run /temenara:setup (about 15 minutes) "
                "to tailor the plugin to your practice. Until then Claude can read, ask questions and write only the "
                "settings file.")


def respond(decision, reason, switch=None):
    if decision in ("deny", "ask"):
        emit({
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": decision,
                "permissionDecisionReason": "Temenara: " + reason,
            }
        })
    elif decision == "remind":
        emit({
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "additionalContext": (
                    "Temenara note: %s The '%s' switch in the plugin settings is set to remind, so the app did "
                    "not prompt; this step still needs the practitioner's yes to this exact action in the conversation."
                    % (reason, switch or "settings")),
            }
        })
    return 0


def resolve(decision, settings):
    """Turn 'setting:<name>' into 'ask' or 'remind'. Returns (decision, switch name)."""
    if decision.startswith("setting:"):
        switch = decision.split(":", 1)[1]
        value = settings.get(switch, "ask") if switch in SWITCH_NAMES else "ask"
        return (value if value in ("ask", "remind") else "ask"), switch
    return decision, None


def path_text(tool_l, tool_input):
    if not isinstance(tool_input, dict):
        return ""
    keys = PATH_KEYS.get(tool_l, ())
    return "\n".join(str(tool_input.get(key)) for key in keys if tool_input.get(key))


def check_paths(tool_l, tool_input, protected):
    """Return (decision, reason) for protected folders, or (None, None)."""
    text = path_text(tool_l, tool_input)
    if not text:
        return None, None
    for entry in protected.get("deny", []):
        if re.search(entry.get("pattern", "$^"), text, re.I):
            return "deny", "%s (%s)" % (protected.get("deny_reason", "Protected location."), entry.get("why", ""))
    for entry in protected.get("ask", []):
        if re.search(entry.get("pattern", "$^"), text, re.I):
            return "ask", "%s (%s)" % (protected.get("ask_reason", "Private file."), entry.get("why", ""))
    return None, None


def first_rule(tool_l, blob, rules):
    for rule in rules:
        try:
            if not re.search(rule["tool"], tool_l):
                continue
            if rule.get("input") and not re.search(rule["input"], blob, re.I):
                continue
        except (KeyError, re.error) as exc:
            note("skipped rule %s (%s)" % (rule.get("id"), exc))
            continue
        return rule
    return None


def field_value(tool_input, path):
    """A top-level (or dotted, e.g. template.id) scalar field of the tool input, or None."""
    value = tool_input
    for part in str(path).split("."):
        if not isinstance(value, dict) or part not in value:
            return None
        value = value[part]
    return value if isinstance(value, (str, int, float)) else None


def standing_approval(tool_l, blob, settings, tool_input=None):
    """The id of the standing approval that covers this call, or None.

    A standing approval names the tool, and optionally 'input' (a pattern found
    anywhere in the call) and 'fields' (patterns that named fields must match,
    e.g. {"type": "^Invoice$"}). Every condition given must hold."""
    for standing in settings.get("standing_approvals", []):
        if not standing.get("enabled", True):
            continue
        try:
            if not re.search(standing["tool"], tool_l):
                continue
            if standing.get("input") and not re.search(standing["input"], blob, re.I):
                continue
            fields_ok = True
            for path, pattern in (standing.get("fields") or {}).items():
                value = field_value(tool_input if isinstance(tool_input, dict) else {}, path)
                if value is None or not re.search(pattern, str(value)):
                    fields_ok = False
                    break
            if fields_ok:
                return standing.get("id", "routine")
        except (KeyError, re.error, AttributeError) as exc:
            note("skipped standing approval (%s)" % exc)
    return None


def _split(args):
    try:
        return shlex.split(args)
    except ValueError:
        return args.split()


def _outside_scratch(target, cwd, scratch):
    target = target.strip().strip("'\"")
    if not target or target.startswith("-"):
        return False
    if target.startswith(("$TMPDIR", "${TMPDIR")):
        return False
    if not target.startswith(("/", "~")):
        target = (cwd.rstrip("/") + "/" + target) if cwd else target
    return not target.startswith(tuple(scratch))


def shell_deletes_outside_scratch(command, cwd, scratch):
    for match in DELETE_RE.finditer(command):
        targets = [a for a in _split(match.group(1)) if not a.startswith("-")]
        if any(_outside_scratch(t, cwd, scratch) for t in targets):
            return True
    for match in FIND_DELETE_RE.finditer(command):
        starts = []
        for arg in _split(match.group(1)):
            if arg.startswith(("-", "(", "!", "\\(")):
                break
            starts.append(arg)
        if any(_outside_scratch(p, cwd, scratch) for p in (starts or ["."])):
            return True
    return False


def check_message(tool_input, blob, policy, settings, risk):
    """Checks for an outgoing message. Returns (fatal_reason, problems, internal)."""
    practice = settings.get("practice_domains") or []
    groups = recipient_groups(tool_input)
    addresses = set().union(*groups) if groups else set()
    internal = bool(addresses) and all(domain_allowed(a, practice) for a in addresses)

    placeholder = policy.get("placeholder_pattern")
    if placeholder and re.search(placeholder, blob):  # case-sensitive on purpose
        return ("The message still has an unfilled placeholder such as [PLACEHOLDER] or [FIRST NAME]. Every field is "
                "filled and the practitioner sees the final version before anything is sent."), [], internal
    host_link = policy.get("host_link_pattern")
    if host_link and not internal and re.search(host_link, blob, re.I):
        return ("The message contains the practitioner's own Zoom host or meeting link. Clients only ever get their "
                "registration link."), [], internal

    problems = []
    limit = int(policy.get("max_external_recipients", 2))
    for group in groups:
        external = [a for a in group if not domain_allowed(a, practice)]
        if len(external) > limit:
            problems.append("One email is addressed to %d people outside the practice. Different clients never "
                            "share one email (To, CC or BCC); a couple is the most one email goes to." % len(external))
            break
    codes = settings.get("client_code_regex") or policy.get("client_code_pattern")
    if codes and not internal and re.search(codes, blob):
        problems.append("The message contains a client code. Codes are for the practice's own records, "
                        "never for client emails.")
    terms = matched_terms(compile_all(risk.get("terms")), blob)
    if terms:
        problems.append("The message mentions %s. Claude does not write to anyone about suicide, self-harm, abuse or "
                        "danger: the practitioner deals with that personally. This is fine only if it is a template's "
                        "standard support wording or words the practitioner wrote." % ", ".join(terms))
    return None, problems, internal


def setup_allowed(tool_l, tool_input, decision):
    """True for what setup needs before a settings file exists: built-in reads and questions,
    connector reads (the policy already allows them) and writing the settings file itself."""
    if tool_l in WRITE_TOOLS:
        target = str((tool_input or {}).get("file_path") or "") if isinstance(tool_input, dict) else ""
        return target.replace("\\", "/").endswith(SETTINGS_SUFFIX)
    if tool_l in SETUP_WRITE_TOOLS:
        return False
    if tool_l.startswith("mcp__"):
        return decision == "allow"
    return True


def main():
    event = read_event()
    tool = str(event.get("tool_name") or "")
    if not tool:
        return 0
    tool_l = normalise_tool(tool)
    tool_input = event.get("tool_input") or {}
    blob = flatten(tool_input)
    cwd = str(event.get("cwd") or "")

    policy = load_config("tool-policy.json")
    settings, practice = merged_settings(cwd)
    protected = load_config("protected-paths.json")
    risk = load_config("risk-terms.json")
    scratch = policy.get("scratch_paths", ["/tmp/"])

    # 1. Clinical and restricted places come first and are never relaxed.
    path_decision, path_reason = check_paths(tool_l, tool_input, protected)
    if path_decision == "deny":
        return respond("deny", path_reason)

    # 2. The first matching rule.
    rule = first_rule(tool_l, blob, policy.get("rules", []))
    decision, switch = resolve(rule.get("decision", "allow") if rule else "allow", settings)

    # 2b. The setup gate: until setup is finished, only reads, questions and the settings file go through.
    if not practice_ready(practice) and not setup_allowed(tool_l, tool_input, decision):
        return respond("deny", SETUP_REASON)
    reason = rule.get("reason", "") if rule else ""
    tags = rule.get("tags", []) if rule else []
    if decision == "deny":
        return respond("deny", reason)

    # 3. Deleting files outside scratch folders.
    if tool_l == "bash" and decision == "allow" and isinstance(tool_input, dict):
        if shell_deletes_outside_scratch(str(tool_input.get("command", "")), cwd, scratch):
            decision, switch = "ask", None
            reason = ("This deletes files outside a scratch folder. Nothing is deleted in this practice except "
                      "scratch files Claude made itself: documents move to an Archive folder instead.")

    # 4. Outgoing messages: fixed checks first, then standing approvals, then content problems.
    if "outward-message" in tags:
        fatal, problems, internal = check_message(tool_input, blob, policy, settings, risk)
        if fatal:
            return respond("deny", fatal)
        if decision in ("ask", "remind"):
            if internal:
                decision = "standing"
            else:
                standing = standing_approval(tool_l, blob, settings, tool_input)
                if standing:
                    decision = "standing"
        if problems:
            return respond("ask", " ".join(problems))
    elif decision in ("ask", "remind") and standing_approval(tool_l, blob, settings, tool_input):
        # 5. Standing approvals the practitioner has given for named routines.
        decision = "standing"

    # 6. Contact details written into files.
    if tool_l in WRITE_TOOLS and decision == "allow" and isinstance(tool_input, dict):
        target = str(tool_input.get("file_path") or tool_input.get("notebook_path") or "")
        if not target.startswith(tuple(scratch)):
            content = flatten({k: v for k, v in tool_input.items() if k not in ("file_path", "notebook_path")})
            emails, phones = identifiers(content, policy.get("allowed_email_domains", []) + (settings.get("practice_domains") or []))
            if emails or phones:
                decision, switch = "ask", None
                reason = ("This file would contain %d email address(es) and %d phone number(s). Client names and "
                          "contact details stay out of files; codes and initials are used instead. Allow only if "
                          "The practitioner asked for this." % (emails, phones))

    # 7. Private files that need the practitioner's say-so.
    if path_decision == "ask" and decision in ("allow", "standing"):
        decision, switch = resolve("setting:private_files", settings)
        reason = path_reason

    if decision in ("allow", "standing"):
        return 0
    return respond(decision, reason, switch)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001 - never break the session
        note("guard error: %s" % exc)
        sys.exit(0)
