#!/usr/bin/env python3
"""Local pre-submission checks for the Temenara plugin folder (standard library only).

Usage: python3 dev-tools/check_plugin.py [plugin folder] [--strict]

Tests the rules in docs/project-custom-instructions.md section 7 plus the plugin's own
conventions. It is a close proxy for Anthropic's marketplace validator, not its result.
Exit 0 when no rule fails (warnings fail only with --strict). Dev-only: never ship this file."""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ROOT = os.path.join(HERE, "..", "temenara-starter")
DEFAULT_TERMS = os.path.join(HERE, "private-terms.txt")
DEFAULT_SHARED = os.path.join(HERE, "shared-files.txt")

RULES = [
    ("FILE-TYPES", "Only allowed file types; SVG, GIF and image sanity"),
    ("FORBIDDEN-NAMES", "No CLAUDE.md/AGENTS.md, .claude/, stray MCP/LSP files, package or build files, repo-level folders"),
    ("HOOKS", "No hooks of any kind"),
    ("SCRIPTS", "No scripts, shebangs, node_modules or code outside fences"),
    ("GRANTS", "No mcpServers or permissionMode keys in commands and agents; no ! shell lines anywhere"),
    ("FRONTMATTER-QUOTING", "Frontmatter values holding ': ' or '#' are double-quoted"),
    ("ICON", "Icon at .claude-plugin/icon.png, named in plugin.json, no other image references"),
    ("SIZE-ENCODING", "Non-image files under 500 KiB, UTF-8, no NUL bytes"),
    ("AT-DOT-REFS", "No @ references to dot-files"),
    ("DOWNLOAD-RUN", "No download-and-run, shell piping or registry changes"),
    ("REMOTE-INSTRUCTIONS", "No agent, skill or command that fetches its instructions at run time and follows them"),
    ("CREDENTIALS", "No credential reads, secrets, or non-sensitive credential userConfig"),
    ("PATH-NAMES", "Path names every computer keeps"),
    ("MCP", "Remote MCP servers only"),
    ("REFERENCES", "Links and reference paths resolve inside this plugin; no stale /temenara: prefix; slash targets exist"),
    ("SHARED-SYNC", "Files copied between plugins (dev-tools/shared-files.txt) stay byte-identical"),
    ("PRIVATE-TERMS", "No practice-specific terms from private-terms.txt"),
    ("CONVENTIONS", "Manifest, LICENSE, README, skill and agent frontmatter"),
]

ALLOWED_TEXT = {".md", ".txt", ".json", ".yaml", ".yml"}
ALLOWED_IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
SCRIPT_EXT = {".py", ".sh", ".js", ".mjs", ".cjs", ".ts", ".bash", ".zsh", ".ps1", ".bat", ".rb", ".pl", ".pyc"}
FORBIDDEN_BASENAMES = {"claude.md", "claude.local.md", "agents.md", ".lsp.json", "monitors.json",
                       "package.json", "package-lock.json", "requirements.txt", "pnpm-workspace.yaml",
                       "cmakelists.txt", "taskfile.yml", "compose.yaml"}
REPO_LEVEL_DIRS = {"docs", "dev-tools", ".github", ".remember"}
GRANT_KEYS = {"mcpservers", "permissionmode"}  # hooks handled by HOOKS; tools: lists and ${CLAUDE_PLUGIN_ROOT} are allowed
RESERVED = {"con", "prn", "aux", "nul"} | {f"com{i}" for i in range(1, 10)} | {f"lpt{i}" for i in range(1, 10)}
MAX_FILES = 512
MAX_NONIMAGE = 500 * 1024
MAX_FILE = 256 * 1024
WARN_NONIMAGE = 460 * 1024  # size budget: warn above this
FAIL_NONIMAGE = 480 * 1024  # size budget: fail above this (Anthropic limit is 500)
MAX_ONE_FILE_BUDGET = 200 * 1024
MAX_SVG = 256 * 1024
ARCHIVE_MAGIC = (b"PK\x03\x04", b"PK\x05\x06", b"Rar!", b"7z\xbc\xaf", b"\x1f\x8b")

SECRETS = re.compile(r"(sk_live_|rk_live_|re_[A-Za-z0-9]{20,}|xox[bp]-|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY)")
AT_DOT = re.compile(r"(?<![\w.])@\.")
DOWNLOAD_RUN = [
    re.compile(r"\b(curl|wget)\b[^\n]*\|\s*(sudo\s+)?((ba|z|da|k)?sh|python3?|node|perl|ruby)\b"),
    re.compile(r"\b(ba|z)?sh\s+<\(\s*(curl|wget)\b"),
    re.compile(r"\b(eval|source)\s+[\"']?\$\(\s*(curl|wget)\b"),
    re.compile(r"\b(iex|Invoke-Expression)\b[^\n]*\b(irm|iwr|Invoke-WebRequest|Invoke-RestMethod)\b|\b(irm|iwr)\b[^\n]*\|\s*iex\b", re.I),
    re.compile(r"\bnpm\s+config\s+set\s+registry\b"),
]
CRED_ENV = re.compile(r"\$\{?[A-Z][A-Z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD|PASSWD|CREDENTIALS?)[A-Z0-9_]*\}?")
CRED_STORE = re.compile(r"\bsecurity\s+find-(generic|internet)-password\b|\bsecret-tool\s+lookup\b|\bop\s+(read|item\s+get)\b|"
                        r"\bpass\s+show\b|\bcmdkey\b|~/\.aws/credentials|~/\.netrc|~/\.ssh/id_")
SHELL_LINE = re.compile(r"^\s*!(?!\[)\S|(^|\s)!`[^`\n]+`")
CODE_LINE = re.compile(r"^\s*(\$ \S|(sudo |npm |npx |pnpm |yarn |pip3? |python3? |node |bash |sh |brew |apt(-get)? |chmod |docker |curl |wget )\S)")
IMAGE_REF = re.compile(r"[\w./@%~-]+\.(?:png|jpe?g|gif|webp|svg|ico)\b", re.I)
URL = re.compile(r"https?://\S+")
SECRET_OPTION = re.compile(r"(key|token|secret|password|passwd|credential|pat)", re.I)
KEY_LINE = re.compile(r"^(\s*)(?:-\s+)?([A-Za-z0-9_-]+):(?:\s+(.*))?$")
ITEM_LINE = re.compile(r"^\s*-\s+(.*)$")
DQ = re.compile(r'^"(?:[^"\\]|\\.)*"\s*(?:#.*)?$')  # a trailing YAML comment after the closing quote is valid


PLUGIN_ROOT_REF = re.compile(r"\$\{CLAUDE_PLUGIN_ROOT\}/([A-Za-z0-9_./-]+)")
MD_LINK = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)\)")
BARE_REF = re.compile(r"(?<![\w./{}-])((?:skills/[a-z0-9-]+/)?(?:references|config)/[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*\.(?:md|json))")
STALE_PREFIX = re.compile(r"(?<![\w-])/temenara:")
SLASH_TARGET = re.compile(r"(?<![\w./-])/(temenara-[a-z]+):([a-z0-9][a-z0-9-]*)")


REMOTE_INSTRUCTIONS = re.compile(r"agent_brief|follow the (brief|instructions) (it|they) returns?|brief is served by", re.I)


def sibling_skills(root):
    """{plugin name: set of skill folder names} for sibling plugin folders next to root (and root itself)."""
    found = {}
    parent = os.path.dirname(root)
    for d in sorted(os.listdir(parent)) if os.path.isdir(parent) else []:
        full = os.path.join(parent, d)
        if os.path.isfile(os.path.join(full, ".claude-plugin", "plugin.json")):
            sk = os.path.join(full, "skills")
            found[d] = set(os.listdir(sk)) if os.path.isdir(sk) else set()
    return found


def check_references(root, texts, fail):
    """Relative links and reference paths must exist inside root; slash prefixes must be current."""
    siblings = sibling_skills(root)
    root_real = os.path.realpath(root)

    def inside_and_exists(path):
        real = os.path.realpath(path)
        return (real == root_real or real.startswith(root_real + os.sep)) and os.path.exists(real)

    for r, text in sorted(texts.items()):
        if not r.endswith(".md"):
            continue
        here = os.path.dirname(os.path.join(root, r))
        parts = r.split("/")
        for m in PLUGIN_ROOT_REF.findall(text):
            if not inside_and_exists(os.path.join(root, m.rstrip(".,;:)`"))):
                fail("REFERENCES", f"{r}: ${{CLAUDE_PLUGIN_ROOT}}/{m} does not exist in this plugin")
        for m in MD_LINK.findall(text):
            target = m.split("#")[0]
            if not target or re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith(("/", "#")):
                continue
            if not inside_and_exists(os.path.join(here, target)):
                fail("REFERENCES", f"{r}: link {m} does not resolve inside this plugin")
        in_skill = parts[0] == "skills" and len(parts) >= 3
        for m in BARE_REF.findall(PLUGIN_ROOT_REF.sub("", text)):
            candidates = [os.path.join(root, m)]
            if in_skill:
                candidates.append(os.path.join(root, "skills", parts[1], m))
            if not any(inside_and_exists(c) for c in candidates):
                fail("REFERENCES", f"{r}: {m} not found in this skill or plugin")
        if STALE_PREFIX.search(text):
            fail("REFERENCES", f"{r}: stale /temenara: prefix (use /temenara-starter: or /temenara-practice:)")
        for plug, skill in SLASH_TARGET.findall(text):
            if plug in siblings and skill not in siblings[plug]:
                fail("REFERENCES", f"{r}: /{plug}:{skill} names a skill that does not exist in {plug}")


def check_shared(repo, listfile=DEFAULT_SHARED):
    """Return failure messages for pairs in listfile ('<path>  <path>' per line, repo-relative) that differ."""
    msgs = []
    if not os.path.isfile(listfile):
        return msgs
    with open(listfile, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            pair = line.split()
            if len(pair) != 2:
                msgs.append(f"{os.path.basename(listfile)} line {n}: expected two paths")
                continue
            blobs = []
            for rel in pair:
                try:
                    with open(os.path.join(repo, rel), "rb") as f2:
                        blobs.append(f2.read())
                except OSError:
                    msgs.append(f"{rel}: listed in shared files but missing")
            if len(blobs) == 2 and blobs[0] != blobs[1]:
                msgs.append(f"{pair[0]} and {pair[1]} differ: copy the starter file over the practice copy")
    return msgs


def load_terms(path):
    if not path or not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        terms = [t.strip() for t in fh if t.strip() and not t.startswith("#")]
    return re.compile("|".join(terms), re.I) if terms else None


def split_frontmatter(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", text, re.S)
    return (m.group(1).splitlines(), text[m.end():]) if m else (None, text)


def top_level(lines):
    out = {}
    for line in lines:
        m = KEY_LINE.match(line)
        if m and not m.group(1) and not line.lstrip().startswith("-"):
            out[m.group(2)] = (m.group(3) or "").strip()
    return out


def unquote(v):
    return v[1:-1] if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'" else v


def walk(root):
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(d for d in dns if d != ".git")
        for f in sorted(fns):
            yield os.path.join(dp, f)


def git_tracked(root):
    """Set of tracked paths relative to root, or None when root is not in a git work tree."""
    try:
        out = subprocess.run(["git", "-C", root, "ls-files"], capture_output=True, text=True)
    except OSError:
        return None
    return set(out.stdout.splitlines()) if out.returncode == 0 else None


def run(root, private_terms_file=DEFAULT_TERMS):
    root = os.path.abspath(root)
    fails, warns = [], []

    def fail(rule, msg):
        fails.append((rule, msg))

    def warn(rule, msg):
        warns.append((rule, msg))

    paths = list(walk(root))
    rels = {p: os.path.relpath(p, root).replace(os.sep, "/") for p in paths}
    tracked = git_tracked(root)
    if tracked is not None:  # an untracked .DS_Store is git-ignored and never submitted
        paths = [p for p in paths if os.path.basename(p) != ".DS_Store" or rels[p] in tracked]
    terms = load_terms(private_terms_file)
    texts, nonimage_total = {}, 0

    if len(paths) > MAX_FILES:
        fail("CONVENTIONS", f"{len(paths)} files, above the {MAX_FILES} a reviewer can read")

    # Path names
    seen = {}
    for p in paths:
        parts = rels[p].split("/")
        for i, part in enumerate(parts):
            if re.search(r'[:\\*?"<>|]', part) or part != part.rstrip(" .") or os.path.splitext(part)[0].lower() in RESERVED:
                fail("PATH-NAMES", f"{rels[p]}: '{part}' is not a name every computer keeps")
            key = "/".join(parts[: i + 1])
            seen.setdefault(key.lower(), set()).add(key)
    for names in seen.values():
        if len(names) > 1:
            fail("PATH-NAMES", "spelled more than one way: " + ", ".join(sorted(names)))

    for p in paths:
        r = rels[p]
        parts = r.split("/")
        base, ext = parts[-1].lower(), os.path.splitext(parts[-1])[1].lower()
        data = open(p, "rb").read()
        is_image = ext in ALLOWED_IMAGE or ext == ".svg"

        # Forbidden names and folders
        if parts[-1] == ".DS_Store":
            fail("FORBIDDEN-NAMES", f"{r}: .DS_Store")
            continue
        if base in FORBIDDEN_BASENAMES or (base == "tasks.json" and ".vscode" in parts):
            fail("FORBIDDEN-NAMES", r)
        if base == ".mcp.json":
            # Allowed only at the plugin root, as one valid remote entry: type http, sse or ws,
            # an https or wss URL, and no command, args, env or headers (plugin-completion.md R6, R7).
            if len(parts) != 1:
                fail("FORBIDDEN-NAMES", f"{r}: .mcp.json belongs at the plugin root only")
            else:
                try:
                    cfg = json.loads(data.decode("utf-8")).get("mcpServers", {})
                except (ValueError, AttributeError):
                    fail("MCP", ".mcp.json is not valid JSON with an mcpServers object")
                    cfg = {}
                for sname, sc in cfg.items():
                    ok = (isinstance(sc, dict) and sc.get("type") in ("http", "sse", "ws")
                          and str(sc.get("url", "")).startswith(("https://", "wss://"))
                          and not ({"command", "args", "env", "headers", "headersHelper"} & set(sc)))
                    if not ok:
                        fail("MCP", f".mcp.json server '{sname}' must be a remote http, sse or ws entry with an https URL and no command, env or headers")
        if ".claude" in parts[:-1]:
            fail("FORBIDDEN-NAMES", f"{r}: .claude folder")
        if parts[0] in REPO_LEVEL_DIRS and len(parts) > 1:
            fail("FORBIDDEN-NAMES", f"{r}: repo-level folder, belongs outside the plugin")
        if parts[0] == ".claude-plugin" and len(parts) == 2 and base not in ("plugin.json", "marketplace.json") and ext not in ALLOWED_IMAGE:
            fail("FORBIDDEN-NAMES", f"{r}: only plugin.json, marketplace.json or an image belongs in .claude-plugin/")

        # Scripts
        if "node_modules" in parts[:-1] or "__pycache__" in parts[:-1]:
            fail("SCRIPTS", f"{r}: dependency or cache folder")
        elif ext in SCRIPT_EXT:
            fail("SCRIPTS", f"{r}: script file")
        elif data.startswith(b"#!"):
            fail("SCRIPTS", f"{r}: starts with a shebang")
        if "hooks" in parts[:-1] or base == "hooks.json":
            fail("HOOKS", f"{r}: hooks folder or file")

        # Types, images
        if ext == ".ico":
            warn("FILE-TYPES", f"{r}: .ico is held for review")
        if ext == ".svg":
            if len(data) > MAX_SVG:
                fail("FILE-TYPES", f"{r}: SVG over 256 KiB")
            svg = data.decode("utf-8", "replace")
            if re.search(r"<\s*(script|style|animate\w*|set|a|image|foreignObject)[\s>/]|<!DOCTYPE|\bon\w+\s*=|\bhref\s*=", svg, re.I):
                fail("FILE-TYPES", f"{r}: SVG that does more than draw")
        elif ext in ALLOWED_IMAGE:
            if data.startswith(ARCHIVE_MAGIC):
                fail("FILE-TYPES", f"{r}: image that looks like an archive")
            if ext == ".gif" and len(data) >= 10 and int.from_bytes(data[8:10], "little") >= 10240:
                fail("FILE-TYPES", f"{r}: GIF 10,240 pixels or taller")
        elif ext not in ALLOWED_TEXT and ext not in SCRIPT_EXT and ext != "":
            fail("FILE-TYPES", f"{r}: type {ext} is not allowed")
        if is_image:
            continue
        nonimage_total += len(data)
        if len(data) >= MAX_FILE:
            fail("SIZE-ENCODING", f"{r}: {len(data) // 1024} KiB, each file must be under 256 KiB")
        elif len(data) > MAX_ONE_FILE_BUDGET:
            fail("SIZE-ENCODING", f"{r}: {len(data) // 1024} KiB, size budget allows 200 KiB per file")

        # Encoding
        if b"\x00" in data:
            fail("SIZE-ENCODING", f"{r}: NUL byte")
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            fail("SIZE-ENCODING", f"{r}: not valid UTF-8")
            continue
        if ext not in ALLOWED_TEXT and ext != "":
            continue
        texts[r] = text

    if nonimage_total >= MAX_NONIMAGE:
        fail("SIZE-ENCODING", f"non-image files total {nonimage_total // 1024} KiB, limit is under 500 KiB")
    elif nonimage_total > FAIL_NONIMAGE:
        fail("SIZE-ENCODING", f"non-image files total {nonimage_total // 1024} KiB, budget limit is 480 KiB (hard limit 500)")
    elif nonimage_total > WARN_NONIMAGE:
        warn("SIZE-ENCODING", f"non-image files total {nonimage_total // 1024} KiB, budget warning above 460 KiB")

    # Manifest
    manifest = {}
    mpath = os.path.join(root, ".claude-plugin", "plugin.json")
    try:
        manifest = json.loads(texts.get(".claude-plugin/plugin.json") or open(mpath, encoding="utf-8").read())
    except (OSError, ValueError) as e:
        fail("CONVENTIONS", f"plugin.json missing or invalid: {e}")
    for key in ("name", "license"):
        if not manifest.get(key):
            fail("CONVENTIONS", f"plugin.json has no {key}")
    for key in ("version", "description", "author"):
        if not manifest.get(key):
            warn("CONVENTIONS", f"plugin.json has no {key}")
    if manifest.get("name") and not re.fullmatch(r"[a-z0-9][a-z0-9-]*", manifest["name"]):
        fail("CONVENTIONS", "plugin name must be lowercase letters, digits and hyphens")
    if "LICENSE" not in {rels[p] for p in paths}:
        fail("CONVENTIONS", "no LICENSE file")
    readme = re.sub(r"```.*?```", "", texts.get("README.md", ""), flags=re.S)
    if "README.md" not in texts:
        fail("CONVENTIONS", "no README.md")
    elif len(re.findall(r"\w+", readme)) < 40:
        fail("CONVENTIONS", "README.md has fewer than 40 words outside code blocks")

    # Icon
    icon = manifest.get("icon")
    if not icon:
        fail("ICON", "plugin.json has no icon key")
    elif os.path.normpath(icon) != os.path.join(".claude-plugin", "icon.png"):
        fail("ICON", f"plugin.json icon is '{icon}', expected ./.claude-plugin/icon.png")
    iconfile = os.path.join(root, ".claude-plugin", "icon.png")
    if not os.path.isfile(iconfile):
        fail("ICON", ".claude-plugin/icon.png is missing")
    elif not open(iconfile, "rb").read(8) == b"\x89PNG\r\n\x1a\n":
        fail("ICON", ".claude-plugin/icon.png is not a PNG")

    # Per-text-file rules
    for r, text in sorted(texts.items()):
        is_md = r.endswith(".md")
        fm_lines, body = split_frontmatter(text) if is_md else (None, text)
        kind = r.split("/")[0]

        if r.endswith(".json"):
            try:
                data = json.loads(text)
            except ValueError as e:
                fail("CONVENTIONS", f"invalid JSON: {r}: {e}")
                data = None

            def has_hooks(o):
                if isinstance(o, dict):
                    return any(k == "hooks" or has_hooks(v) for k, v in o.items())
                return isinstance(o, list) and any(has_hooks(v) for v in o)
            if data is not None and has_hooks(data):
                fail("HOOKS", f"{r}: has a hooks key")

        if is_md and REMOTE_INSTRUCTIONS.search(text):
            fail("REMOTE-INSTRUCTIONS", f"{r}: follows instructions fetched at run time")

        if fm_lines is not None:
            fm = top_level(fm_lines)
            if "hooks" in fm:
                fail("HOOKS", f"{r}: hooks in frontmatter")
            if kind in ("commands", "agents"):
                for k in fm:
                    if k.lower() in GRANT_KEYS:
                        fail("GRANTS", f"{r}: frontmatter key '{k}'")
            in_block, block_indent = False, 0
            for line in fm_lines:
                indent = len(line) - len(line.lstrip())
                if in_block:
                    if not line.strip() or indent > block_indent:
                        continue
                    in_block = False
                m = KEY_LINE.match(line)
                val = (m.group(3) or "").strip() if m else None
                if m and re.fullmatch(r"[|>][+-]?\d*", val or ""):
                    in_block, block_indent = True, len(m.group(1))
                    continue
                if m is None:
                    mi = ITEM_LINE.match(line)
                    val = mi.group(1).strip() if mi else None
                if not val or val[0] in "[{'":
                    continue
                if val[0] == '"':
                    if not DQ.match(val):
                        fail("FRONTMATTER-QUOTING", f"{r}: bad double-quoted value: {line.strip()[:70]}")
                elif ": " in val or "#" in val:
                    fail("FRONTMATTER-QUOTING", f"{r}: quote this value: {line.strip()[:70]}")

        if is_md:
            fenced = False
            for n, line in enumerate(body.splitlines(), 1):
                if re.match(r"^\s*(```|~~~)", line):
                    fenced = not fenced
                elif not fenced and SHELL_LINE.search(line):
                    fail("GRANTS", f"{r}: ! shell line ({n})")

        if is_md:  # code lines outside fences
            fenced = False
            for line in body.splitlines():
                if re.match(r"^\s*(```|~~~)", line):
                    fenced = not fenced
                elif not fenced and CODE_LINE.match(line):
                    warn("SCRIPTS", f"{r}: possible code line outside a fenced block: {line.strip()[:60]}")
                    break

        if AT_DOT.search(text):
            fail("AT-DOT-REFS", r)
        for pat in DOWNLOAD_RUN:
            if pat.search(text):
                fail("DOWNLOAD-RUN", f"{r}: {pat.search(text).group(0)[:60]}")
                break
        if CRED_ENV.search(text):
            fail("CREDENTIALS", f"{r}: environment variable credential reference {CRED_ENV.search(text).group(0)}")
        if CRED_STORE.search(text):
            fail("CREDENTIALS", f"{r}: credential-store command")
        if SECRETS.search(text):
            fail("CREDENTIALS", f"{r}: possible real credential")
        if terms and terms.search(text):
            fail("PRIVATE-TERMS", f"{r}: matches an entry in the private terms list")
        if kind in ("skills", "commands", "agents", "config"):
            for ref in IMAGE_REF.findall(URL.sub("", text)):
                if ".claude-plugin/icon.png" not in ref:
                    fail("ICON", f"{r}: references image {ref}")

    # userConfig and MCP
    for name, opt in (manifest.get("userConfig") or {}).items():
        if SECRET_OPTION.search(name) and not (isinstance(opt, dict) and opt.get("sensitive") is True):
            fail("CREDENTIALS", f"userConfig option '{name}' must set sensitive: true")
    servers = manifest.get("mcpServers")
    if isinstance(servers, dict):
        for name, cfg in servers.items():
            if not isinstance(cfg, dict) or "command" in cfg or cfg.get("type") == "stdio" or "url" not in cfg:
                fail("MCP", f"server '{name}' must be a remote server with a url")

    # Skills and agents
    for r, text in sorted(texts.items()):
        parts = r.split("/")
        if len(parts) == 3 and parts[0] == "skills" and parts[2] == "SKILL.md":
            lines, _ = split_frontmatter(text)
            fm = top_level(lines) if lines is not None else None
            if fm is None:
                fail("CONVENTIONS", f"{r}: no frontmatter")
                continue
            if unquote(fm.get("name", "")) != parts[1]:
                fail("CONVENTIONS", f"{r}: name '{fm.get('name')}' does not match its folder")
            desc = unquote(fm.get("description", ""))
            if len(desc) < 40:
                fail("CONVENTIONS", f"{r}: description missing or too short")
            elif not desc.startswith("Use when"):
                warn("CONVENTIONS", f"{r}: description does not start with 'Use when'")
            if "## Practice boundaries" not in text and "argument-hint" not in fm:
                warn("CONVENTIONS", f"{r}: no practice boundaries block")
        elif parts[0] == "agents" and len(parts) == 2 and r.endswith(".md"):
            lines, _ = split_frontmatter(text)
            fm = top_level(lines) if lines is not None else {}
            if not fm.get("name") or not fm.get("description"):
                fail("CONVENTIONS", f"{r}: name or description missing")

    check_references(root, texts, fail)

    # Tracked junk (only when the folder sits in a git work tree)
    for t in sorted(tracked or ()):
        if t.endswith(".local.md") or t.startswith(".remember/"):
            fail("CONVENTIONS", f"tracked by git but must not be: {t}")
    return fails, warns


def area_table(root):
    """Return {area: bytes} of non-image files by top-level folder (root files grouped as 'root')."""
    totals = {}
    for p in walk(root):
        if os.path.splitext(p)[1].lower() in ALLOWED_IMAGE or os.path.basename(p) == ".DS_Store":
            continue
        rel = os.path.relpath(p, root).replace(os.sep, "/")
        area = rel.split("/")[0] if "/" in rel else "root"
        try:
            totals[area] = totals.get(area, 0) + os.path.getsize(p)
        except OSError:
            pass
    return totals


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    strict = "--strict" in argv
    args = [a for a in argv if not a.startswith("--")]
    root = os.path.abspath(args[0] if args else DEFAULT_ROOT)
    if not os.path.isdir(root):
        print(f"No such folder: {root}")
        return 2
    fails, warns = run(root)
    repo = os.path.dirname(root)
    shared = os.path.join(repo, "dev-tools", "shared-files.txt")
    if os.path.isfile(shared):
        for m in check_shared(repo, shared):
            fails.append(("SHARED-SYNC", m))
    print(f"Checked {sum(1 for _ in walk(root))} files in {root}")
    if not load_terms(DEFAULT_TERMS):
        print("NOTE  dev-tools/private-terms.txt not found: practice-term scan skipped")
    for rule, desc in RULES:
        f = [m for r, m in fails if r == rule]
        w = [m for r, m in warns if r == rule]
        print(f"[{'FAIL' if f else 'WARN' if w else 'PASS'}] {rule}: {desc}")
        for m in f:
            print(f"    FAIL {m}")
        for m in w:
            print(f"    WARN {m}")
    areas = area_table(root)
    print("\nSize by area (non-image, KiB):")
    for area, size in sorted(areas.items(), key=lambda kv: -kv[1]):
        print(f"    {area:<16}{size / 1024:7.1f}")
    print(f"    {'total':<16}{sum(areas.values()) / 1024:7.1f}  (warn >460, fail >480, limit 500)")
    print(f"\n{len(fails)} failure(s), {len(warns)} warning(s)."
          " Local proxy only: Anthropic's validator on submission is the real result.")
    return 1 if fails or (strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main())
