# online-session-link (Zoom, ongoing clients)

For ongoing individual or couple clients whose sessions are on Zoom. No fee, payment or onboarding content. It can also serve as the reminder.

| Field | Value |
| --- | --- |
| Name | Link to scheduled online session |
| Subject | Your link for our session on {{{SESSION_DATE}}} |
| From | `%%PRACTITIONER%% <%%CONTACT%%>`; reply-to `%%CONTACT%%` |
| Preheader | The Zoom link for our next session. |
| Heading | Joining our online session |
| Footer | Top note: CONF. Bold notice: CRISIS. No Unsubscribe |
| Alignment | Left, card layout (see `_shared.md`) |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there (for a couple, greet both: "Kate and James") |
| SESSION_DATE | the date we arranged |
| SESSION_BOX, SESSION_TEXT | empty |
| BODY_1 | Standard wording below, left-aligned, two paragraphs |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Standard wording, plain text |
| ZOOM_LINK | `mailto:%%CONTACT%%` |
| COUPLE_TIP, COUPLE_TIP_TEXT | empty (see the couple tip in `../blocks.md`) |

Standard wording (replaced entirely by an approved custom message; it mentions the cancellation terms, so keep that idea):

1. "Here's the link for our next session on Zoom. The time and date are shown above, and the link is also in the calendar invite."
2. "If you're no longer able to attend, please let me know as soon as you can. Cancellations are handled as set out in our therapy agreement."

`ZOOM_LINK` is the client's registration link (`/meeting/register/`), exactly as given. Never the host link from the calendar (`zoom.us/j/...`), never invented. Box label "Online session" (discreet), join link `{{{ZOOM_LINK}}}`, left-aligned, calendar location is the Zoom link.

## Layout, top to bottom

1. Heading, `{{{SESSION_BOX}}}`, greeting, message slots (left-aligned row).
2. Card "Your link for this session" (mist, teal border): Zoom logo; heading "Your link for this session"; "Please use the button below at our session time. If Zoom asks for your name and email, use the ones you registered with."; large button "Join our session on Zoom" to `{{{ZOOM_LINK}}}`; muted 13px: "If the button doesn't work, copy this link into your browser:" and the link written out (teal, underlined, `word-break:break-all`); muted 13px: "Please keep this link private. It's set up only for our sessions."
3. Card "A few moments to prepare" (white): eyebrow "Before we meet"; ticks:
   - "Find a quiet, private space where you won't be interrupted or overheard."
   - "Use headphones if you can, for privacy and clearer sound."
   - "Close other apps and turn off notifications before we start."
   - then `{{{COUPLE_TIP}}}` as a final tick row.
4. Closing line: "If you have any trouble joining, or any questions, just reply to this email."

## Plain text

```text
Hello {{{CLIENT_NAME}}},

{{{SESSION_TEXT}}}

{{{BODY_TEXT}}}

YOUR LINK FOR THIS SESSION
Please use this link at our session time. If Zoom asks for your name and email, use the ones you registered with.
Join our session on Zoom: {{{ZOOM_LINK}}}
Please keep this link private. It's set up only for our sessions.

A FEW MOMENTS TO PREPARE
- Find a quiet, private space where you won't be interrupted or overheard.
- Use headphones if you can, for privacy and clearer sound.
- Close other apps and turn off notifications before we start.{{{COUPLE_TIP_TEXT}}}

If you have any trouble joining, or any questions, just reply to this email.
```

Then the plain-text footer.
