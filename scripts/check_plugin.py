#!/usr/bin/env python3
"""Pre-release checks for Temenara.

Covers the Claude plugin directory's pre-submission checks that can run locally, plus the
plugin's own conventions. Usage: python3 scripts/check_plugin.py [plugin folder]
Exit code 0 when every check passes (warnings don't fail)."""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))
SKIP_DIRS = {".git", ".remember", "__pycache__", "out", "handoffs"}  # handoffs: git-ignored session notes
IGNORED = {".DS_Store", "private-terms.txt"}
MAX_BYTES = 256 * 1024
MAX_FILES = 512
ALLOWED_BINARY = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".woff", ".woff2", ".ttf", ".otf"}
TEXT = {".md", ".json", ".py", ".txt", ".html", ".sh", ".yml", ".yaml", ".toml", ""}
# Details of the practice the plugin was first built for. None may ship. The list stays out of
# git (scripts/private-terms.txt, one regex per line) so the repo never names that practice.
_terms_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "private-terms.txt")
_terms = [t.strip() for t in open(_terms_file)] if os.path.exists(_terms_file) else []
_terms = [t for t in _terms if t and not t.startswith("#")]
PRIVATE_TERMS = re.compile("|".join(_terms), re.I) if _terms else None
SECRETS = re.compile(r"(sk_live_|rk_live_|re_[A-Za-z0-9]{20,}|xox[bp]-|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY)")
WRITE_TOOLS = re.compile(r"\b(Edit|Write|MultiEdit|NotebookEdit|Bash)\b")

fails, warns = [], []


def fail(msg):
    fails.append(msg)


def files():
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for f in fns:
            if f not in IGNORED and not f.endswith((".pyc", ".plugin")) and not f.endswith(".local.md"):
                yield os.path.join(dp, f)


def rel(p):
    return os.path.relpath(p, ROOT)


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        if _ and not line.startswith((" ", "\t", "-")):
            out[k.strip()] = v.strip()
    return out


all_files = list(files())
if not PRIVATE_TERMS:
    warns.append("scripts/private-terms.txt not found: practice-term scan skipped")

# 1. Manifest
mpath = os.path.join(ROOT, ".claude-plugin", "plugin.json")
try:
    manifest = json.load(open(mpath))
except Exception as e:  # noqa: BLE001
    manifest = {}
    fail(f"plugin.json missing or invalid: {e}")
for key in ("name", "version", "description", "author", "license"):
    if not manifest.get(key):
        (fail if key in ("name", "license") else warns.append)(f"plugin.json has no {key}")
if manifest.get("name") and not re.fullmatch(r"[a-z0-9][a-z0-9-]*", manifest["name"]):
    fail("plugin name must be lowercase letters, digits and hyphens")
if not os.path.exists(os.path.join(ROOT, "LICENSE")):
    fail("no LICENSE file")

# 2. README: at least 40 words outside code blocks
try:
    readme = re.sub(r"```.*?```", "", open(os.path.join(ROOT, "README.md")).read(), flags=re.S)
    if len(re.findall(r"\w+", readme)) < 40:
        fail("README.md has fewer than 40 words outside code blocks")
except FileNotFoundError:
    fail("no README.md")

# 3. Files: count, size, binaries, names, JSON, secrets, private terms
if len(all_files) > MAX_FILES:
    fail(f"{len(all_files)} files (directory holds above {MAX_FILES} for review)")
for p in all_files:
    r, ext = rel(p), os.path.splitext(p)[1].lower()
    if any(not re.fullmatch(r"[A-Za-z0-9._-]+", part) for part in r.split(os.sep)[:-1]):
        fail(f"folder name with characters other than letters, digits, dots, hyphens, underscores: {r}")
    size = os.path.getsize(p)
    if size > MAX_BYTES and ext not in ALLOWED_BINARY:
        fail(f"over 256 KiB: {r} ({size // 1024} KiB)")
    if ext not in TEXT and ext not in ALLOWED_BINARY:
        fail(f"binary type the directory holds for review: {r}")
    if ext in TEXT:
        text = open(p, encoding="utf-8", errors="replace").read()
        if ext == ".json":
            try:
                json.loads(text)
            except ValueError as e:
                fail(f"invalid JSON: {r}: {e}")
        if r == os.path.join("scripts", "check_plugin.py"):
            continue  # holds the secret patterns themselves
        for m in PRIVATE_TERMS.finditer(text) if PRIVATE_TERMS else ():
            fail(f"practice-specific term '{m.group(0)}' in {r}")
        if SECRETS.search(text):
            fail(f"possible credential in {r}")

# 4. .DS_Store must not be tracked by git
if os.path.isdir(os.path.join(ROOT, ".git")):
    tracked = subprocess.run(["git", "-C", ROOT, "ls-files"], capture_output=True, text=True).stdout.splitlines()
    for t in tracked:
        if t.endswith(".DS_Store") or t.endswith(".local.md") or t.startswith(".remember/"):
            fail(f"tracked by git but must not be: {t}")

# 5. Hooks: only ${CLAUDE_PLUGIN_ROOT}, no inline python -c, scripts exist
try:
    hooks = json.load(open(os.path.join(ROOT, "hooks", "hooks.json")))
    for event, groups in hooks.get("hooks", {}).items():
        for g in groups:
            for h in g.get("hooks", []):
                cmd = h.get("command", "")
                if h.get("type") != "command":
                    continue
                if re.search(r"\$\{?(?!CLAUDE_PLUGIN_ROOT\b)[A-Z_]+", cmd):
                    fail(f"{event} hook uses a variable other than CLAUDE_PLUGIN_ROOT: {cmd}")
                if re.search(r"python3?\s+-c\b", cmd):
                    fail(f"{event} hook runs inline code: {cmd}")
                for path in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([^\s\"']+)", cmd):
                    if not os.path.exists(os.path.join(ROOT, path)):
                        fail(f"{event} hook points to a missing file: {path}")
except Exception as e:  # noqa: BLE001
    fail(f"hooks/hooks.json missing or invalid: {e}")

# 6. Skills: frontmatter name matches folder, description present, boundaries block
for d in sorted(os.listdir(os.path.join(ROOT, "skills"))):
    sp = os.path.join(ROOT, "skills", d, "SKILL.md")
    if not os.path.isfile(sp):
        continue
    text = open(sp).read()
    fm = frontmatter(text)
    if not fm:
        fail(f"skills/{d}: no frontmatter")
        continue
    if fm.get("name") != d:
        fail(f"skills/{d}: name '{fm.get('name')}' does not match its folder")
    if len(fm.get("description", "")) < 40:
        fail(f"skills/{d}: description missing or too short")
    # command skills (argument-hint) hand off to a hub skill that carries the block
    if "## Practice boundaries" not in text and "argument-hint" not in fm:
        warns.append(f"skills/{d}: no practice boundaries block")

# 7. Agents: read-only tools
for a in sorted(os.listdir(os.path.join(ROOT, "agents"))):
    text = open(os.path.join(ROOT, "agents", a)).read()
    fm = frontmatter(text) or {}
    if not fm.get("name") or not fm.get("description"):
        fail(f"agents/{a}: name or description missing")
    tools_block = re.search(r"^tools:(.*?)(?=^\w|\Z)", re.match(r"^---\n(.*?)\n---", text, re.S).group(1), re.S | re.M)
    if not tools_block:
        fail(f"agents/{a}: no tools list (agents must list read-only tools)")
    elif WRITE_TOOLS.search(tools_block.group(1)):
        fail(f"agents/{a}: lists a write-capable tool")

print(f"Checked {len(all_files)} files in {ROOT}")
for w in warns:
    print("WARN ", w)
for f in fails:
    print("FAIL ", f)
print("PASS: all checks" if not fails else f"{len(fails)} check(s) failed")
sys.exit(1 if fails else 0)
