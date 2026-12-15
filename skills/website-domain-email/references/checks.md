# Website, domain and email checks

| Area | Check | Good looks like | Tool |
| --- | --- | --- | --- |
| Website | Home, About, fees, contact, privacy notice load over HTTPS | 200, valid certificate, no mixed content | WebFetch |
| Website | Facts agree with Notion (fees, hours, rooms, cancellation terms) | No conflicts | consistency-checker agent |
| Website | professional body logos used as the bodies allow | Current membership, correct wording | bodies' logo guidance |
| Website | Privacy and cookie notices present and current | Linked in the footer, dated | WebFetch |
| DNS | MX points to the mailbox provider | As set up by the practitioner's administrator | Cloudflare (read) |
| DNS | SPF includes the sending services, one record only | Single v=spf1 record ending ~all or -all | Cloudflare (read) |
| DNS | DKIM for Resend verified | Resend domain status verified | Resend get-domain |
| DNS | DMARC published with a reporting address | p=none to start, moving to quarantine once reports are clean | Cloudflare (read) |
| Email | Bounces and complaints in the last 30 days | Bounce under 2%, complaints near 0 | Resend list-emails (counts) |
| Email | Suppressions reviewed | Each one understood; none removed without the practitioner | Resend list-suppressions |
| Email | Templates render on mobile and in dark mode | Readable, buttons work | Test send to the two test recipients |
| Accessibility | Contrast, headings, alt text, link text, labels, focus | WCAG 2.2 AA | design:accessibility-review |
| Forms | Tally forms: labels, required fields, privacy text | Clear, minimal data | Tally list_forms, load_form (structure only; answers never read) |

Changes are proposed as a list for the practitioner's administrator, with the exact record or setting and why.
