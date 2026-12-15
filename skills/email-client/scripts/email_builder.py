"""Build variables and attachments for the practice Resend templates.

    from email_builder import build_vars
    v = build_vars(
        files=[{"title": "Feelings Wheel", "url": "https://.../x.pdf",
                "note": "PDF, 11 x 14 in", "preview": "https://.../x.png"}],
        session_date="Friday 4 December 2026", session_time="10:00am",   # time optional
        body="Optional personal message.\n\nBlank lines start new paragraphs.",
        bundle=None,   # create_bundle result (2+ files only)
    )
Resend only does plain substitution (max 2,000 characters per value), so each
section is pre-rendered HTML in its own variable; unused slots fall back to "".
"""
import html, sys, json, os

MAX_SLOTS = 6
BODY_SLOTS = 3
LIMIT = 2000
FONT = "Arial,Helvetica,sans-serif"
TABLE = 'role="presentation" cellpadding="0" cellspacing="0" border="0"'


def _check(name, s):
    if len(s) > LIMIT:
        raise ValueError(f"{name} is {len(s)} characters; Resend's limit is {LIMIT}.")
    return s


def _button(url, align="center"):
    u = html.escape(url, quote=True)
    return (f'<table {TABLE} align="{align}"><tr>'
            '<td align="center" bgcolor="#0E909A" style="background-color:#0E909A;border-radius:22px;">'
            f'<a href="{u}" target="_blank" style="display:inline-block;padding-top:10px;padding-bottom:10px;padding-left:26px;padding-right:26px;font-family:{FONT};font-size:15px;line-height:18px;color:#FFFFFF;text-decoration:none;">&#8595;&nbsp;Download</a>'
            '</td></tr></table>')


def block(title, url, note=None, preview=None):
    t = html.escape(title)
    gap = "4" if note else "12"
    title_p = lambda align: (f'<p style="margin:0 0 {gap}px 0;text-align:{align};font-family:{FONT};font-size:16px;line-height:22px;font-weight:bold;color:#393A3D;">{t}</p>')
    note_p = lambda align: (f'<p style="margin:0 0 12px 0;text-align:{align};font-family:{FONT};font-size:13px;line-height:19px;color:#6B6E73;">{html.escape(note)}</p>' if note else '')
    if preview:
        p = html.escape(preview, quote=True)
        u = html.escape(url, quote=True)
        inner = (
            f'<table {TABLE} width="100%"><tr>'
            f'<td width="80" valign="middle" style="width:80px;padding-top:14px;padding-bottom:14px;padding-left:14px;">'
            f'<a href="{u}" target="_blank"><img src="{p}" width="80" alt="Preview of {t}" border="0" style="display:block;width:80px;height:auto;border:0;"></a></td>'
            f'<td valign="middle" style="padding-top:14px;padding-bottom:14px;padding-left:16px;padding-right:12px;">'
            f'{title_p("left").replace("margin:0 0 12px 0", "margin:0").replace("margin:0 0 4px 0", "margin:0 0 4px 0")}{note_p("left").replace("margin:0 0 12px 0", "margin:0")}</td>'
            f'<td align="right" valign="middle" style="padding-top:14px;padding-bottom:14px;padding-right:16px;white-space:nowrap;">{_button(url, "right")}</td>'
            '</tr></table>')
    else:
        inner = (f'<table {TABLE} width="100%"><tr><td align="center" style="padding-top:18px;padding-bottom:18px;padding-left:20px;padding-right:20px;">'
                 f'{title_p("center")}{note_p("center")}{_button(url)}</td></tr></table>')
    out = (f'<table {TABLE} width="100%"><tr><td bgcolor="#EEF5F0" style="background-color:#EEF5F0;">{inner}</td></tr>'
           '<tr><td style="height:12px;line-height:12px;font-size:12px;">&nbsp;</td></tr></table>')
    return _check(f"Block for '{title}'", out)


def _uk_expiry(expires_at):
    """ISO time from create_bundle -> 'Fri 4 Dec, 8:30pm' in UK time."""
    from datetime import datetime
    from zoneinfo import ZoneInfo
    t = datetime.fromisoformat(expires_at.replace("Z", "+00:00")).astimezone(ZoneInfo(TZ))
    return t.strftime("%a ") + str(t.day) + t.strftime(" %b, ") + t.strftime("%I:%M%p").lstrip("0").lower()


def download_all(bundle_url, count, expires_at=None):
    """Final item after the individual resources. bundle_url comes from create_bundle, used as returned."""
    u = html.escape(bundle_url, quote=True)
    until = f" Valid until {_uk_expiry(expires_at)}." if expires_at else ""
    return _check("Download all", (
        f'<table {TABLE} width="100%"><tr><td align="center" style="padding-top:8px;padding-bottom:4px;">'
        f'<table {TABLE}><tr>'
        '<td align="center" bgcolor="#FFFFFF" style="background-color:#FFFFFF;border:2px solid #0E909A;border-radius:22px;">'
        f'<a href="{u}" target="_blank" style="display:inline-block;padding-top:10px;padding-bottom:10px;padding-left:30px;padding-right:30px;font-family:{FONT};font-size:15px;line-height:18px;font-weight:bold;color:#0E909A;text-decoration:none;">&#8595;&nbsp;Download all {count} files (.zip)</a>'
        '</td></tr></table>'
        f'<p style="margin:8px 0 0 0;font-family:{FONT};font-size:12px;line-height:17px;color:#8A8D91;">'
        f'The Download all link is valid for 24 hours.{until} The individual links above stay available.</p>'
        '</td></tr></table>'))

# Practice details come from the environment (set by the email-client skill from the settings file).
TZ = os.environ.get("PRACTICE_TIMEZONE", "Europe/London")
DEFAULT_LOCATION = os.environ.get("PRACTICE_ADDRESS", "[PLACEHOLDER: practice address]")
UID_DOMAIN = os.environ.get("PRACTICE_SITE", "example-practice.test").split("//")[-1].removeprefix("www.").strip("/")
EVENT_TITLE = f"Session with {os.environ.get('PRACTITIONER_NAME', 'your therapist')}"   # discreet: no mention of therapy


def _when(start):
    t = start.strftime("%I:%M%p").lstrip("0").lower()
    d = start.strftime("%A ") + str(start.day) + start.strftime(" %B %Y")
    return t, d


def calendar_links(start, minutes, location):
    from urllib.parse import quote
    from datetime import timedelta
    from zoneinfo import ZoneInfo
    end = start + timedelta(minutes=minutes)
    utc = ZoneInfo("UTC")
    s_utc, e_utc = start.astimezone(utc), end.astimezone(utc)
    g = ("https://calendar.google.com/calendar/render?action=TEMPLATE"
         f"&text={quote(EVENT_TITLE)}&dates={s_utc:%Y%m%dT%H%M%SZ}/{e_utc:%Y%m%dT%H%M%SZ}"
         f"&location={quote(location)}")
    o = ("https://outlook.live.com/calendar/0/action/compose?rru=addevent"
         f"&subject={quote(EVENT_TITLE)}&startdt={s_utc:%Y-%m-%dT%H:%M:%SZ}&enddt={e_utc:%Y-%m-%dT%H:%M:%SZ}"
         f"&location={quote(location)}")
    return g, o


def ics(start, minutes, location, uid):
    """Calendar invite file (.ics) to attach: opens in Apple Calendar, Outlook and others."""
    import base64
    from datetime import timedelta, datetime as dt
    from zoneinfo import ZoneInfo
    utc = ZoneInfo("UTC")
    s, e = start.astimezone(utc), (start + timedelta(minutes=minutes)).astimezone(utc)
    esc = lambda x: x.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;")
    body = "\r\n".join([
        "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//the practice//Sessions//EN", "METHOD:PUBLISH",
        "BEGIN:VEVENT", f"UID:{uid}@{UID_DOMAIN}", f"DTSTAMP:{dt.now(utc):%Y%m%dT%H%M%SZ}",
        f"DTSTART:{s:%Y%m%dT%H%M%SZ}", f"DTEND:{e:%Y%m%dT%H%M%SZ}",
        f"SUMMARY:{esc(EVENT_TITLE)}", f"LOCATION:{esc(location)}",
        "END:VEVENT", "END:VCALENDAR", ""])
    return base64.b64encode(body.encode()).decode()


def session_box(start, minutes=60, location=DEFAULT_LOCATION, calendar=True, label=None, where=None, join_url=None, align="center"):
    """Time · date on one row, optional label above, optional 'where' line, Join link for online
    sessions, and Add to calendar links. Returns (html, plain_text)."""
    t, d = _when(start)
    link = 'color:#0E909A;text-decoration:underline;'
    small = f'text-align:{align};font-family:{FONT};font-size:13px;line-height:19px;color:#6B6E73;'
    top = f'<p style="margin:0 0 4px 0;{small}">{html.escape(label)}</p>' if label else ''
    where_html = ''
    if join_url:
        where_html = (f'<p style="margin:6px 0 0 0;{small}">Online &middot; '
                      f'<a href="{html.escape(join_url, quote=True)}" target="_blank" style="{link}">Join the session online</a></p>')
    elif where:
        where_html = f'<p style="margin:6px 0 0 0;{small}">{html.escape(where)}</p>'
    cal = ''
    cal_loc = join_url or location
    if calendar:
        g, o = calendar_links(start, minutes, cal_loc)
        cal = (f'<p style="margin:8px 0 0 0;{small}">'
               f'&#128197;&nbsp;Add to calendar: <a href="{html.escape(g, quote=True)}" target="_blank" style="{link}">Google Calendar</a> &middot; '
               f'<a href="{html.escape(o, quote=True)}" target="_blank" style="{link}">Outlook</a> &middot; '
               'Apple (open the attached invite)</p>')
    out = _check("Session box", (
        f'<table {TABLE} width="100%"><tr><td style="padding-bottom:24px;">'
        f'<table {TABLE} width="100%" style="border:1px solid #CBE2D2;border-radius:6px;"><tr>'
        f'<td align="{align}" style="padding-top:14px;padding-bottom:14px;padding-left:20px;padding-right:20px;">'
        f'{top}<p style="margin:0;text-align:{align};font-family:Georgia,\'Times New Roman\',serif;font-size:19px;line-height:26px;color:#0E909A;">{t} &middot; {html.escape(d)}</p>'
        f'{where_html}{cal}</td></tr></table></td></tr></table>'))
    plain = (f"{label}: " if label else "Session: ") + f"{t}, {d}"
    if join_url:
        plain += f"\nJoin online: {join_url}"
    elif where:
        plain += f"\n{where}"
    if calendar:
        plain += "\nAdd to Google Calendar: " + calendar_links(start, minutes, cal_loc)[0]
    return out, plain


def body_slots(text, align="center"):
    paras = [p.strip() for p in text.strip().split("\n\n") if p.strip()]
    rendered = [f'<p style="margin:0 0 16px 0;text-align:{align};font-family:{FONT};font-size:16px;line-height:24px;color:#393A3D;">'
                + html.escape(p).replace("\n", "<br>") + '</p>' for p in paras]
    slots, cur = [], ""
    for r in rendered:
        if len(r) > LIMIT:
            raise ValueError("One paragraph of the message is too long; split it into shorter paragraphs.")
        if len(cur) + len(r) > LIMIT:
            slots.append(cur); cur = ""
        cur += r
    slots.append(cur)
    if len(slots) > BODY_SLOTS:
        raise ValueError("The personal message is too long for the template (about 5,500 characters maximum).")
    return {f"BODY_{i+1}": s for i, s in enumerate(slots)}, "\n\n".join(paras)


def build_vars(files, session_start=None, minutes=60, location=DEFAULT_LOCATION, body=None, bundle=None):
    """session_start: 'YYYY-MM-DD HH:MM' in the practice time zone (PRACTICE_TIMEZONE)."""
    if not 1 <= len(files) <= MAX_SLOTS:
        raise ValueError(f"Between 1 and {MAX_SLOTS} files per email (got {len(files)}).")
    one = len(files) == 1
    v = {f"RESOURCE_{i+1}": block(f["title"], f["url"], f.get("note"), f.get("preview")) for i, f in enumerate(files)}
    v["RESOURCE_WORD"] = "resource" if one else "resources"
    v["RESOURCES_TEXT"] = "\n\n".join(f'{f["title"]}: {f["url"]}' for f in files)
    if bundle and not one:
        # bundle = the create_bundle result for exactly these files (never reused)
        ids = {f.get("id") for f in files}
        b_ids = {r["id"] for r in bundle.get("resources", [])} or None
        if bundle.get("count") not in (None, len(files)) or (b_ids and None not in ids and b_ids != ids):
            raise ValueError("The bundle doesn't match the resources in this email. Create a new bundle.")
        v["DOWNLOAD_ALL"] = download_all(bundle["bundle_url"], len(files), bundle.get("expires_at"))
        until = f" (valid until {_uk_expiry(bundle['expires_at'])})" if bundle.get("expires_at") else ""
        v["RESOURCES_TEXT"] += (f"\n\nDownload all {len(files)} files as one .zip{until}: {bundle['bundle_url']}"
                                "\nThe Download all link is valid for 24 hours. The individual links above stay available.")
    if session_start:
        from datetime import datetime
        from zoneinfo import ZoneInfo
        start = datetime.strptime(session_start, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(TZ))
        v["SESSION_BOX"], v["SESSION_TEXT"] = session_box(start, minutes, location)
    if body is None:
        body = ("Here is a resource to look at before we meet. You can download it using the button below."
                if one else
                "Here are some resources to look at before we meet. You can download each one using its button below.")
    slots, plain = body_slots(body)
    v.update(slots)
    v["BODY_TEXT"] = _check("Plain-text message", plain)
    left = [k for k, x in v.items() if "[PLACEHOLDER" in str(x) or "%5BPLACEHOLDER" in str(x)]
    if left:
        raise ValueError(f"Unfilled [PLACEHOLDER] in {', '.join(left)}: finish setup or pass the value.")
    return v


if __name__ == "__main__":
    args = json.load(open(sys.argv[1]))
    print(json.dumps(build_vars(**args), indent=1))


# ---- Helpers for the other templates -------------------------------------

def inline_message(text):
    """For templates whose message sits inside one <p> (practice-update, announcement,
    or a PERSONAL_MESSAGE slot): escape it and turn blank lines into paragraph breaks."""
    paras = [p.strip() for p in text.strip().split("\n\n") if p.strip()]
    return _check("Message", "<br><br>".join(html.escape(p).replace("\n", "<br>") for p in paras))


def when_text(session_start):
    """'2026-12-04 16:15' -> ('4:15pm', 'Friday 4 December 2026') in UK time."""
    from datetime import datetime
    from zoneinfo import ZoneInfo
    start = datetime.strptime(session_start, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(TZ))
    return _when(start)


def invite(session_start, minutes=60, location=DEFAULT_LOCATION, uid="session"):
    """Base64 .ics for any session email (reminder, change, consultation, resources)."""
    from datetime import datetime
    from zoneinfo import ZoneInfo
    start = datetime.strptime(session_start, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(TZ))
    return ics(start, minutes, location, uid)


def from_catalogue(resource):
    """Map a get_resource result to a file entry, values exactly as returned.
    Detail line = format (name and type only); icon_url is not used by the template."""
    for k in ("title", "url", "preview_url"):
        if not resource.get(k):
            raise ValueError(f"The connector returned no {k} for '{resource.get('id')}'. Don't fill it in by hand.")
    return {"id": resource["id"], "title": resource["title"], "url": resource["url"],
            "note": resource.get("format") or None, "preview": resource["preview_url"]}


def session_vars(session_start, minutes=60, location=DEFAULT_LOCATION, label=None, where=None,
                 join_url=None, calendar=True, uid="session", align="center"):
    """For session-reminder, session-change (new time), session-cancellation (next session,
    label="Our next session") and consultation-confirmation. Returns (variables, ics_base64).
    SESSION_DATE is the short date for subject lines, e.g. 'Friday 4 December'."""
    from datetime import datetime
    from zoneinfo import ZoneInfo
    start = datetime.strptime(session_start, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(TZ))
    box, plain = session_box(start, minutes, location, calendar, label, where, join_url, align)
    v = {"SESSION_BOX": box, "SESSION_TEXT": plain,
         "SESSION_DATE": start.strftime("%A ") + str(start.day) + start.strftime(" %B")}
    return v, (ics(start, minutes, join_url or location, uid) if calendar else None)


def short_date(day):
    """'2026-12-04' -> 'Friday 4 December' (for ORIGINAL_DATE, RESPOND_BY etc.)."""
    from datetime import date
    d = date.fromisoformat(day)
    return d.strftime("%A ") + str(d.day) + d.strftime(" %B")


def message_vars(text, align="center"):
    """BODY_1..3 + BODY_TEXT for any template, from an approved custom message.
    align="left" for consultation-confirmation (left-aligned layout)."""
    slots, plain = body_slots(text, align)
    out = {"BODY_1": "", "BODY_2": "", "BODY_3": ""}
    out.update(slots)
    out["BODY_TEXT"] = _check("Plain-text message", plain)
    return out


def fee_vars(amount):
    """consultation-confirmation: '<fee>' -> FEE_LINE / FEE_TEXT."""
    txt = f"The fee for this session is {amount}."
    return {"FEE_LINE": f'<p style="margin:0 0 16px 0;text-align:center;font-family:{FONT};font-size:16px;line-height:24px;color:#393A3D;">{html.escape(txt)}</p>',
            "FEE_TEXT": txt}


def couple_vars(couple=False):
    """online-session-link: for a couple, add one 'joining together' tip to the preparation list.
    Greet both partners through CLIENT_NAME, e.g. 'Kate and James'."""
    if not couple:
        return {"COUPLE_TIP": "", "COUPLE_TIP_TEXT": ""}
    t = "If you&rsquo;re joining together, choose a spot where you can both be seen and heard. Joining from separate devices in the same room can cause echo."
    row = (f'<tr><td width="20" valign="top" style="width:20px;font-family:{FONT};font-size:15px;line-height:23px;color:#0E909A;">&#10003;</td>'
           f'<td valign="top" style="padding-bottom:6px;"><p style="margin:0 0 0px 0;text-align:left;font-family:{FONT};font-size:15px;line-height:23px;color:#393A3D;">{t}</p></td></tr>')
    return {"COUPLE_TIP": row, "COUPLE_TIP_TEXT": "\n- " + html.unescape(t)}
