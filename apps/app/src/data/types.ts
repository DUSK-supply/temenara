// Typed domain model for the mock layer. Real storage, auth and encryption are designed elsewhere
// (docs/specs). Rule: IDs and initials only. No client names, clinical notes or health details.

export type Plan = "starter" | "practice";

export type ClientId = `IND-${string}` | `CPL-${string}`;

export interface Client {
  id: ClientId;
  initials: string;
  kind: "individual" | "couple";
  status: "active" | "paused" | "ending";
  nextSession: string | null; // ISO date
  contractSigned: boolean;
  consentCurrent: boolean;
}

export interface WaitlistEntry {
  id: ClientId;
  initials: string;
  waitingSince: string;
  preferredDays: string[];
  modality: string;
  status: "new" | "contacted" | "offered";
}

export interface DiarySlot {
  day: string;
  time: string;
  clientId: ClientId | null;
  kind: "session" | "admin" | "supervision" | "free";
}

export interface CapacitySummary {
  weeklyTarget: number;
  booked: number;
  freeSlots: number;
  cancellations: number;
}

export interface Invoice {
  id: string;
  clientId: ClientId;
  issued: string;
  amountGbp: number;
  status: "draft" | "sent" | "paid" | "overdue";
}

export interface MtdQuarter {
  label: string;
  period: string;
  deadline: string;
  incomeGbp: number;
  expensesGbp: number;
  status: "not-started" | "ready-to-review" | "submitted";
}

export interface DriftItem {
  id: string;
  body: string;
  document: string;
  changed: string;
  severity: "info" | "review" | "action";
  summary: string;
}

export interface AuditItem {
  id: string;
  area: string;
  lastRun: string;
  result: "clear" | "needs-attention";
  openItems: number;
}

export interface DiffEntry {
  id: string;
  document: string;
  fetched: string;
  added: number;
  removed: number;
}

export interface Framework {
  id: string;
  body: string;
  title: string;
  kind: "ethical framework" | "complaints procedure" | "conduct";
  sourceUrl: string;
  fetched: string | null;
  recheck: string | null;
}

export interface CpdEntry {
  id: string;
  date: string;
  kind: "CPD" | "supervision";
  title: string;
  hours: number;
}

export interface Integration {
  id: string;
  name: string;
  purpose: string;
  status: "connected" | "available" | "practice-only";
}

export interface PracticeProfile {
  practiceName: string;
  country: string;
  modality: string;
  bodies: string[];
  sessionFeeGbp: number;
  currency: "GBP";
  vatRegistered: boolean;
}

export interface OverviewStat {
  label: string;
  value: string;
  note: string;
}
