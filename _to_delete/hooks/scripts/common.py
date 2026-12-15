"""Shared helpers for Temenara hooks.

Standard library only, so the hooks run wherever Python 3 is available.
Every hook fails open on its own errors (it prints a note to stderr and lets
the normal permission flow continue) so that a broken config never locks
The practitioner out of their tools. The one exception is the setup gate:
until a practice settings file with setup_complete: true exists, practice
actions are refused (see guard.py). The fixed denials live in
config/tool-policy.json.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN_ROOT = os.environ.get("CLAUDE_PLUGIN_ROOT") or os.path.abspath(os.path.join(HERE, "..", ".."))
# TEMENARA_CONFIG_DIR lets the tests point the hooks at another config folder.
CONFIG_DIR = os.environ.get("TEMENARA_CONFIG_DIR") or os.path.join(PLUGIN_ROOT, "config")

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
# UK, North American (US/CA) and Australian phone numbers.
PHONE_RE = re.compile(
    r"(?:\+44\s?\(?0?\)?\s?|\b0)(?:7\d{3}|1\d{3}|2\d)\s?\d{3}\s?\d{3,4}\b"
    r"|(?:\+1[\s.-]?)?\(?\b[2-9]\d{2}\)?[\s.-]\d{3}[\s.-]\d{4}\b"
    r"|(?:\+61\s?|\b0)[2-478](?:[\s-]?\d){8}\b")
SETTINGS_NAME = "temenara.local.md"
SERVER_PREFIX_RE = re.compile(r"^(?:claude_ai_|plugin_[a-z0-9-]+_)")
RECIPIENT_KEYS = ("to", "cc", "bcc")


def note(message):
    sys.stderr.write("temenara hook: %s\n" % message)


def load_config(name):
    path = os.path.join(CONFIG_DIR, name)
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    except Exception as exc:  # noqa: BLE001 - fail open, but say why
        note("could not read %s (%s)" % (name, exc))
        return {}


def settings_paths(cwd=""):
    """Where the practitioner's settings file may live, in the order searched."""
    paths = []
    if os.environ.get("TEMENARA_SETTINGS"):
        paths.append(os.environ["TEMENARA_SETTINGS"])
    for base in (cwd, os.environ.get("CLAUDE_PROJECT_DIR"), os.path.expanduser("~")):
        if base:
            paths.append(os.path.join(base, ".claude", SETTINGS_NAME))
    return paths


def _scalar(raw):
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "\"'":
        return raw[1:-1]
    low = raw.lower()
    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
        return False
    return raw


def parse_frontmatter(text):
    """Flat YAML frontmatter: 'key: value', 'key: [a, b]' and '# comments'. Nothing nested."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    data = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, raw = line.split(":", 1)
        raw = re.sub(r"\s+#.*$", "", raw) if not raw.strip().startswith(("'", '"')) else raw
        raw = raw.strip()
        if raw.startswith("[") and raw.endswith("]"):
            data[key.strip()] = [_scalar(x) for x in raw[1:-1].split(",") if x.strip()]
        else:
            data[key.strip()] = _scalar(raw)
    return data


def load_practice(cwd=""):
    """(path, settings) for the first practice settings file found, or (None, {})."""
    for path in settings_paths(cwd):
        if os.path.isfile(path):
            try:
                with open(path, "r", encoding="utf-8") as handle:
                    return path, parse_frontmatter(handle.read())
            except OSError as exc:
                note("could not read %s (%s)" % (path, exc))
    return None, {}


def practice_ready(practice):
    return practice.get("setup_complete") is True


def merged_settings(cwd=""):
    """Plugin defaults from config/settings.json, overridden by the practitioner's own settings file."""
    settings = load_config("settings.json")
    _, practice = load_practice(cwd)
    for key in ("outward_actions", "notion_writes", "accounting_writes", "private_files"):
        if practice.get(key) in ("ask", "remind"):
            settings[key] = practice[key]
    domains = practice.get("practice_domains")
    if isinstance(domains, str):
        domains = [domains]
    if domains:
        settings["practice_domains"] = [d for d in domains if d and "[" not in str(d)]
    if practice.get("client_code_regex"):
        settings["client_code_regex"] = practice["client_code_regex"]
    return settings, practice


def read_event():
    raw = sys.stdin.read()
    if not raw.strip():
        return {}
    try:
        event = json.loads(raw)
    except ValueError:
        note("hook input was not JSON")
        return {}
    return event if isinstance(event, dict) else {}


def normalise_tool(name):
    """Lower-case a tool name and drop a connector prefix such as claude_ai_ or plugin_x_."""
    lowered = str(name or "").lower()
    match = re.match(r"^mcp__(.+?)__(.+)$", lowered)
    if not match:
        return lowered
    server, tool = match.groups()
    return "mcp__%s__%s" % (SERVER_PREFIX_RE.sub("", server), tool)


def flatten(value):
    """All keys and scalar values of a JSON-like value, one per line."""
    parts = []

    def walk(item):
        if isinstance(item, dict):
            for key, inner in item.items():
                parts.append(str(key))
                walk(inner)
        elif isinstance(item, (list, tuple)):
            for inner in item:
                walk(inner)
        elif item is not None:
            parts.append(str(item))

    walk(value)
    return "\n".join(parts)


def compile_all(patterns, flags=re.I):
    compiled = []
    for pattern in patterns or []:
        try:
            compiled.append(re.compile(pattern, flags))
        except re.error as exc:
            note("bad pattern %r (%s)" % (pattern, exc))
    return compiled


def matched_terms(patterns, text, limit=4):
    """Short labels for the risk patterns found in text (never the surrounding text)."""
    found = []
    for pattern in patterns:
        match = pattern.search(text)
        if match:
            found.append(match.group(0).strip().lower()[:30])
            if len(found) >= limit:
                break
    return sorted(set(found))


def domain_allowed(email, allowed_domains):
    domain = email.lower().rsplit("@", 1)[-1]
    return any(domain == d or domain.endswith("." + d) for d in (x.lower() for x in allowed_domains or []))


def identifiers(text, allowed_domains):
    """Counts of email addresses (outside the allowed domains) and phone numbers."""
    emails = {e.lower() for e in EMAIL_RE.findall(text) if not domain_allowed(e, allowed_domains)}
    phones = set(PHONE_RE.findall(text))
    return len(emails), len(phones)


def recipient_groups(value):
    """One set of addresses per message: every dict that has to/cc/bcc keys is one message."""
    groups = []

    def walk(item):
        if isinstance(item, dict):
            keys = [k for k in item if str(k).lower() in RECIPIENT_KEYS]
            if keys:
                addresses = set()
                for key in keys:
                    addresses.update(a.lower() for a in EMAIL_RE.findall(flatten(item[key])))
                groups.append(addresses)
            for inner in item.values():
                walk(inner)
        elif isinstance(item, (list, tuple)):
            for inner in item:
                walk(inner)
        elif isinstance(item, str) and item.strip().startswith(("{", "[")):
            try:
                walk(json.loads(item))
            except ValueError:
                pass

    walk(value)
    return groups


def emit(payload):
    sys.stdout.write(json.dumps(payload))
    sys.stdout.flush()
