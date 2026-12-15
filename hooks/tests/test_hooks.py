#!/usr/bin/env python3
"""Tests for Temenara hooks.

Run:  python3 hooks/tests/test_hooks.py      (from the plugin folder)

Each case feeds one sample event to a hook script, the way Claude Code does,
and checks the outcome: deny, ask, remind (a note, no prompt), context (a note
from a non-tool hook) or silent (no output: the normal permission flow).
No case calls a real connector. Every case runs against a sample practice
settings file (FIXTURE below: no real practice, client or contact details)
and a copy of the config with the example standing approvals switched on,
except the SETUP cases, which check the setup gate with no settings file.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCRIPTS = os.path.join(ROOT, "hooks", "scripts")
FIXTURE = """---
setup_complete: true
practice_name: "Example Therapy Practice"
country: UK
ethics_bodies: [BACP]
practice_domains: [example-practice.test]
client_code_regex: '\\b(?:CPL|IND)-\\d{3}\\b'
outward_actions: ask
notion_writes: remind
accounting_writes: remind
private_files: remind
---
# Practice details
Sample settings for tests only.
"""
TMP = tempfile.mkdtemp()
SETTINGS_FILE = os.path.join(TMP, "practice", ".claude", "temenara.local.md")
NO_SETTINGS = os.path.join(TMP, "none", ".claude", "temenara.local.md")
UNFINISHED = os.path.join(TMP, "unfinished", ".claude", "temenara.local.md")
CONFIG = os.path.join(TMP, "config")


def prepare():
    """Write the sample settings files and a config copy with the example standing approvals on."""
    for path, text in ((SETTINGS_FILE, FIXTURE), (UNFINISHED, FIXTURE.replace("setup_complete: true", "setup_complete: false"))):
        os.makedirs(os.path.dirname(path))
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    shutil.copytree(os.path.join(ROOT, "config"), CONFIG)
    path = os.path.join(CONFIG, "settings.json")
    with open(path, encoding="utf-8") as fh:
        settings = json.load(fh)
    for standing in settings["standing_approvals"]:
        standing["enabled"] = True
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(settings, fh)


def run(script, event, config_dir=None, settings_file=None):
    env = dict(os.environ, CLAUDE_PLUGIN_ROOT=ROOT, HOME=os.path.join(TMP, "home"),
               TEMENARA_CONFIG_DIR=config_dir or CONFIG,
               TEMENARA_SETTINGS=settings_file or SETTINGS_FILE)
    env.pop("CLAUDE_PROJECT_DIR", None)
    proc = subprocess.run([sys.executable, os.path.join(SCRIPTS, script)], input=json.dumps(event),
                          capture_output=True, text=True, env=env, timeout=20)
    if proc.returncode != 0:
        return "exit-%d" % proc.returncode, proc.stderr
    out = proc.stdout.strip()
    if not out:
        return "silent", proc.stderr
    data = json.loads(out)
    specific = data.get("hookSpecificOutput", {})
    if specific.get("permissionDecision"):
        return specific["permissionDecision"], specific.get("permissionDecisionReason", "")
    if specific.get("additionalContext"):
        return ("remind" if specific.get("hookEventName") == "PreToolUse" else "context"), specific["additionalContext"]
    return "other", out


def pre(tool, tool_input, cwd="/home/user"):
    return {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": tool_input, "cwd": cwd}


CLIENT = "client.one@example.net"
PARTNER = "client.two@example.net"
THIRD = "someone.else@example.net"
INBOX = "practice-inbox@example-practice.test"

GUARD = [
    # ---- outgoing email
    ("client email needs approval", pre("mcp__Resend__send-email", {"from": INBOX, "to": [CLIENT], "template": {"id": "session-change", "variables": {"CLIENT_NAME": "Sam"}}}), "ask"),
    ("Zoom reminder routine (session-reminder) to a couple", pre("mcp__Resend__send-email", {"from": INBOX, "to": [CLIENT, PARTNER], "template": {"id": "session-reminder", "variables": {"CLIENT_NAME": "Sam and Alex", "ZOOM_LINK": "https://us02web.zoom.us/meeting/register/abc"}}}), "silent"),
    ("payment reminder routine", pre("mcp__resend__send-email", {"from": "invoices@example-practice.test", "to": CLIENT, "template": {"id": "payment-past-due", "variables": {"AMOUNT": "£90.00"}}}), "silent"),
    ("internal summary to the practice inbox", pre("mcp__Resend__send-email", {"from": INBOX, "to": INBOX, "subject": "Zoom reminders for 11 December", "text": "Sent: B&S 19:15. Held: none. IND-002 ok."}), "silent"),
    ("one email to three clients", pre("mcp__Resend__send-email", {"from": INBOX, "to": [CLIENT, PARTNER], "bcc": [THIRD], "template": {"id": "session-reminder"}}), "ask"),
    ("unfilled placeholder", pre("mcp__Resend__send-email", {"from": INBOX, "to": CLIENT, "html": "Hello [FIRST NAME], see you soon"}), "deny"),
    ("lower-case [link] in normal text is not a placeholder", pre("mcp__Resend__send-email", {"from": INBOX, "to": INBOX, "text": "see the [link] above"}), "silent"),
    ("host Zoom link to a client", pre("mcp__Resend__send-email", {"from": INBOX, "to": CLIENT, "template": {"id": "online-session-link", "variables": {"ZOOM_LINK": "https://us02web.zoom.us/j/00000000000"}}}), "deny"),
    ("client code in a client email", pre("mcp__Resend__send-email", {"from": INBOX, "to": CLIENT, "template": {"id": "payment-reminder", "variables": {"BODY_1": "Your account CPL-004"}}}), "ask"),
    ("risk words in a client email", pre("mcp__Resend__send-email", {"from": INBOX, "to": CLIENT, "html": "I was sorry to hear about the self-harm"}), "ask"),
    ("broadcast always asks", pre("mcp__Resend__send-broadcast", {"broadcastId": "b_1"}), "ask"),
    ("batch send with one bad item asks", pre("mcp__Resend__send-batch-emails", {"emails": [{"to": CLIENT, "template": {"id": "session-reminder"}}, {"to": [CLIENT, PARTNER, THIRD], "template": {"id": "session-reminder"}}]}), "ask"),
    ("Gmail send asks", pre("mcp__Gmail__send_message", {"to": CLIENT, "body": "Hello"}), "ask"),
    ("Gmail read asks", pre("mcp__Gmail__get_message", {"id": "m1"}), "ask"),
    ("Gmail trash denied", pre("mcp__Gmail__trash_message", {"id": "m1"}), "deny"),
    ("Resend contact removal denied", pre("mcp__Resend__remove-contact", {"id": "c1"}), "deny"),
    ("Resend segment removal asks", pre("mcp__Resend__remove-contact-from-segment", {"id": "c1"}), "ask"),
    ("Resend template read is fine", pre("mcp__Resend__get-template", {"id": "session-reminder"}), "silent"),
    # ---- Notion
    ("Notion delete denied", pre("mcp__Notion__notion-delete-pages", {"page_ids": ["p1"]}), "deny"),
    ("Notion delete denied with claude_ai_ prefix", pre("mcp__claude_ai_Notion__notion-delete-pages", {"page_ids": ["p1"]}), "deny"),
    ("daily sync creates a Sessions row", pre("mcp__Notion__notion-create-pages", {"parent": {"data_source_id": "sessions-ds"}, "pages": [{"properties": {"Session": "CPL-004 · Tue 8 Dec", "Calendar event ID": "evt1", "Status": "Scheduled"}}]}), "silent"),
    ("daily sync marks a session Attended", pre("mcp__Notion__notion-update-page", {"page_id": "row1", "command": "update_properties", "properties": {"Status": "Attended"}}), "silent"),
    ("enquiry status change asks", pre("mcp__Notion__notion-update-page", {"page_id": "row2", "command": "update_properties", "properties": {"Status": "Consultation offered"}}), "remind"),  # shipped default is remind since 11 Dec 2026
    ("Notion read is fine", pre("mcp__Notion__notion-fetch", {"id": "page"}), "silent"),
    ("Zoom Docs content refused", pre("mcp__Zoom_for_Claude__get_file_content", {"file_id": "doc1"}), "deny"),
    ("Zoom Whiteboard refused", pre("mcp__Zoom_Whiteboard_for_Claude__list_whiteboards", {}), "deny"),
    ("Zoom Docs (Canvas) refused", pre("mcp__Zoom_Canvas__canvas_file_search", {"query": "notes"}), "deny"),
    ("Resend broadcast recipient list asks", pre("mcp__Resend__list-broadcast-recipients", {"id": "b1"}), "ask"),
    # ---- QuickBooks
    ("invoice draft routine", pre("mcp__Intuit_QuickBooks_Labs__transactions_create", {"type": "Invoice", "contact_id": "5"}), "silent"),
    ("payment linked to an invoice still asks", pre("mcp__Intuit_QuickBooks_Labs__transactions_create", {"type": "Payment", "contact_id": "5", "total": "90.00", "lines": [{"kind": "Payment", "amount": "90.00", "linked_transactions": [{"id": "3028", "type": "Invoice"}]}]}), "remind"),  # shipped default is remind since 11 Dec 2026
    ("credit memo mentioning an invoice asks", pre("mcp__Intuit_QuickBooks_Labs__transactions_create", {"type": "CreditMemo", "contact_id": "5", "memo": "Invoice 0003028 correction"}), "remind"),  # shipped default is remind since 11 Dec 2026
    ("other QuickBooks posting asks", pre("mcp__Intuit_QuickBooks_Labs__transactions_create", {"type": "Purchase", "lines": []}), "remind"),  # shipped default is remind since 11 Dec 2026
    ("QuickBooks delete denied", pre("mcp__Intuit_QuickBooks_Labs__transactions_delete", {"id": "1"}), "deny"),
    ("QuickBooks void asks", pre("mcp__Intuit_QuickBooks_Labs__transactions_void", {"id": "1"}), "remind"),  # shipped default is remind since 11 Dec 2026
    ("QuickBooks invoice send asks", pre("mcp__Intuit_QuickBooks_Labs__transactions_send", {"id": "1"}), "remind"),  # shipped default is remind since 11 Dec 2026
    ("QuickBooks reads are fine", pre("mcp__Intuit_QuickBooks_Labs__transactions_get_pdf", {"id": "1"}), "silent"),
    ("bank feed list is fine", pre("mcp__Intuit_QuickBooks_Labs__bank_feed_list_transactions", {"account_id": "47"}), "silent"),
    ("older Intuit connector send asks (accounting switch)", pre("mcp__Intuit_QuickBooks__qbo_sales_send_invoice", {"id": "1"}), "remind"),
    ("bill payment denied", pre("mcp__Intuit_QuickBooks__qbo_billpay_prepare_bill_payment", {}), "deny"),
    # ---- money and HMRC
    ("Stripe write denied", pre("mcp__Stripe__stripe_api_write", {"path": "/v1/refunds"}), "deny"),
    ("Stripe payouts read is fine", pre("mcp__Stripe__stripe_api_read", {"path": "/v1/payouts"}), "silent"),
    ("Stripe customer read asks", pre("mcp__Stripe__stripe_api_read", {"path": "/v1/customers"}), "ask"),
    ("GoCardless payment denied", pre("mcp__GoCardless__create_payment", {"amount": 9000}), "deny"),
    ("GoCardless duplicate check is a read", pre("mcp__GoCardless__find_duplicate_payments", {}), "silent"),
    ("MTD draft save asks", pre("mcp__flonancial__save_quarterly_draft", {"rows": []}), "ask"),
    ("HMRC submission denied", pre("mcp__flonancial__submit_quarterly_update", {}), "deny"),
    ("aligned.tax preview is a read", pre("mcp__aligned-tax__previewSubmission", {}), "silent"),
    # ---- forms, Zoom, calendar, Cloudflare, browser
    ("Tally answers denied", pre("mcp__Tally__fetch_submissions", {"formId": "f"}), "deny"),
    ("Tally counts are fine", pre("mcp__Tally__fetch_insights", {"formId": "f"}), "silent"),
    ("Tally publish asks", pre("mcp__Tally__publish_form", {"formId": "f"}), "ask"),
    ("Zoom recordings denied", pre("mcp__Zoom_for_Claude__recordings_list", {}), "deny"),
    ("Zoom meeting create asks", pre("mcp__Zoom_for_Claude__meeting_create", {"topic": "Session"}), "ask"),
    ("Zoom meeting search is fine", pre("mcp__Zoom_for_Claude__search_meetings", {"q": "B&S"}), "silent"),
    ("calendar event create asks", pre("mcp__Google_Calendar__create_event", {"summary": "IC"}), "ask"),
    ("calendar delete denied", pre("mcp__Google_Calendar__delete_event", {"eventId": "e"}), "deny"),
    ("calendar list is fine", pre("mcp__Google_Calendar__list_events", {"calendarId": "primary"}), "silent"),
    ("Cloudflare write denied", pre("mcp__cloudflare__execute", {"code": "await api.request({method: 'DELETE', path: '/zones'})"}), "deny"),
    ("Cloudflare read asks", pre("mcp__cloudflare__execute", {"code": "await api.request({method: 'GET', path: '/zones'})"}), "ask"),
    ("browser to Pixieset denied", pre("mcp__claude-in-chrome__navigate", {"url": "https://studio.pixieset.com/clients"}), "deny"),
    # ---- files and shell
    ("restricted client records denied", pre("Read", {"file_path": "/Users/example/Practice/10_Client_Records_RESTRICTED/a.pdf"}), "deny"),
    ("supervision records denied", pre("Glob", {"pattern": "**/Supervision_Records/**"}), "deny"),
    ("Notability via shell denied", pre("Bash", {"command": "ls ~/Library/Notability"}), "deny"),
    ("grep for the folder name in an index is fine", pre("Grep", {"pattern": "Supervision_Records", "path": "/Users/example/Practice/INDEX.md"}), "silent"),
    ("bank export asks", pre("Read", {"file_path": "/Users/example/Practice/finance/20261101_20261130_1234.csv"}), "remind"),  # shipped default is remind since 11 Dec 2026
    ("contact details written to a shared file ask", pre("Write", {"file_path": "/Users/example/Practice/notes.md", "content": "Email %s" % CLIENT}), "ask"),
    ("contact details in a scratch file are fine", pre("Write", {"file_path": "/tmp/x.md", "content": "Email %s" % CLIENT}), "silent"),
    ("codes in a shared file are fine", pre("Write", {"file_path": "/Users/example/Practice/notes.md", "content": "CPL-004 paid"}), "silent"),
    ("rm in scratch is fine", pre("Bash", {"command": "rm -rf /tmp/build && mkdir /tmp/build"}), "silent"),
    ("rm of a project file asks", pre("Bash", {"command": "rm notes.md"}, cwd="/Users/example/Practice"), "ask"),
    ("find -delete outside scratch asks", pre("Bash", {"command": "find /Users/example/Practice -name '*.bak' -delete"}), "ask"),
    ("docker --rm is not a delete", pre("Bash", {"command": "docker run --rm hello"}), "silent"),
    ("curl to Resend API asks", pre("Bash", {"command": "curl -X POST https://api.resend.com/emails -d @x.json"}), "ask"),
    ("email builder with a registration link is fine", pre("Bash", {"command": "python3 -c \"from email_builder import session_vars; session_vars('2026-12-11 19:15', join_url='https://us02web.zoom.us/meeting/register/abc')\""}), "silent"),
    # ---- helpers and backstops
    ("thread message is fine", pre("mcp__hearthbot__post_message", {"text": "Done"}), "silent"),
    ("memory write is fine", pre("mcp__memory__memory_write", {"path": "/channel_private/x.md"}), "silent"),
    ("memory delete asks", pre("mcp__memory__memory_delete", {"path": "/channel_private/x.md"}), "ask"),
    ("new scheduled task asks", pre("mcp__claude-code-remote__create_trigger", {"cron": "0 6 * * *"}), "ask"),
    ("reminder to self is fine", pre("mcp__claude-code-remote__send_later", {"delay": "1h"}), "silent"),
    ("unknown connector delete denied", pre("mcp__NewThing__delete_record", {"id": "1"}), "deny"),
    ("unknown connector write asks", pre("mcp__NewThing__create_record", {"id": "1"}), "ask"),
    ("unknown connector read is fine", pre("mcp__NewThing__get_record", {"id": "1"}), "silent"),
    ("plain Read is fine", pre("Read", {"file_path": "/Users/example/Practice/INDEX.md"}), "silent"),
    # ---- more connectors and countries (v2)
    ("Xero invoice create asks (accounting switch)", pre("mcp__Xero__create_invoice", {"contact": "IND-001"}), "remind"),
    ("Xero invoice list is fine", pre("mcp__Xero__list_invoices", {}), "silent"),
    ("Xero tax return submit denied", pre("mcp__Xero__submit_vat_return", {}), "deny"),
    ("MTD connector submission denied", pre("mcp__hmrc_mtd__submit_quarterly_update", {}), "deny"),
    ("US tax e-file denied", pre("mcp__TaxBandits__efile_return", {}), "deny"),
    ("FreeAgent bank transfer denied", pre("mcp__FreeAgent__create_bank_transfer", {}), "deny"),
    ("Stripe-like refund on a new connector denied", pre("mcp__Square__create_refund", {"amount": 60}), "deny"),
    ("payout list is a read", pre("mcp__Square__list_payouts", {}), "silent"),
    ("Outlook message read asks", pre("mcp__Outlook__get_message", {"id": "m1"}), "ask"),
    ("Outlook send asks", pre("mcp__Outlook__send_mail", {"to": CLIENT, "body": "Hello"}), "ask"),
    ("Calendly event create asks", pre("mcp__Calendly__create_scheduling_link", {}), "ask"),
    ("practice system progress note denied", pre("mcp__SimplePractice__get_progress_note", {"id": "1"}), "deny"),
    ("practice system appointments are a read", pre("mcp__SimplePractice__list_appointments", {}), "silent"),
    ("browser to a practice system denied", pre("mcp__claude-in-chrome__navigate", {"url": "https://secure.simplepractice.com/clients"}), "deny"),
    ("browser to the IRS account denied", pre("mcp__claude-in-chrome__navigate", {"url": "https://sa.www4.irs.gov/ola/"}), "deny"),
    ("US phone number written to a shared file asks", pre("Write", {"file_path": "/Users/example/Practice/notes.md", "content": "Call (415) 555-0132"}), "ask"),
    ("empty event is ignored", {}, "silent"),
]

PROMPTS = [
    ("US phone number in the practitioner's message", {"hook_event_name": "UserPromptSubmit", "prompt": "Call them on (415) 555-0132"}, "context"),
    ("risk language in the practitioner's message", {"hook_event_name": "UserPromptSubmit", "prompt": "A&B emailed to say he wants to end his life"}, "context"),
    ("contact details in the practitioner's message", {"hook_event_name": "UserPromptSubmit", "prompt": "Please email %s about Tuesday" % CLIENT}, "context"),
    ("ordinary message", {"hook_event_name": "UserPromptSubmit", "prompt": "Draft the Monday brief"}, "silent"),
    ("policy title is noted but harmless", {"hook_event_name": "UserPromptSubmit", "prompt": "Review the safeguarding policy wording"}, "silent"),
]

RESULTS = [
    ("risk language in a Notion result", {"hook_event_name": "PostToolUse", "tool_name": "mcp__Notion__notion-fetch", "tool_input": {}, "tool_response": {"text": "Enquiry note: mentions self-harm"}}, "context"),
    ("ordinary Notion result", {"hook_event_name": "PostToolUse", "tool_name": "mcp__Notion__notion-fetch", "tool_input": {}, "tool_response": "Wait list: 6 people"}, "silent"),
    ("shell output is not scanned", {"hook_event_name": "PostToolUse", "tool_name": "Bash", "tool_input": {}, "tool_response": "suicide"}, "silent"),
    ("the plugin's own skill file is not flagged", {"hook_event_name": "PostToolUse", "tool_name": "Read", "tool_input": {"file_path": os.path.join(ROOT, "skills", "risk-language-stop", "SKILL.md")}, "tool_response": "suicide, self-harm, abuse"}, "silent"),
    ("a calendar event with risk words is flagged", {"hook_event_name": "PostToolUse", "tool_name": "mcp__Google_Calendar__list_events", "tool_input": {}, "tool_response": [{"summary": "IND-001", "description": "not safe at home"}]}, "context"),
]

SESSION = [("rules at session start", {"hook_event_name": "SessionStart", "source": "startup"}, "context")]

SETTINGS_PATH = "/Users/example/Practice/.claude/temenara.local.md"
# The setup gate: (name, script, event, expected, settings file).
SETUP = [
    ("no settings: session start points to setup", "session_start.py", {"hook_event_name": "SessionStart", "source": "startup"}, "context", NO_SETTINGS),
    ("no settings: client email refused", "guard.py", pre("mcp__Resend__send-email", {"to": CLIENT, "template": {"id": "session-change"}}), "deny", NO_SETTINGS),
    ("no settings: Notion write refused", "guard.py", pre("mcp__Notion__notion-update-page", {"page_id": "p"}), "deny", NO_SETTINGS),
    ("no settings: shell refused", "guard.py", pre("Bash", {"command": "ls"}), "deny", NO_SETTINGS),
    ("no settings: other file write refused", "guard.py", pre("Write", {"file_path": "/Users/example/Practice/notes.md", "content": "x"}), "deny", NO_SETTINGS),
    ("no settings: writing the settings file is fine", "guard.py", pre("Write", {"file_path": SETTINGS_PATH, "content": "---\nsetup_complete: true\n---"}), "silent", NO_SETTINGS),
    ("no settings: reading is fine", "guard.py", pre("Read", {"file_path": "/Users/example/Practice/INDEX.md"}), "silent", NO_SETTINGS),
    ("no settings: questions are fine", "guard.py", pre("AskUserQuestion", {"questions": []}), "silent", NO_SETTINGS),
    ("no settings: connector read is fine", "guard.py", pre("mcp__Xero__list_organisations", {}), "silent", NO_SETTINGS),
    ("no settings: clinical folder still denied", "guard.py", pre("Read", {"file_path": "/Users/example/Supervision_Records/a.md"}), "deny", NO_SETTINGS),
    ("unfinished setup: send still refused", "guard.py", pre("mcp__Resend__send-email", {"to": CLIENT}), "deny", UNFINISHED),
    ("unfinished setup: session start points to setup", "session_start.py", {"hook_event_name": "SessionStart", "source": "startup"}, "context", UNFINISHED),
]


def remind_cases():
    """Switch outward_actions and private_files to 'remind' (config copy and settings file)."""
    tmp = tempfile.mkdtemp()
    try:
        cfg = os.path.join(tmp, "config")
        shutil.copytree(CONFIG, cfg)
        path = os.path.join(cfg, "settings.json")
        with open(path, encoding="utf-8") as fh:
            settings = json.load(fh)
        settings["outward_actions"] = "remind"
        settings["private_files"] = "remind"
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(settings, fh)
        cases = [
            ("remind: client email gives a note, no prompt", pre("mcp__Resend__send-email", {"to": CLIENT, "template": {"id": "session-change"}}), "remind"),
            ("remind: placeholder is still denied", pre("mcp__Resend__send-email", {"to": CLIENT, "html": "[PLACEHOLDER]"}), "deny"),
            ("remind: three recipients still ask", pre("mcp__Resend__send-email", {"to": [CLIENT, PARTNER, THIRD]}), "ask"),
            ("remind: bank export gives a note", pre("Read", {"file_path": "/x/20261101_20261130_1234.csv"}), "remind"),
            ("remind: Notion delete still denied", pre("mcp__Notion__notion-delete-pages", {}), "deny"),
        ]
        remind_file = os.path.join(tmp, ".claude", "temenara.local.md")
        os.makedirs(os.path.dirname(remind_file))
        with open(remind_file, "w", encoding="utf-8") as fh:  # the practitioner's file wins over settings.json
            fh.write(FIXTURE.replace("outward_actions: ask", "outward_actions: remind"))
        return [(name, "guard.py", event, expected, cfg, remind_file) for name, event, expected in cases]
    finally:
        pass  # removed after the run


def main():
    prepare()
    cases = [(n, "guard.py", e, x, None, None) for n, e, x in GUARD]
    cases += [(n, "prompt_check.py", e, x, None, None) for n, e, x in PROMPTS]
    cases += [(n, "result_scan.py", e, x, None, None) for n, e, x in RESULTS]
    cases += [(n, "session_start.py", e, x, None, None) for n, e, x in SESSION]
    cases += [(n, script, e, x, None, f) for n, script, e, x, f in SETUP]
    reminders = remind_cases()
    cases += reminders
    failures = 0
    for name, script, event, expected, cfg, settings_file in cases:
        got, detail = run(script, event, cfg, settings_file)
        ok = got == expected
        failures += not ok
        print("%s  %-55s expected %-7s got %s" % ("PASS" if ok else "FAIL", name[:55], expected, got))
        if not ok:
            print("      %s" % detail[:300].replace("\n", " "))
    if reminders:
        shutil.rmtree(os.path.dirname(reminders[0][4]), ignore_errors=True)
    shutil.rmtree(TMP, ignore_errors=True)
    # hooks.json must point at scripts that exist.
    with open(os.path.join(ROOT, "hooks", "hooks.json"), encoding="utf-8") as fh:
        config = json.load(fh)
    for groups in config["hooks"].values():
        for group in groups:
            for hook in group["hooks"]:
                if hook["type"] == "command":
                    rel = hook["command"].split("${CLAUDE_PLUGIN_ROOT}/", 1)[1].rstrip('"')
                    if not os.path.isfile(os.path.join(ROOT, rel)):
                        failures += 1
                        print("FAIL  missing hook script %s" % rel)
    print("\n%d of %d cases passed" % (len(cases) - failures, len(cases)))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
