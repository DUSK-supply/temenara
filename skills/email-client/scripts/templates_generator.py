"""Generate every Resend template for the practice from one shared standard
(the session-resources look): h1 heading, optional session box, greeting, a custom
message area (BODY_1..3) whose fallback is the standard wording, aligned footer,
accessibility (lang/dir, h1, preheader, alt text) and a fallback for every variable."""
import json, html as H

INK = "#393A3D"; TEAL = "#0E909A"; SAGE = "#CBE2D2"; MIST = "#EEF5F0"; BG = "#F4F7F5"; MUTED = "#6B6E73"; FAINT = "#8A8D91"
SANS = "font-family:Arial,Helvetica,sans-serif;"
SERIF = "font-family:Georgia,'Times New Roman',serif;"
T = 'role="presentation" cellpadding="0" cellspacing="0" border="0"'
V = lambda k: "{{{" + k + "}}}"
import os, datetime
# Practice details come from the environment (set by the email-client skill from the settings file).
# The defaults are visible placeholders: email_builder refuses to send anything still containing "[PLACEHOLDER".
PRACTICE = os.environ.get("PRACTICE_NAME", "[PLACEHOLDER: practice name]")
PRACTITIONER = os.environ.get("PRACTITIONER_NAME", PRACTICE)
SITE = os.environ.get("PRACTICE_SITE", "https://example-practice.test").rstrip("/")
DOMAIN = SITE.split("//")[-1].removeprefix("www.")
ASSETS = os.environ.get("PRACTICE_ASSETS_URL", SITE + "/assets").rstrip("/")
LOGO = os.environ.get("PRACTICE_LOGO_URL", ASSETS + "/logo.png")
CONTACT = os.environ.get("PRACTICE_CONTACT_EMAIL", "contact@" + DOMAIN)
ADDRESS = os.environ.get("PRACTICE_ADDRESS", "[PLACEHOLDER: practice address]")
MEMBERSHIP = os.environ.get("PRACTICE_MEMBERSHIP", "[PLACEHOLDER: professional membership]")
CON = f"{PRACTITIONER} <{CONTACT}>"
INV = f"{PRACTITIONER} <{os.environ.get('PRACTICE_INVOICE_EMAIL', 'invoices@' + DOMAIN)}>"
UPD = f"{PRACTITIONER} <{os.environ.get('PRACTICE_UPDATES_EMAIL', 'updates@' + DOMAIN)}>"
REPLY = CONTACT
YEAR = datetime.date.today().year

# Default is the UK line; setup sets PRACTICE_CRISIS_LINE for other countries (for example 988 in the US and Canada, Lifeline 13 11 14 in Australia).
CRISIS_LINE = os.environ.get("PRACTICE_CRISIS_LINE", "999, NHS 111 or the Samaritans on 116 123")
CRISIS_TXT = f"If you need urgent support, please call {CRISIS_LINE}. This inbox isn't monitored for emergencies."
CRISIS = CRISIS_TXT.replace("isn't", "isn&rsquo;t")
CONF = "This message is confidential and intended only for the person it is addressed to."
CLIENT_NOTE = "You&rsquo;re receiving this because you&rsquo;re a client of the practice."
CLIENT_NOTE_TXT = "You're receiving this because you're a client of the practice."


def p(t, size=16, lh=24, color=INK, mb=16, extra=""):
    return f'<p style="margin:0 0 {mb}px 0;text-align:center;{SANS}font-size:{size}px;line-height:{lh}px;color:{color};{extra}">{t}</p>'


def body_p(t):  # same style the builder uses for BODY slots
    return p(t)


def h1(t):
    return f'<h1 style="margin:0 0 20px 0;text-align:center;{SERIF}font-size:24px;line-height:32px;font-weight:normal;color:{INK};">{t}</h1>'


def row(inner, top=0, bottom=0):
    return f'<tr><td align="center" style="padding-top:{top}px;padding-bottom:{bottom}px;padding-left:40px;padding-right:40px;">{inner}</td></tr>\n'


def details(rows):
    r = "".join(
        f'<tr><td valign="top" style="padding-top:3px;padding-bottom:3px;padding-right:12px;{SANS}font-size:14px;line-height:22px;color:{MUTED};">{k}</td>'
        f'<td align="right" valign="top" style="padding-top:3px;padding-bottom:3px;{SANS}font-size:14px;line-height:22px;color:{INK};{"font-weight:bold;" if b else ""}">{v}</td></tr>'
        for k, v, b in rows)
    return (f'<tr><td style="padding-left:40px;padding-right:40px;padding-bottom:16px;"><table {T} width="100%" bgcolor="{MIST}" style="background-color:{MIST};">'
            f'<tr><td style="padding-top:16px;padding-bottom:16px;padding-left:20px;padding-right:20px;"><table {T} width="100%">{r}</table></td></tr></table></td></tr>\n')


def info_box(text):
    return (f'<tr><td style="padding-left:40px;padding-right:40px;padding-bottom:16px;"><table {T} width="100%" bgcolor="{MIST}" style="background-color:{MIST};">'
            f'<tr><td align="center" style="padding-top:16px;padding-bottom:16px;padding-left:20px;padding-right:20px;">{p(text, 14, 21, INK, 0)}</td></tr></table></td></tr>\n')


def button(text, href, alt_url_note=False):
    return (f'<tr><td align="center" style="padding-top:8px;padding-bottom:12px;padding-left:40px;padding-right:40px;"><table {T}><tr>'
            f'<td align="center" bgcolor="{TEAL}" style="background-color:{TEAL};border-radius:22px;"><a href="{href}" target="_blank" style="display:inline-block;padding-top:12px;padding-bottom:12px;padding-left:30px;padding-right:30px;{SANS}font-size:15px;line-height:18px;color:#FFFFFF;text-decoration:none;">{text}</a></td></tr></table></td></tr>\n')


def pay_icons():
    b = ASSETS + "/payments/"
    def ic(src, alt, h):
        return f'<td valign="middle" style="padding-left:6px;padding-right:6px;"><img src="{b}{src}" alt="{alt}" height="{h}" border="0" style="display:block;height:{h}px;width:auto;border:0;"></td>'
    return (f'<tr><td align="center" style="padding-bottom:16px;"><table {T}><tr>'
            + ic("visa-icon.png", "Visa", 14) + ic("mastercard-icon-logo.png", "Mastercard", 24) + ic("bank-transfer-icon.png", "Bank transfer", 24)
            + '</tr></table></td></tr>\n')


def footer(top_note, bold_note=None, unsubscribe=False):
    links = (f'<a href="{SITE}/privacy-policy/" style="color:{TEAL};text-decoration:none;">Privacy policy</a> &middot; '
             f'<a href="{SITE}/terms-of-service/" style="color:{TEAL};text-decoration:none;">Terms</a>')
    if unsubscribe:
        links += f' &middot; <a href="{V("RESEND_UNSUBSCRIBE_URL")}" style="color:{TEAL};text-decoration:none;">Unsubscribe</a>'
    f = p(top_note, 11, 16, FAINT, 10)
    f += p(f'{PRACTICE} &middot; {MEMBERSHIP}<br>{ADDRESS}<br>'
           f'<a href="mailto:{CONTACT}" style="color:{TEAL};text-decoration:none;">{CONTACT}</a> &middot; '
           f'<a href="{SITE}" style="color:{TEAL};text-decoration:none;">{DOMAIN}</a>', 12, 18, MUTED, 8)
    if bold_note:
        f += p(bold_note, 12, 18, INK, 8, "font-weight:bold;")
    f += p(f'&copy; {YEAR} {PRACTICE}. All rights reserved.<br>' + links, 11, 16, FAINT, 0)
    return (f'<tr><td style="padding-top:8px;padding-bottom:24px;"></td></tr>\n'
            f'<tr><td align="center" bgcolor="{BG}" style="background-color:{BG};padding-top:20px;padding-bottom:24px;padding-left:40px;padding-right:40px;border-top:1px solid {SAGE};">{f}</td></tr>\n')


def page(title, preheader, body, foot, head_css=""):
    return f'''<!DOCTYPE html>
<html lang="en" dir="ltr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><meta http-equiv="X-UA-Compatible" content="IE=edge"><title>{title}</title>{head_css}</head>
<body style="margin:0;padding:0;background-color:{BG};">
<div lang="en" dir="ltr" style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:{BG};">{preheader}&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
<table {T} lang="en" dir="ltr" width="100%" bgcolor="{BG}" style="background-color:{BG};"><tr><td align="center" style="padding-top:32px;padding-bottom:32px;padding-left:12px;padding-right:12px;">
<table {T} width="600" bgcolor="#FFFFFF" style="width:100%;max-width:600px;background-color:#FFFFFF;">
<tr><td bgcolor="{SAGE}" style="background-color:{SAGE};height:6px;line-height:6px;font-size:6px;">&nbsp;</td></tr>
<tr><td align="center" style="padding-top:36px;padding-bottom:28px;padding-left:40px;padding-right:40px;"><a href="{SITE}" target="_blank" style="text-decoration:none;"><img src="{LOGO}" width="240" alt="{PRACTICE}" border="0" style="display:block;width:240px;max-width:240px;height:auto;border:0;outline:none;text-decoration:none;{SERIF}font-size:24px;line-height:30px;letter-spacing:4px;color:{INK};"></a></td></tr>
{body}{foot}</table></td></tr></table></body></html>'''


def text_footer(top, bold=None, unsub=False):
    t = f"\n\n---\n{top}\n\n{PRACTICE} · {MEMBERSHIP}\n{ADDRESS}\n{CONTACT} · {SITE}\n"
    if bold:
        t += f"\n{bold}\n"
    t += f"\n© {YEAR} {PRACTICE}. All rights reserved."
    if unsub:
        t += "\nUnsubscribe: {{{RESEND_UNSUBSCRIBE_URL}}}"
    return t


GREET = p(f"Hello {V('CLIENT_NAME')},")
BODY_SLOTS = V("BODY_1") + V("BODY_2") + V("BODY_3")
REPLY_LINE = lambda t: row(p(t, 14, 21, MUTED, 0), 4)

TPL = {}


def add(alias, name, subject, frm, preheader, body, foot, text, variables, head_css=""):
    TPL[alias] = dict(name=name, subject=subject, frm=frm, reply_to=REPLY,
                      html=page(name, preheader, body, foot, head_css), text=text, variables=variables)


def var(k, fb):
    return {"key": k, "type": "string", "fallbackValue": fb}


def body_vars(paras):
    """BODY_1 fallback = the standard wording as HTML; BODY_TEXT fallback = plain text."""
    html_fb = "".join(body_p(x) for x in paras)
    plain = "\n\n".join(H.unescape(x) for x in paras)
    return [var("BODY_1", html_fb), var("BODY_2", ""), var("BODY_3", ""), var("BODY_TEXT", plain)]


SESSION_VARS = [var("SESSION_BOX", ""), var("SESSION_TEXT", "")]

# ---------------------------------------------------------------- session-resources (the standard)
add("session-resources", "Session resources", "Resources ahead of your next session", CON,
    "Your resources for our next session.",
    row(h1(f"Your therapeutic {V('RESOURCE_WORD')}") + V("SESSION_BOX") + GREET + BODY_SLOTS)
    + '<tr><td style="padding-top:8px;"></td></tr>\n'
    + f'<tr><td style="padding-left:40px;padding-right:40px;padding-bottom:12px;">{V("RESOURCE_1")}{V("RESOURCE_2")}{V("RESOURCE_3")}{V("RESOURCE_4")}{V("RESOURCE_5")}{V("RESOURCE_6")}{V("DOWNLOAD_ALL")}</td></tr>\n'
    + REPLY_LINE("If a download doesn&rsquo;t work, just reply to this email and I&rsquo;ll send it another way."),
    footer(CONF, "These resources are for personal use only."),
    "Hello {{{CLIENT_NAME}}},\n\n{{{SESSION_TEXT}}}\n\n{{{BODY_TEXT}}}\n\n{{{RESOURCES_TEXT}}}\n\nIf a download doesn't work, just reply to this email and I'll send it another way."
    + text_footer(H.unescape(CONF), "These resources are for personal use only."),
    [var("CLIENT_NAME", "there"), var("RESOURCE_WORD", "resources")] + SESSION_VARS
    + body_vars(["Here are some resources to look at before we meet. You can download each one using its button below."])
    + [var(f"RESOURCE_{i}", "") for i in range(1, 7)] + [var("DOWNLOAD_ALL", ""),
       var("RESOURCES_TEXT", "Please reply to this email if you need the download links.")])

# ---------------------------------------------------------------- session-reminder
REM = ["Just a gentle reminder of our next session, with the details above.",
       "If you&rsquo;re no longer able to attend, please let me know as soon as you can. Cancellations are handled as set out in our therapy agreement."]
add("session-reminder", "Session reminder", f"Reminder: our session on {V('SESSION_DATE')}", CON,
    "A reminder of our next session.",
    row(h1("Session reminder") + V("SESSION_BOX") + GREET + BODY_SLOTS)
    + REPLY_LINE("If you have any questions, just reply to this email."),
    footer(CONF, CRISIS),
    "Hello {{{CLIENT_NAME}}},\n\n{{{SESSION_TEXT}}}\n\n{{{BODY_TEXT}}}\n\nIf you have any questions, just reply to this email." + text_footer(CONF, CRISIS_TXT),
    [var("CLIENT_NAME", "there"), var("SESSION_DATE", "the date we arranged")] + SESSION_VARS + body_vars(REM))

# ---------------------------------------------------------------- session-change
CHG = ["Please reply to confirm this time works for you, or let me know if you&rsquo;d prefer to arrange another time."]
add("session-change", "Session change", f"A change to our session on {V('ORIGINAL_DATE')}", CON,
    "Our session has moved to a new time.",
    row(h1("A change to our session") + V("SESSION_BOX") + GREET
        + p(f"Our session on {V('ORIGINAL_DATE')} has moved to the new time shown above.") + BODY_SLOTS)
    + REPLY_LINE("If you have any questions, just reply to this email."),
    footer(CONF, CRISIS),
    "Hello {{{CLIENT_NAME}}},\n\n{{{SESSION_TEXT}}}\n\nOur session on {{{ORIGINAL_DATE}}} has moved to the new time above.\n\n{{{BODY_TEXT}}}\n\nIf you have any questions, just reply to this email." + text_footer(CONF, CRISIS_TXT),
    [var("CLIENT_NAME", "there"), var("ORIGINAL_DATE", "the date we arranged")] + SESSION_VARS + body_vars(CHG))

# ---------------------------------------------------------------- session-cancellation
CAN = ["I&rsquo;m sorry for any disruption this causes. You won&rsquo;t be charged for this session.",
       "If you&rsquo;d find it helpful to meet before our next session, just reply and I&rsquo;ll do my best to offer another time."]
add("session-cancellation", "Session cancellation", f"Our session on {V('SESSION_DATE')} is cancelled", CON,
    "An update about our session.",
    row(h1("Session cancelled") + GREET + p(f"I&rsquo;m writing to let you know that our session on {V('SESSION_DATE')} is cancelled.") + BODY_SLOTS + V("SESSION_BOX"))
    + REPLY_LINE("If you have any questions, just reply to this email."),
    footer(CONF, CRISIS),
    "Hello {{{CLIENT_NAME}}},\n\nI'm writing to let you know that our session on {{{SESSION_DATE}}} is cancelled.\n\n{{{BODY_TEXT}}}\n\n{{{SESSION_TEXT}}}\n\nIf you have any questions, just reply to this email." + text_footer(CONF, CRISIS_TXT),
    [var("CLIENT_NAME", "there"), var("SESSION_DATE", "the date we arranged")] + SESSION_VARS + body_vars(CAN))

# ---------------------------------------------------------------- consultation-confirmation (in person, card layout)
import os
PORTAL_PW = os.environ.get("PORTAL_PASSWORD", "Please ask me for the current password")
MAP_LINK = os.environ.get("PRACTICE_MAP_LINK", "")  # optional link to a map of the practice
DIRECTIONS = os.environ.get("PRACTICE_DIRECTIONS", "[PLACEHOLDER: how to find the practice, in one or two sentences]")
ARRIVAL = [  # (label, text) pairs; setup replaces the placeholders from the practitioner's own wording
    ("Parking", os.environ.get("PRACTICE_PARKING", "[PLACEHOLDER: parking]")),
    ("Timing", "Please arrive promptly at your agreed time, rather than early."),
    ("Where we&rsquo;ll meet", "We&rsquo;ll meet in {{{ROOM_TEXT}}}. " + os.environ.get("PRACTICE_WAY_IN", "[PLACEHOLDER: the way in]")),
]


def eyebrow(t, color=TEAL):
    return f'<p style="margin:0 0 6px 0;text-align:left;{SANS}font-size:11px;line-height:16px;letter-spacing:1.5px;text-transform:uppercase;font-weight:bold;color:{color};">{t}</p>'


def h2(t, color=INK, align="left"):
    return f'<h2 style="margin:0 0 12px 0;text-align:{align};{SERIF}font-size:21px;line-height:28px;font-weight:normal;color:{color};">{t}</h2>'


def lp(t, mb=12, size=15, color=INK, extra="", align="left"):
    return f'<p style="margin:0 0 {mb}px 0;text-align:{align};{SANS}font-size:{size}px;line-height:23px;color:{color};{extra}">{t}</p>'


def card(inner, bg="#FFFFFF", border=SAGE, pad=24, bottom=16):
    return (f'<tr><td style="padding-top:0px;padding-bottom:{bottom}px;padding-left:32px;padding-right:32px;">'
            f'<table {T} width="100%" bgcolor="{bg}" style="background-color:{bg};border:1px solid {border};border-radius:14px;">'
            f'<tr><td style="padding-top:{pad}px;padding-bottom:{pad}px;padding-left:{pad}px;padding-right:{pad}px;">{inner}</td></tr></table></td></tr>\n')


def item(label, text, mb=14):
    return lp(f'<strong style="color:{INK};">{label}</strong><br>{text}', mb)


CONSULT_CSS = ("<style>@media only screen and (max-width:480px){"
               ".nav-ic{height:44px !important;max-width:120px !important;}"
               "}</style>")


def big_button(text, href):
    return (f'<table {T} align="left"><tr><td align="center" bgcolor="{TEAL}" style="background-color:{TEAL};border-radius:26px;">'
            f'<a href="{href}" target="_blank" style="display:inline-block;padding-top:15px;padding-bottom:15px;padding-left:36px;padding-right:36px;{SANS}font-size:17px;line-height:20px;font-weight:bold;color:#FFFFFF;text-decoration:none;">{text}</a></td></tr></table>')


def outline_button(text, href, align="left"):
    return (f'<table {T} align="{align}"><tr><td align="center" bgcolor="#FFFFFF" style="background-color:#FFFFFF;border:2px solid {TEAL};border-radius:22px;">'
            f'<a href="{href}" target="_blank" style="display:inline-block;padding-top:9px;padding-bottom:9px;padding-left:22px;padding-right:22px;{SANS}font-size:14px;line-height:18px;font-weight:bold;color:{TEAL};text-decoration:none;">{text}</a></td></tr></table>')


FAQ = [
    ("How do I cancel or rearrange a session?",
     "Please reply to your session reminder, or contact me directly, as early as you can. "
     + os.environ.get("PRACTICE_CANCELLATION_POLICY", "[PLACEHOLDER: cancellation policy, in one or two plain sentences]")),
    ("What is your confidentiality policy?",
     "Everything you share in therapy is treated as strictly confidential, in line with my professional body&rsquo;s ethical framework. "
     "There are rare exceptions, such as a risk of serious harm to yourself or others, or where the law requires it. "
     "We&rsquo;ll talk through any limits to confidentiality at the start."),
    ("What happens if I arrive late?",
     "Your session will still finish at the scheduled time, so that it&rsquo;s fair to everyone, and the full session fee applies."),
]
CNS = ["I&rsquo;m glad we&rsquo;ve found a date, and I&rsquo;m looking forward to meeting you.",
       "This first session is a chance for us to get a sense of what meeting and thinking together might feel like. "
       "There&rsquo;s an openness between us to decide whether continuing after that is the right next step."]
PAY_TXT = "To confirm your initial consultation, please pay the session fee of {{{FEE}}} in advance."
NEXT_TXT = ("If we agree to continue after the initial consultation, I&rsquo;ll send you a therapy agreement to review and sign. "
            "It explains how and when ongoing sessions are invoiced.")

cons_body = (
    f'<tr><td align="left" style="padding-top:0px;padding-bottom:8px;padding-left:40px;padding-right:40px;">'
    + h1("Your initial consultation").replace("text-align:center", "text-align:left")
    + V("SESSION_BOX") + GREET.replace("text-align:center", "text-align:left") + BODY_SLOTS + '</td></tr>\n'
    # 1. Confirm and pay (primary)
    + card(eyebrow("Action needed")
           + h2("Confirm your place")
           + lp(PAY_TXT, 20)
           + big_button(f"Pay {V('FEE')} and confirm", V("PAY_LINK"))
           + f'<table {T} width="100%"><tr><td style="padding-top:20px;"><table {T} width="100%" bgcolor="#FFFFFF" style="background-color:#FFFFFF;border-radius:10px;"><tr><td style="padding-top:14px;padding-bottom:14px;padding-left:16px;padding-right:16px;">'
           + lp(f"<strong>After your consultation</strong><br>{NEXT_TXT}", 0, 14, INK)
           + '</td></tr></table></td></tr></table>',
           bg=MIST, border=TEAL)
    # 2. Finding me
    + card(eyebrow("Finding me")
           + lp(f"<strong>{ADDRESS}</strong>", 14)
           + lp(DIRECTIONS, 18)
           + (outline_button("Open the map", MAP_LINK) if MAP_LINK else ""),
           bg=MIST, border=MIST)
    # 3. On the day
    + card(eyebrow("On the day")
           + h2("When you arrive")
           + "".join(item(l, t, 14 if k < len(ARRIVAL) - 1 else 0) for k, (l, t) in enumerate(ARRIVAL)))
    # 5. FAQs
    + card(eyebrow("Good to know")
           + h2("Questions you may have")
           + "".join(item(q, a, 14 if i < len(FAQ) - 1 else 0) for i, (q, a) in enumerate(FAQ)))
    # 6. Client portal
    + card(eyebrow("Client portal")
           + lp("Full details about working together, including initial consultations on Zoom, are in the client portal.", 14)
           + f'<table {T} width="100%"><tr><td valign="middle">' + lp(f'Password: <strong style="letter-spacing:0.5px;">{V("PORTAL_PASSWORD")}</strong>', 0, 15) + '</td>'
           + f'<td align="right" valign="middle">{outline_button("Open the portal", SITE + "/client-portal", "right")}</td></tr></table>',
           bg=MIST, border=MIST)
    + f'<tr><td align="left" style="padding-top:4px;padding-bottom:0px;padding-left:40px;padding-right:40px;">'
    + lp("If you need to change the time, or have any questions, just reply to this email.", 0, 14, MUTED) + '</td></tr>\n')

FAQ_TXT = "\n\n".join(H.unescape(q) + "\n" + H.unescape(a) for q, a in FAQ)
cons_text = (
    "Hello {{{CLIENT_NAME}}},\n\n{{{SESSION_TEXT}}}\n\n{{{BODY_TEXT}}}\n\n"
    "CONFIRM YOUR PLACE\n" + H.unescape(PAY_TXT) + "\nPay {{{FEE}}} and confirm: {{{PAY_LINK}}}\n\n"
    "After your consultation: " + H.unescape(NEXT_TXT) + "\n\n"
    f"FINDING ME\n{ADDRESS}\n{H.unescape(DIRECTIONS)}\n" + (f"Map: {MAP_LINK}\n" if MAP_LINK else "")
    + "\nWHEN YOU ARRIVE\n" + "\n".join(f"{H.unescape(l)}: {H.unescape(t)}" for l, t in ARRIVAL) + "\n\n"
    f"QUESTIONS YOU MAY HAVE\n{FAQ_TXT}\n\n"
    f"CLIENT PORTAL\nFull details, including initial consultations on Zoom: {SITE}/client-portal\nPassword: " + "{{{PORTAL_PASSWORD}}}" + "\n\n"
    "If you need to change the time, or have any questions, just reply to this email."
    + text_footer(CONF, CRISIS_TXT))

add("consultation-confirmation", "In-person initial consultation", f"Please confirm your initial consultation on {V('SESSION_DATE')}", CON,
    "Please confirm your place, plus how to find me and what to expect.",
    cons_body, footer(CONF, CRISIS), cons_text,
    [var("CLIENT_NAME", "there"), var("SESSION_DATE", "the date we arranged")] + SESSION_VARS
    + [dict(x, fallbackValue=x["fallbackValue"].replace("text-align:center", "text-align:left")) for x in body_vars(CNS)]
    + [var("FEE", "the session fee"), var("PAY_LINK", f"mailto:{CONTACT}"),
       var("ROOM_TEXT", "the main consulting room"),
       var("PORTAL_PASSWORD", PORTAL_PW)], CONSULT_CSS)

# ---------------------------------------------------------------- consultation-online (Zoom)
ZOOM_LOGO = ASSETS + "/zoom-logo.png"
FAQ_ONLINE = list(FAQ)
FAQ_ONLINE.insert(2, ("What if my connection drops?",
    "Please try rejoining using the same link. If you can&rsquo;t reconnect, reply to this email or contact me and we&rsquo;ll find the best way to continue."))
FAQ_ONLINE = [f for f in FAQ_ONLINE if f[0] != "What if my connection drops?"]
ZOOM_STEPS = [
    ("Download Zoom",
     'On a computer, go to <a href="https://zoom.us/download" target="_blank" style="color:{t};text-decoration:underline;">zoom.us/download</a> and download the <strong>Zoom Desktop Client</strong> for Windows or Mac. '
     'On a phone or tablet, search for <strong>Zoom Workplace</strong> (formerly Zoom Cloud Meetings) in the App Store or Google Play.'),
    ("Install it",
     "Open the downloaded file and follow the on-screen instructions. On a phone or tablet, the app installs automatically."),
    ("Create an account, if you don&rsquo;t have one",
     'Open the app or go to <a href="https://zoom.us/signup" target="_blank" style="color:{t};text-decoration:underline;">zoom.us/signup</a>, enter your email address, verify it, then add your name and a password. '
     "You can also sign up with Google, Apple or Facebook."),
    ("Sign in", "Open Zoom and sign in with your details."),
    ("Test your setup",
     'In Zoom, open <strong>Settings</strong> (the gear icon) to check your microphone, speakers and camera, or join a test meeting at '
     '<a href="https://zoom.us/test" target="_blank" style="color:{t};text-decoration:underline;">zoom.us/test</a>.'),
]
PRIVACY_TIPS = ["Keep Zoom updated to the latest version for security fixes.",
                "Choose a private, quiet space where you won&rsquo;t be overheard.",
                "Use headphones if you can, for privacy and clearer sound.",
                "Close other apps and turn off notifications to avoid interruptions."]


def step_rows():
    out = ""
    for i, (title, txt) in enumerate(ZOOM_STEPS, 1):
        out += (f'<tr><td width="34" valign="top" style="width:34px;padding-bottom:14px;">'
                f'<table {T}><tr><td align="center" valign="middle" width="26" height="26" bgcolor="{TEAL}" style="width:26px;height:26px;background-color:{TEAL};border-radius:13px;{SANS}font-size:13px;line-height:26px;font-weight:bold;color:#FFFFFF;">{i}</td></tr></table></td>'
                f'<td valign="top" style="padding-bottom:14px;">{lp(f"<strong>{title}</strong><br>" + txt.format(t=TEAL), 0, 15)}</td></tr>')
    return f'<table {T} width="100%">{out}</table>'


def bullet_rows(items):
    return f'<table {T} width="100%">' + "".join(
        f'<tr><td width="20" valign="top" style="width:20px;{SANS}font-size:15px;line-height:23px;color:{TEAL};">&#10003;</td>'
        f'<td valign="top" style="padding-bottom:6px;">{lp(x, 0, 15)}</td></tr>' for x in items) + '</table>'


online_body = (
    f'<tr><td align="left" style="padding-top:0px;padding-bottom:8px;padding-left:40px;padding-right:40px;">'
    + h1("Your online initial consultation").replace("text-align:center", "text-align:left")
    + V("SESSION_BOX") + GREET.replace("text-align:center", "text-align:left") + BODY_SLOTS + '</td></tr>\n'
    # 1. Confirm and pay
    + card(eyebrow("Action needed") + h2("Confirm your place") + lp(PAY_TXT, 20)
           + big_button(f"Pay {V('FEE')} and confirm", V("PAY_LINK"))
           + f'<table {T} width="100%"><tr><td style="padding-top:20px;"><table {T} width="100%" bgcolor="#FFFFFF" style="background-color:#FFFFFF;border-radius:10px;"><tr><td style="padding-top:14px;padding-bottom:14px;padding-left:16px;padding-right:16px;">'
           + lp(f"<strong>After your consultation</strong><br>{NEXT_TXT}", 0, 14, INK) + '</td></tr></table></td></tr></table>',
           bg=MIST, border=TEAL)
    # 2. Join on Zoom
    + card(f'<table {T} width="100%"><tr><td align="left" style="padding-bottom:16px;">'
           f'<img src="{ZOOM_LOGO}" height="28" alt="Zoom" border="0" style="display:block;height:28px;width:auto;border:0;"></td></tr></table>'
           + h2("Joining your session")
           + lp("We&rsquo;ll meet on Zoom, a widely used video platform chosen for its privacy features, ease of use and reliable connection. "
                "It supports a safe and confidential space for our work together.", 20)
           + big_button("Join your session on Zoom", V("ZOOM_LINK"))
           + f'<table {T} width="100%"><tr><td style="padding-top:12px;">'
           + lp("Use this link at your session time. It&rsquo;s also in the calendar invite.", 0, 13, MUTED) + '</td></tr></table>')
    # 3. Preparing
    + card(eyebrow("Before we meet") + h2("Preparing for your session")
           + lp("Sessions happen in real time, so you can join from the comfort and privacy of your own space.", 14)
           + bullet_rows(["Find a quiet, private space where you won&rsquo;t be interrupted or overheard.",
                          "Use headphones if you can."]))
    # 4. Zoom setup
    + card(eyebrow("Step by step") + h2("Setting up Zoom") + step_rows()
           + lp("If you need any help, please get in touch before your session.", 0, 14, MUTED), bg=MIST, border=MIST)
    # 5. Privacy
    + card(eyebrow("Privacy and security") + h2("Keeping your session private") + bullet_rows(PRIVACY_TIPS))
    # 6. FAQs
    + card(eyebrow("Good to know") + h2("Questions you may have")
           + "".join(item(q, a, 14 if i < len(FAQ_ONLINE) - 1 else 0) for i, (q, a) in enumerate(FAQ_ONLINE)))
    # 7. Portal
    + card(eyebrow("Client portal")
           + lp("Full details about working together are in the client portal.", 14)
           + f'<table {T} width="100%"><tr><td valign="middle">' + lp(f'Password: <strong style="letter-spacing:0.5px;">{V("PORTAL_PASSWORD")}</strong>', 0, 15) + '</td>'
           + f'<td align="right" valign="middle">{outline_button("Open the portal", SITE + "/client-portal", "right")}</td></tr></table>',
           bg=MIST, border=MIST)
    + f'<tr><td align="left" style="padding-top:4px;padding-bottom:0px;padding-left:40px;padding-right:40px;">'
    + lp("If you need to change the time, or have any questions, just reply to this email.", 0, 14, MUTED) + '</td></tr>\n')

FAQ_ON_TXT = "\n\n".join(H.unescape(q) + "\n" + H.unescape(a) for q, a in FAQ_ONLINE)
import re as _re
_strip = lambda x: H.unescape(_re.sub(r"<[^>]+>", "", x.format(t=TEAL)))
online_text = (
    "Hello {{{CLIENT_NAME}}},\n\n{{{SESSION_TEXT}}}\n\n{{{BODY_TEXT}}}\n\n"
    "CONFIRM YOUR PLACE\n" + H.unescape(PAY_TXT) + "\nPay {{{FEE}}} and confirm: {{{PAY_LINK}}}\n\n"
    "After your consultation: " + H.unescape(NEXT_TXT) + "\n\n"
    "JOINING YOUR SESSION\nWe'll meet on Zoom, a widely used video platform chosen for its privacy features, ease of use and reliable connection. It supports a safe and confidential space for our work together.\n"
    "Join your session on Zoom: {{{ZOOM_LINK}}}\nUse this link at your session time. It's also in the calendar invite.\n\n"
    "PREPARING FOR YOUR SESSION\nSessions happen in real time, so you can join from the comfort and privacy of your own space.\n"
    "- Find a quiet, private space where you won't be interrupted or overheard.\n- Use headphones if you can.\n\n"
    "SETTING UP ZOOM\n" + "\n".join(f"{i}. {_strip(t)}: {_strip(x)}" for i, (t, x) in enumerate(ZOOM_STEPS, 1))
    + "\nIf you need any help, please get in touch before your session.\n\n"
    "KEEPING YOUR SESSION PRIVATE\n" + "\n".join("- " + H.unescape(x) for x in PRIVACY_TIPS) + "\n\n"
    f"QUESTIONS YOU MAY HAVE\n{FAQ_ON_TXT}\n\n"
    f"CLIENT PORTAL\n{SITE}/client-portal\nPassword: " + "{{{PORTAL_PASSWORD}}}" + "\n\n"
    "If you need to change the time, or have any questions, just reply to this email."
    + text_footer(CONF, CRISIS_TXT))

add("consultation-online", "Online initial consultation", f"Please confirm your online initial consultation on {V('SESSION_DATE')}", CON,
    "Please confirm your place, plus how to join on Zoom.",
    online_body, footer(CONF, CRISIS), online_text,
    [var("CLIENT_NAME", "there"), var("SESSION_DATE", "the date we arranged")] + SESSION_VARS
    + [dict(x, fallbackValue=x["fallbackValue"].replace("text-align:center", "text-align:left")) for x in body_vars(CNS)]
    + [var("FEE", "the session fee"), var("PAY_LINK", f"mailto:{CONTACT}"),
       var("ZOOM_LINK", f"mailto:{CONTACT}"),
       var("PORTAL_PASSWORD", PORTAL_PW)])


# ---------------------------------------------------------------- online-session-link (Zoom, established clients)
# For ongoing individual or couple clients whose sessions are on Zoom. No fee, payment or onboarding content.
# Couples: CLIENT_NAME greets both ("Kate and James"); the builder's couple_vars() adds one joining-together tip.
OSL = ["Here&rsquo;s the link for our next session on Zoom. The time and date are shown above, and the link is also in the calendar invite.",
       "If you&rsquo;re no longer able to attend, please let me know as soon as you can. Cancellations are handled as set out in our therapy agreement."]
OSL_PREP = ["Find a quiet, private space where you won&rsquo;t be interrupted or overheard.",
            "Use headphones if you can, for privacy and clearer sound.",
            "Close other apps and turn off notifications before we start."]
osl_body = (
    f'<tr><td align="left" style="padding-top:0px;padding-bottom:8px;padding-left:40px;padding-right:40px;">'
    + h1("Joining our online session").replace("text-align:center", "text-align:left")
    + V("SESSION_BOX") + GREET.replace("text-align:center", "text-align:left") + BODY_SLOTS + '</td></tr>\n'
    # 1. Join
    + card(f'<table {T} width="100%"><tr><td align="left" style="padding-bottom:16px;">'
           f'<img src="{ZOOM_LOGO}" height="28" alt="Zoom" border="0" style="display:block;height:28px;width:auto;border:0;"></td></tr></table>'
           + h2("Your link for this session")
           + lp("Please use the button below at our session time. If Zoom asks for your name and email, use the ones you registered with.", 20)
           + big_button("Join our session on Zoom", V("ZOOM_LINK"))
           + f'<table {T} width="100%"><tr><td style="padding-top:14px;">'
           + lp(f'If the button doesn&rsquo;t work, copy this link into your browser:<br><a href="{V("ZOOM_LINK")}" target="_blank" style="color:{TEAL};text-decoration:underline;word-break:break-all;">{V("ZOOM_LINK")}</a>', 8, 13, MUTED)
           + lp("Please keep this link private. It&rsquo;s set up only for our sessions.", 0, 13, MUTED) + '</td></tr></table>',
           bg=MIST, border=TEAL)
    # 2. Before we meet (+ optional couple tip row)
    + card(eyebrow("Before we meet") + h2("A few moments to prepare")
           + bullet_rows(OSL_PREP).replace("</table>", V("COUPLE_TIP") + "</table>", 1))
    + f'<tr><td align="left" style="padding-top:4px;padding-bottom:0px;padding-left:40px;padding-right:40px;">'
    + lp("If you have any trouble joining, or any questions, just reply to this email.", 0, 14, MUTED) + '</td></tr>\n')

osl_text = (
    "Hello {{{CLIENT_NAME}}},\n\n{{{SESSION_TEXT}}}\n\n{{{BODY_TEXT}}}\n\n"
    "YOUR LINK FOR THIS SESSION\nPlease use this link at our session time. If Zoom asks for your name and email, use the ones you registered with.\n"
    "Join our session on Zoom: {{{ZOOM_LINK}}}\nPlease keep this link private. It's set up only for our sessions.\n\n"
    "A FEW MOMENTS TO PREPARE\n" + "\n".join("- " + H.unescape(x) for x in OSL_PREP) + "{{{COUPLE_TIP_TEXT}}}\n\n"
    "If you have any trouble joining, or any questions, just reply to this email."
    + text_footer(CONF, CRISIS_TXT))

add("online-session-link", "Link to scheduled online session", f"Your link for our session on {V('SESSION_DATE')}", CON,
    "The Zoom link for our next session.",
    osl_body, footer(CONF, CRISIS), osl_text,
    [var("CLIENT_NAME", "there"), var("SESSION_DATE", "the date we arranged")] + SESSION_VARS
    + [dict(x, fallbackValue=x["fallbackValue"].replace("text-align:center", "text-align:left")) for x in body_vars(OSL)]
    + [var("ZOOM_LINK", f"mailto:{CONTACT}"), var("COUPLE_TIP", ""), var("COUPLE_TIP_TEXT", "")])

# ---------------------------------------------------------------- enquiry-received
ENQ = ["Thank you for your message. I&rsquo;ve received your enquiry and will reply personally as soon as I can, usually within a few working days.",
       "Anything you share with me is treated confidentially, in line with the professional body's ethical framework and UK data protection law."]
add("enquiry-received", "Enquiry received", "Thank you for getting in touch", CON,
    "I&rsquo;ve received your enquiry and will reply personally.",
    row(h1("Thank you for getting in touch") + GREET + BODY_SLOTS),
    footer(CONF, CRISIS),
    "Hello {{{CLIENT_NAME}}},\n\n{{{BODY_TEXT}}}" + text_footer(CONF, CRISIS_TXT),
    [var("CLIENT_NAME", "there")] + body_vars(ENQ))

# ---------------------------------------------------------------- waitlist-added
WLA = ["Thank you for your patience. I&rsquo;ve added you to my waiting list, and I&rsquo;ll be in touch as soon as a space becomes available on the days and times you shared with me.",
       "If your availability changes, or you no longer need a space, just reply and let me know. I&rsquo;ll only keep your details while you&rsquo;re on the list."]
add("waitlist-added", "Added to waiting list", "You're on my waiting list", CON,
    "Thank you for your patience.",
    row(h1("You&rsquo;re on my waiting list") + GREET + BODY_SLOTS),
    footer(CONF, CRISIS),
    "Hello {{{CLIENT_NAME}}},\n\n{{{BODY_TEXT}}}" + text_footer(CONF, CRISIS_TXT),
    [var("CLIENT_NAME", "there")] + body_vars(WLA))

# ---------------------------------------------------------------- waitlist-offer
WLO = ["I&rsquo;m pleased to let you know that I can now offer you an initial consultation."]
add("waitlist-offer", "Waiting list space offer", "A space has become available", CON,
    "I can now offer you an initial consultation.",
    row(h1("A space has become available") + GREET + BODY_SLOTS)
    + details([("Offered time", V("OFFER_DETAILS"), True), ("Please reply by", V("RESPOND_BY"), False)])
    + row(p("Please reply to accept, or let me know if this time doesn&rsquo;t suit you. If I haven&rsquo;t heard from you by the date above, I may offer the space to the next person waiting, and you&rsquo;re welcome to stay on the list.", 15, 23, INK, 0), 4),
    footer(CONF, CRISIS),
    "Hello {{{CLIENT_NAME}}},\n\n{{{BODY_TEXT}}}\n\nOffered time: {{{OFFER_DETAILS}}}\nPlease reply by: {{{RESPOND_BY}}}\n\nPlease reply to accept, or let me know if this time doesn't suit you. If I haven't heard from you by the date above, I may offer the space to the next person waiting, and you're welcome to stay on the list." + text_footer(CONF, CRISIS_TXT),
    [var("CLIENT_NAME", "there"), var("OFFER_DETAILS", "To be confirmed"), var("RESPOND_BY", "Within the next week")] + body_vars(WLO))

# ---------------------------------------------------------------- waitlist-checkin
WLC = ["You&rsquo;ve been on my waiting list for a while, and I wanted to check whether you&rsquo;d still like a space with me.",
       "Please reply to let me know if you&rsquo;d like to stay on the list, and whether your preferred days and times have changed. If you no longer need a space, that&rsquo;s absolutely fine; just let me know and I&rsquo;ll remove your details."]
add("waitlist-checkin", "Waiting list check-in", "Are you still hoping for a space?", CON,
    "Checking in about your place on my waiting list.",
    row(h1("Checking in") + GREET + BODY_SLOTS),
    footer(CONF, CRISIS),
    "Hello {{{CLIENT_NAME}}},\n\n{{{BODY_TEXT}}}" + text_footer(CONF, CRISIS_TXT),
    [var("CLIENT_NAME", "there")] + body_vars(WLC))

# ---------------------------------------------------------------- payment-reminder
PAY = ["If anything is making payment difficult at the moment, please reply and let me know, and we can talk about it."]
add("payment-reminder", "Payment reminder", "A gentle reminder about your invoice", INV,
    "A gentle reminder about an outstanding invoice.",
    row(h1("A gentle reminder") + GREET
        + p("This is a gentle reminder that the invoice below is now past its due date. If you&rsquo;ve already paid, thank you, and please disregard this email.", mb=20))
    + details([("Invoice number", V("INVOICE_NUMBER"), False), ("Due date", V("DUE_DATE"), False), ("Amount outstanding", V("AMOUNT"), True)])
    + button("View and pay invoice", V("PAY_LINK")) + pay_icons()
    + row(BODY_SLOTS, 4),
    footer(CONF, "Questions about this invoice? Just reply to this email."),
    "Hello {{{CLIENT_NAME}}},\n\nThis is a gentle reminder that the invoice below is now past its due date. If you've already paid, thank you, and please disregard this email.\n\nInvoice number: {{{INVOICE_NUMBER}}}\nDue date: {{{DUE_DATE}}}\nAmount outstanding: {{{AMOUNT}}}\n\nView and pay: {{{PAY_LINK}}}\n\n{{{BODY_TEXT}}}"
    + text_footer(CONF, "Questions about this invoice? Just reply to this email."),
    [var("CLIENT_NAME", "there"), var("INVOICE_NUMBER", "See your invoice"), var("DUE_DATE", "See your invoice"),
     var("AMOUNT", "See your invoice"), var("PAY_LINK", f"mailto:{CONTACT}")] + body_vars(PAY))

# ---------------------------------------------------------------- holiday-closure (broadcast)
HOL = ["I won&rsquo;t be checking emails while I&rsquo;m away, but I&rsquo;ll reply to any messages when I&rsquo;m back."]
SUPPORT = ("If you need support while I&rsquo;m away, you can call the Samaritans on 116 123 (free, 24 hours a day), "
           "contact NHS 111, or call 999 in an emergency.")
add("holiday-closure", "Holiday closure", f"Practice closure: {V('CLOSURE_DATES')}", UPD,
    "Dates the practice will be closed.",
    row(h1("Practice closure") + GREET
        + p(f"The practice will be closed {V('CLOSURE_DATES')}, and sessions will resume as usual from {V('RETURN_DATE')}.") + BODY_SLOTS)
    + info_box(SUPPORT),
    footer(CLIENT_NOTE, None, unsubscribe=True),
    "Hello {{{CLIENT_NAME}}},\n\nThe practice will be closed {{{CLOSURE_DATES}}}, and sessions will resume as usual from {{{RETURN_DATE}}}.\n\n{{{BODY_TEXT}}}\n\n" + H.unescape(SUPPORT)
    + text_footer(CLIENT_NOTE_TXT, None, True),
    [var("CLIENT_NAME", "there"), var("CLOSURE_DATES", "over the holiday period"), var("RETURN_DATE", "my return")] + body_vars(HOL))

# ---------------------------------------------------------------- practice-update (broadcast)
add("practice-update", "Practice update", V("HEADLINE"), UPD,
    "An update from the practice.",
    row(h1(V("HEADLINE")) + GREET + BODY_SLOTS),
    footer(CLIENT_NOTE, CRISIS, unsubscribe=True),
    "{{{HEADLINE}}}\n\nHello {{{CLIENT_NAME}}},\n\n{{{BODY_TEXT}}}" + text_footer(CLIENT_NOTE_TXT, CRISIS_TXT, True),
    [var("CLIENT_NAME", "there"), var("HEADLINE", "An update from the practice")]
    + body_vars(["I wanted to share a short update about the practice. If you have any questions, just reply to this email."]))

# ---------------------------------------------------------------- announcement (broadcast)
add("announcement", "Announcement", V("HEADLINE"), UPD,
    "News from the practice.",
    row(h1(V("HEADLINE")) + GREET + BODY_SLOTS) + button(V("BUTTON_TEXT"), V("BUTTON_LINK")),
    footer("You&rsquo;re receiving this because you&rsquo;re a client of, or have enquired with, the practice.", None, unsubscribe=True),
    "{{{HEADLINE}}}\n\nHello {{{CLIENT_NAME}}},\n\n{{{BODY_TEXT}}}\n\n{{{BUTTON_TEXT}}}: {{{BUTTON_LINK}}}"
    + text_footer("You're receiving this because you're a client of, or have enquired with, the practice.", None, True),
    [var("CLIENT_NAME", "there"), var("HEADLINE", "News from the practice"),
     var("BUTTON_TEXT", "Visit my website"), var("BUTTON_LINK", SITE)]
    + body_vars(["I wanted to share some news about the practice. You can find out more using the button below."]))

# ---------------------------------------------------------------- client-message (one-to-one note, no unsubscribe)
add("client-message", "Client message", V("HEADLINE"), UPD,
    "A message from the practice.",
    row(h1(V("HEADLINE")) + GREET + BODY_SLOTS),
    footer(CLIENT_NOTE, CRISIS, unsubscribe=False),
    "{{{HEADLINE}}}\n\nHello {{{CLIENT_NAME}}},\n\n{{{BODY_TEXT}}}" + text_footer(CLIENT_NOTE_TXT, CRISIS_TXT, False),
    [var("CLIENT_NAME", "there"), var("HEADLINE", "A message from the practice")]
    + body_vars(["I wanted to get in touch with a short message. If you have any questions, just reply to this email."]))

if __name__ == "__main__":
    import os, re
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    os.makedirs(out, exist_ok=True)
    for a, t in TPL.items():
        open(os.path.join(out, f"{a}.html"), "w").write(t["html"])
        used = set(re.findall(r"\{\{\{([A-Z_0-9]+)\}\}\}", t["html"] + t["text"] + t["subject"])) - {"RESEND_UNSUBSCRIBE_URL"}
        declared = {v["key"] for v in t["variables"]}
        assert used <= declared, (a, used - declared)
        assert all(v["fallbackValue"] is not None for v in t["variables"])
        print(f"{a:28} html={len(t['html']):5} vars={len(declared):2} unused={sorted(declared - used)}")
    json.dump(TPL, open(os.path.join(out, "all.json"), "w"), indent=1)
    left = sorted(a for a, t in TPL.items() if "[PLACEHOLDER" in t["html"] + t["text"] + json.dumps(t["variables"]))
    if left:
        print("Not ready to upload: [PLACEHOLDER] still in " + ", ".join(left) + ". Set the PRACTICE_* values from the settings first.")
