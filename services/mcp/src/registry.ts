/**
 * Legal sources registry: official URLs only, no body text.
 * Subset of docs/specs/legal-sources-registry.md (three UK bodies, status "ok" on 2026-12-15).
 * TODO (M3): replace with the typed data from `packages/registry`; the shapes below match its columns.
 */

export type SourceKind = "index" | "ethics" | "conduct" | "complaints" | "compliance" | "guidance" | "regulator";

export interface BodySource {
  id: string;
  kind: SourceKind;
  title: string;
  url: string;
  watch: boolean;
  checked: string;
}

export interface Body {
  id: string;
  country: string;
  /** The body's own name. Called `title` here (not `name`) so privacy scans can ban `name` outright. */
  title: string;
  short_name: string;
  kind: "accrediting" | "regulator" | "tax";
  site_url: string;
  sources: BodySource[];
}

const CHECKED = "2026-12-15";

export const BODIES: readonly Body[] = [
  {
    id: "bacp",
    country: "GB",
    title: "British Association for Counselling and Psychotherapy",
    short_name: "BACP",
    kind: "accrediting",
    site_url: "https://www.bacp.co.uk/",
    sources: [
      { id: "UK-BACP-01", kind: "index", title: "Ethical Framework for the Counselling Professions (hub page)", url: "https://www.bacp.co.uk/events-and-resources/ethics-hub/ethical-framework-for-the-counselling-professions/", watch: true, checked: CHECKED },
      { id: "UK-BACP-04", kind: "complaints", title: "Professional Conduct (protecting the public)", url: "https://www.bacp.co.uk/about-us/protecting-the-public/professional-conduct/", watch: true, checked: CHECKED },
      { id: "UK-BACP-05", kind: "index", title: "Protecting the public", url: "https://www.bacp.co.uk/about-us/protecting-the-public/", watch: true, checked: CHECKED },
    ],
  },
  {
    id: "ukcp",
    country: "GB",
    title: "UK Council for Psychotherapy",
    short_name: "UKCP",
    kind: "accrediting",
    site_url: "https://www.psychotherapy.org.uk/",
    sources: [
      { id: "UK-UKCP-01", kind: "index", title: "Standards, guidance and policies", url: "https://www.psychotherapy.org.uk/ukcp-members/standards-guidance-and-policies/", watch: true, checked: CHECKED },
      { id: "UK-UKCP-04", kind: "complaints", title: "Complaints and Conduct Process", url: "https://www.psychotherapy.org.uk/ukcp-members/complaints/", watch: true, checked: CHECKED },
    ],
  },
  {
    id: "hcpc",
    country: "GB",
    title: "Health and Care Professions Council",
    short_name: "HCPC",
    kind: "regulator",
    site_url: "https://www.hcpc-uk.org/",
    sources: [
      { id: "UK-HCPC-01", kind: "regulator", title: "Standards of conduct, performance and ethics", url: "https://www.hcpc-uk.org/standards/standards-of-conduct-performance-and-ethics/", watch: true, checked: CHECKED },
      { id: "UK-HCPC-03", kind: "regulator", title: "Concerns (fitness to practise)", url: "https://www.hcpc-uk.org/concerns/", watch: true, checked: CHECKED },
    ],
  },
];

export const findBody = (id: string): Body | undefined => BODIES.find((b) => b.id === id);
