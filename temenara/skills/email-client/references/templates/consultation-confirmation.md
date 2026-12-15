# consultation-confirmation (in person)

Live Resend alias: `in-person-initial-consultation`. Use the live alias when sending; "consultation-confirmation" is the name used in older notes. For a Zoom consultation use `consultation-online`.

| Field | Value |
| --- | --- |
| Name | In-person initial consultation |
| Subject | Please confirm your initial consultation on {{{SESSION_DATE}}} |
| From | `%%PRACTITIONER%% <%%CONTACT%%>`; reply-to `%%CONTACT%%` |
| Preheader | Please confirm your place, plus how to find me and what to expect. |
| Heading | Your initial consultation |
| Footer | Top note: CONF. Bold notice: CRISIS. No Unsubscribe |
| Alignment | Left, card layout (see `_shared.md`) |

## Variables and fallbacks

| Key | Fallback |
| --- | --- |
| CLIENT_NAME | there |
| SESSION_DATE | the date we arranged |
| SESSION_BOX, SESSION_TEXT | empty |
| BODY_1 | Default consultation message (see `_shared.md`), left-aligned paragraphs |
| BODY_2, BODY_3 | empty |
| BODY_TEXT | Default message, plain text |
| FEE | the session fee |
| PAY_LINK | `mailto:%%CONTACT%%` |
| ROOM_TEXT | the main consulting room (use the room name from the settings) |
| PORTAL_PASSWORD | Please ask me for the current password (set it only if the password changes) |

Always ask for the booking payment link. It is specific to that consultation date. Never invent one. Box label for example: "Couples therapy · Initial consultation", left-aligned, with calendar links.

## Layout, top to bottom

1. Heading, `{{{SESSION_BOX}}}`, greeting, `{{{BODY_1}}}{{{BODY_2}}}{{{BODY_3}}}` in one left-aligned row.
2. Card "Confirm your place" (primary): see `_shared.md`.
3. Card "Finding me" (mist): eyebrow "Finding me"; the address in bold (`%%ADDRESS%%`); `%%DIRECTIONS%%`; an outline button "Open the map" to `%%MAP_LINK%%` only if a map link exists.
4. Card "When you arrive" (white): eyebrow "On the day", heading "When you arrive", three items:
   - **Parking**: `%%PARKING%%`
   - **Timing**: "Please arrive promptly at your agreed time, rather than early."
   - **Where we'll meet**: "We'll meet in {{{ROOM_TEXT}}}. %%WAY_IN%%"
5. Card "Questions you may have" (white): the three FAQs in `_shared.md`.
6. Card "Client portal" (mist): see `_shared.md`.
7. Closing line: "If you need to change the time, or have any questions, just reply to this email."

## Plain text

```text
Hello {{{CLIENT_NAME}}},

{{{SESSION_TEXT}}}

{{{BODY_TEXT}}}

CONFIRM YOUR PLACE
To confirm your initial consultation, please pay the session fee of {{{FEE}}} in advance.
Pay {{{FEE}}} and confirm: {{{PAY_LINK}}}

After your consultation: If we agree to continue after the initial consultation, I'll send you a therapy agreement to review and sign. It explains how and when ongoing sessions are invoiced.

FINDING ME
%%ADDRESS%%
%%DIRECTIONS%%
Map: %%MAP_LINK%%

WHEN YOU ARRIVE
Parking: %%PARKING%%
Timing: Please arrive promptly at your agreed time, rather than early.
Where we'll meet: We'll meet in {{{ROOM_TEXT}}}. %%WAY_IN%%

QUESTIONS YOU MAY HAVE
(the three FAQs, each question on its own line followed by its answer)

CLIENT PORTAL
Full details, including initial consultations on Zoom: %%SITE%%/client-portal
Password: {{{PORTAL_PASSWORD}}}

If you need to change the time, or have any questions, just reply to this email.
```

Leave out the "Map:" line if there is no map link. Then the plain-text footer.
