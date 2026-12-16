# How the Notion tools behave in this workspace

Learned while building the Notion teamspace.

- The workspace is not on a Business plan, so SQL and rows-mode queries share a small quota (it ran out on 9 December and reset after about 30 minutes). Read through saved views in view mode: view_url `https://app.notion.com/p/<database id>?v=<view id without dashes>`. View mode shows formula values only as references, so work out formulas yourself (for example days waiting).
- Formula filters are not supported in the view definition language. Charts: `CHART number|column|donut AGGREGATE sum ON "Prop"`, with GROUP BY for the x-axis.
- Template buttons can't be edited or re-created, so never replace the whole content of a page that has them; use update_content.
- Moving a linked view within a page is one update_content call that adds the tag in the new place and removes it from the old. Inserting a tag on another page makes a copy, and removing the original needs the practitioner's yes.
- Several update_content inserts at one anchor can land in reverse order. Fetch after big edits. The fix: one old_str covering the whole region, replaced by the whole region in the right order.
- Moving database rows drops their properties. create-view with parent_page_id appends at the end of the page.
- Mentions are written `<mention url="..."/>`. Select option names can't contain commas.
- Wiki (Practice handbook): create pages with parent database_id (page_id gives object_not_found) and the property key "title". The wiki home is edited with update-page on the wiki URL; replacing content must keep each wiki page's `<page>` tag.
- update_content with the exact fetched text can remove template promo callouts, including their buttons.
- Archive pattern: describe template promo blocks on a page under Archive > Template extras, then remove them; move whole template databases with move-pages so their samples stay intact.
- The Notion connector acts as the practitioner and can open locked pages: a reason for more care, not less.
