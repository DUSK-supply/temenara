# Saved copy header

Every saved copy starts with this header, then the content. Values with a colon stay in double quotes.

```
---
title: "<document title>"
body: "<body>"
country: "<country>"
doc_type: "ethics | conduct | complaints | compliance | guidance"
source_url: "<official address>"
fetched: "<YYYY-MM-DD>"
recheck_by: "<YYYY-MM-DD>"
version_or_effective: "<as the source states it, or 'not stated'>"
copy_type: "full | summary"
status: "current | superseded | not retrieved, fetch manually"
---
Copy for the practitioner's own reference. Copyright stays with the publisher. Check the source before relying on it. This is not legal advice.
```

Rules:
- A copy without `source_url`, `fetched` and `recheck_by` is not saved.
- A summary is labelled as a summary. Never present a paraphrase as the body's own words.
- `status: superseded` keeps the file and names the file that replaces it in the content.
