# consultation-online (Zoom)

| Field | Value |
| --- | --- |
| Name | Online initial consultation |
| Subject | Please confirm your online initial consultation on {{{SESSION_DATE}}} |
| From | `%%PRACTITIONER%% <%%CONTACT%%>`; reply-to `%%CONTACT%%` |
| Preheader | Please confirm your place, plus how to join on Zoom. |
| Heading | Your online initial consultation |
| Footer | Top note: CONF. Bold notice: CRISIS. No Unsubscribe |
| Alignment | Left, card layout (see `_shared.md`) |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| SESSION_DATE | the date we arranged |
| SESSION_BOX, SESSION_TEXT | empty |
| BODY_1 | Default consultation message (see `_shared.md`), left-aligned |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Default message, plain text |
| FEE | the session fee |
| PAY_LINK | `mailto:%%CONTACT%%` |
| ZOOM_LINK | `mailto:%%CONTACT%%` |
| PORTAL_PASSWORD | Please ask me for the current password |

Always ask for the booking payment link and the Zoom meeting link for that session. Never invent either. Box label for example: "Couples therapy · Online initial consultation", join link `{{{ZOOM_LINK}}}`, left-aligned, calendar location is the Zoom link. No ROOM_TEXT.

## Layout, top to bottom

1. Heading, `{{{SESSION_BOX}}}`, greeting, message slots (left-aligned row).
2. Card "Confirm your place" (primary): see `_shared.md`.
3. Card "Joining your session" (white, sage border): Zoom logo; heading "Joining your session"; "We'll meet on Zoom, a widely used video platform chosen for its privacy features, ease of use and reliable connection. It supports a safe and confidential space for our work together."; large button "Join your session on Zoom" to `{{{ZOOM_LINK}}}`; muted 13px: "Use this link at your session time. It's also in the calendar invite."
4. Card "Preparing for your session" (white): eyebrow "Before we meet"; "Sessions happen in real time, so you can join from the comfort and privacy of your own space."; ticks: "Find a quiet, private space where you won't be interrupted or overheard." and "Use headphones if you can."
5. Card "Setting up Zoom" (mist): eyebrow "Step by step"; the five numbered steps below; muted 14px: "If you need any help, please get in touch before your session."
6. Card "Keeping your session private" (white): eyebrow "Privacy and security"; ticks for the four privacy tips below.
7. Card "Questions you may have" (white): the three FAQs in `_shared.md` (the online template does not add a connection-drops FAQ).
8. Card "Client portal" (mist): "Full details about working together are in the client portal." with the password and button (see `_shared.md`).
9. Closing line: "If you need to change the time, or have any questions, just reply to this email."

Zoom setup steps (a step title in bold, then its text):

1. **Download Zoom**: On a computer, go to zoom.us/download (link `https://zoom.us/download`) and download the **Zoom Desktop Client** for Windows or Mac. On a phone or tablet, search for **Zoom Workplace** (formerly Zoom Cloud Meetings) in the App Store or Google Play.
2. **Install it**: Open the downloaded file and follow the on-screen instructions. On a phone or tablet, the app installs automatically.
3. **Create an account, if you don't have one**: Open the app or go to zoom.us/signup (link `https://zoom.us/signup`), enter your email address, verify it, then add your name and a password. You can also sign up with Google, Apple or Facebook.
4. **Sign in**: Open Zoom and sign in with your details.
5. **Test your setup**: In Zoom, open **Settings** (the gear icon) to check your microphone, speakers and camera, or join a test meeting at zoom.us/test (link `https://zoom.us/test`).

Privacy tips:

- Keep Zoom updated to the latest version for security fixes.
- Choose a private, quiet space where you won't be overheard.
- Use headphones if you can, for privacy and clearer sound.
- Close other apps and turn off notifications to avoid interruptions.

## Plain text

```text
Hello {{{CLIENT_NAME}}},

{{{SESSION_TEXT}}}

{{{BODY_TEXT}}}

CONFIRM YOUR PLACE
To confirm your initial consultation, please pay the session fee of {{{FEE}}} in advance.
Pay {{{FEE}}} and confirm: {{{PAY_LINK}}}

After your consultation: If we agree to continue after the initial consultation, I'll send you a therapy agreement to review and sign. It explains how and when ongoing sessions are invoiced.

JOINING YOUR SESSION
We'll meet on Zoom, a widely used video platform chosen for its privacy features, ease of use and reliable connection. It supports a safe and confidential space for our work together.
Join your session on Zoom: {{{ZOOM_LINK}}}
Use this link at your session time. It's also in the calendar invite.

PREPARING FOR YOUR SESSION
Sessions happen in real time, so you can join from the comfort and privacy of your own space.
- Find a quiet, private space where you won't be interrupted or overheard.
- Use headphones if you can.

SETTING UP ZOOM
1 to 5: each step title, a colon, then its text, with HTML tags removed.
If you need any help, please get in touch before your session.

KEEPING YOUR SESSION PRIVATE
- (the four privacy tips)

QUESTIONS YOU MAY HAVE
(the three FAQs, each question on its own line followed by its answer)

CLIENT PORTAL
%%SITE%%/client-portal
Password: {{{PORTAL_PASSWORD}}}

If you need to change the time, or have any questions, just reply to this email.
```

Then the plain-text footer.
