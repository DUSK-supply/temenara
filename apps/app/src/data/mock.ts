import type {
  AuditItem, CapacitySummary, Client, CpdEntry, DiarySlot, DiffEntry, DriftItem, Framework,
  Integration, Invoice, MtdQuarter, OverviewStat, PracticeProfile, WaitlistEntry,
} from "./types";

export const profile: PracticeProfile = {
  practiceName: "Example Practice (demo)",
  country: "United Kingdom",
  modality: "Integrative counselling",
  bodies: ["BACP", "NCPS"],
  sessionFeeGbp: 60,
  currency: "GBP",
  vatRegistered: false,
};

export const clients: Client[] = [
  { id: "IND-001", initials: "A.B.", kind: "individual", status: "active", nextSession: "2026-12-17", contractSigned: true, consentCurrent: true },
  { id: "IND-002", initials: "C.D.", kind: "individual", status: "active", nextSession: "2026-12-18", contractSigned: true, consentCurrent: false },
  { id: "CPL-003-A", initials: "E.F.", kind: "couple", status: "active", nextSession: "2026-12-16", contractSigned: true, consentCurrent: true },
  { id: "CPL-003-B", initials: "G.H.", kind: "couple", status: "active", nextSession: "2026-12-16", contractSigned: true, consentCurrent: true },
  { id: "IND-004", initials: "J.K.", kind: "individual", status: "paused", nextSession: null, contractSigned: true, consentCurrent: true },
  { id: "IND-005", initials: "L.M.", kind: "individual", status: "ending", nextSession: "2026-12-19", contractSigned: true, consentCurrent: true },
];

export const waitlist: WaitlistEntry[] = [
  { id: "IND-101", initials: "N.P.", waitingSince: "2026-11-02", preferredDays: ["Mon", "Wed"], modality: "Integrative", status: "contacted" },
  { id: "IND-102", initials: "Q.R.", waitingSince: "2026-11-20", preferredDays: ["Thu"], modality: "Integrative", status: "new" },
  { id: "CPL-103-A", initials: "S.T.", waitingSince: "2026-12-01", preferredDays: ["Tue", "Fri"], modality: "Couples", status: "new" },
  { id: "CPL-103-B", initials: "U.V.", waitingSince: "2026-12-01", preferredDays: ["Tue", "Fri"], modality: "Couples", status: "new" },
];

export const diary: DiarySlot[] = [
  { day: "Mon", time: "10:00", clientId: "IND-001", kind: "session" },
  { day: "Mon", time: "11:00", clientId: null, kind: "free" },
  { day: "Tue", time: "10:00", clientId: "CPL-003-A", kind: "session" },
  { day: "Tue", time: "14:00", clientId: null, kind: "supervision" },
  { day: "Wed", time: "10:00", clientId: "IND-002", kind: "session" },
  { day: "Wed", time: "15:00", clientId: null, kind: "free" },
  { day: "Thu", time: "09:00", clientId: null, kind: "admin" },
  { day: "Thu", time: "13:00", clientId: "IND-005", kind: "session" },
  { day: "Fri", time: "10:00", clientId: null, kind: "free" },
];

export const capacity: CapacitySummary = { weeklyTarget: 18, booked: 14, freeSlots: 4, cancellations: 1 };

export const invoices: Invoice[] = [
  { id: "INV-0041", clientId: "IND-001", issued: "2026-12-01", amountGbp: 240, status: "paid" },
  { id: "INV-0042", clientId: "IND-002", issued: "2026-12-01", amountGbp: 240, status: "overdue" },
  { id: "INV-0043", clientId: "CPL-003-A", issued: "2026-12-01", amountGbp: 360, status: "sent" },
  { id: "INV-0044", clientId: "IND-005", issued: "2026-12-08", amountGbp: 120, status: "draft" },
];

export const mtdQuarters: MtdQuarter[] = [
  { label: "Q3", period: "6 Jul to 5 Oct 2026", deadline: "2026-11-07", incomeGbp: 9120, expensesGbp: 1480, status: "submitted" },
  { label: "Q4", period: "6 Oct 2026 to 5 Jan 2027", deadline: "2027-02-07", incomeGbp: 7440, expensesGbp: 1210, status: "ready-to-review" },
  { label: "Q1", period: "6 Jan to 5 Apr 2027", deadline: "2027-05-07", incomeGbp: 0, expensesGbp: 0, status: "not-started" },
];

export const drift: DriftItem[] = [
  { id: "DR-1", body: "BACP", document: "Ethical Framework", changed: "2026-12-09", severity: "review", summary: "Wording changed in the section on record keeping. Review against your privacy notice." },
  { id: "DR-2", body: "NCPS", document: "Complaints procedure", changed: "2026-12-03", severity: "info", summary: "Contact details updated." },
  { id: "DR-3", body: "ICO", document: "Registration fee guidance", changed: "2026-11-28", severity: "action", summary: "Renewal wording changed. Check your renewal date." },
];

export const audits: AuditItem[] = [
  { id: "AU-1", area: "Consent and contracts", lastRun: "2026-12-10", result: "needs-attention", openItems: 1 },
  { id: "AU-2", area: "Record retention", lastRun: "2026-12-10", result: "clear", openItems: 0 },
  { id: "AU-3", area: "Insurance and registrations", lastRun: "2026-12-10", result: "clear", openItems: 0 },
];

export const diffs: DiffEntry[] = [
  { id: "DF-1", document: "BACP Ethical Framework", fetched: "2026-12-09", added: 6, removed: 3 },
  { id: "DF-2", document: "NCPS Complaints procedure", fetched: "2026-12-03", added: 1, removed: 1 },
];

export const frameworks: Framework[] = [
  { id: "FW-1", body: "BACP", title: "Ethical Framework for the Counselling Professions", kind: "ethical framework", sourceUrl: "https://www.bacp.co.uk", fetched: "2026-12-09", recheck: "2027-03-09" },
  { id: "FW-2", body: "NCPS", title: "Complaints and conduct procedures", kind: "complaints procedure", sourceUrl: "https://www.ncps.co.uk", fetched: "2026-12-03", recheck: "2027-03-03" },
  { id: "FW-3", body: "UKCP", title: "Code of Ethics and Professional Practice", kind: "conduct", sourceUrl: "https://www.psychotherapy.org.uk", fetched: null, recheck: null },
];

export const cpd: CpdEntry[] = [
  { id: "CP-1", date: "2026-11-14", kind: "CPD", title: "Working with endings (workshop)", hours: 6 },
  { id: "CP-2", date: "2026-11-26", kind: "supervision", title: "Monthly supervision", hours: 1.5 },
  { id: "CP-3", date: "2026-12-10", kind: "supervision", title: "Monthly supervision", hours: 1.5 },
];

export const integrations: Integration[] = [
  { id: "IN-1", name: "Google Calendar", purpose: "Diary, using client initials only.", status: "connected" },
  { id: "IN-2", name: "Stripe", purpose: "Payment status for invoices.", status: "available" },
  { id: "IN-3", name: "Xero", purpose: "Bookkeeping and reconciliation.", status: "practice-only" },
  { id: "IN-4", name: "HMRC MTD", purpose: "Quarterly updates, prepared for you to review and submit.", status: "practice-only" },
];

export const overview: OverviewStat[] = [
  { label: "Free slots this week", value: "4", note: "of 18 target" },
  { label: "On the waiting list", value: "4", note: "oldest since 2 Nov" },
  { label: "Unpaid invoices", value: "£600", note: "1 overdue" },
  { label: "Next MTD deadline", value: "7 Feb", note: "Q4 ready to review" },
];
