# Client resources and Download all bundles

Used by session-resources emails. The client-resources skill covers finding and previewing worksheets; these are the email rules.

## Resource lookup (Client Resources connector)

Every client resource (wheel, worksheet, e-book, course or similar) comes from the **Client Resources** connector (`client-resources`). It's read-only. Never ask the practitioner for a resource URL or image, and never invent, guess or reuse one from memory or from earlier in the conversation.

1. **Search:** when they mention a resource, by name or in their own words (for example "the grief wheel" or "the one about thinking patterns"), call `search_resources` with their wording. Search separately for each resource they mention.
2. **Decide the match:**
   - **One clear match:** if there's exactly one match, or the top match is an exact name match clearly ahead of the others, tell them which resource you'll use (title plus its one-line description) and ask them to confirm.
   - **Several plausible matches, or `ambiguous` is true:** list the candidates by title and ask them to choose. Similar names are different resources, for example "Feelings Wheel" and "Feelings and Body Wheel". If `ambiguous` is true but there's only one candidate, ask "Is it the X?" rather than assuming.
   - **No matches:** say no matching resource was found and offer to try different wording. Never fill the gap with a URL.
3. **Fetch:** after they confirm, call `get_resource` with the chosen id for the final values.
4. **Map exactly as returned**, with no rewriting, shortening or re-encoding. Use `from_catalogue(resource)`:
   - `url` is the resource's download link;
   - `preview_url` is the preview image;
   - `title` is the resource title;
   - `format` is the detail line under the title, for example "PDF". The practitioner wants name and type only, so leave `email_blurb` and `description` out of the email unless they ask for them;
   - the button text is always "Download", so ignore `cta_label`;
   - the template has no icon slot, so ignore `icon_url`.
5. **Several resources:** repeat the search and confirmation for each one. The template holds up to 6 resources per email.
6. **Connector problems:** if the connector is unavailable, returns an error, or can't load the catalogue, tell their plainly and stop. Don't ask them for URLs instead, and don't send.

## Download all bundle (two or more resources)

The template already has a `DOWNLOAD_ALL` slot. It's the final item, after all the individual resources. Fill it with the Download all block and the expiry note from `blocks.md`.

1. **When to create it:** only after the practitioner has confirmed the final list, and only if it has 2 or more resources. Call `create_bundle` with exactly those ids. Never call it before the list is confirmed.
2. **One resource:** don't create a bundle and don't show a Download all button.
3. **The list changes:** if they add, removes or swaps a resource, call `create_bundle` again with the new list and use only the new link. Never reuse a `bundle_url` from earlier in the conversation.
4. **What the email shows:** each resource keeps its own permanent `url` and preview. Then comes the "Download all N files (.zip)" button using `bundle_url`. Under it goes this note: "The Download all link is valid for 24 hours. Valid until <expires_at in UK time, for example Fri 4 Dec, 8:30pm>. The individual links above stay available."
5. **Timing:**
   - The link lasts 24 hours from creation, so create the bundle as close to sending as possible.
   - If they want the email scheduled or sent more than about an hour from now, warn them. Then either create the bundle at send time, or tell their how much time the link will have left when the client gets it.
   - If more than an hour has passed between creating the bundle and their approving the send, create it again just before sending and show them the new expiry.
6. **If it fails:** if `create_bundle` fails or returns an error, tell them and ask whether to send without the Download all button. Don't invent a link, and don't send until they decide.
7. **If the slot is missing:** if the live template ever lacks the `DOWNLOAD_ALL` slot, tell them what's needed (a slot for the button and the expiry note, or `download_all_url`, `download_all_label` and `download_all_note`). Don't send until the template has it.
