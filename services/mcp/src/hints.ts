/**
 * Source-controlled annotation map: the one place a tool's directory hints are decided
 * (docs/specs/plugin-completion.md R23). tools.ts reads it; test/hints.test.ts fails on a tool with
 * no entry, an entry with no tool, or a read tool that is not read-only.
 * Read and write tools are separate tools. A tool that changes state is destructiveHint: true.
 */
export interface Hints {
  readOnlyHint: boolean;
  destructiveHint: boolean;
  idempotentHint: boolean;
  openWorldHint: boolean;
}

const READ: Hints = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false };
const WRITE: Hints = { readOnlyHint: false, destructiveHint: true, idempotentHint: true, openWorldHint: false };

export const HINTS: Record<string, Hints> = {
  temenara_plan_status: READ,
  temenara_directory_bodies: READ,
  temenara_directory_sources: READ,
  temenara_agent_brief: READ,
  temenara_reference_get: READ,
  temenara_legal_doc_get: READ,
  temenara_legal_fetch_run: { ...WRITE, openWorldHint: true },
  temenara_legal_doc_search: READ,
  temenara_legal_diff: READ,
  temenara_policy_drift_check: READ,
  temenara_compliance_audit_run: READ,
  temenara_mtd_calendar: READ,
  temenara_mtd_check: READ,
  temenara_year_end_pack_build: READ,
  temenara_reconcile_match: READ,
  temenara_cpd_ledger_report: READ,
  temenara_waitlist_score: READ,
  temenara_capacity_scan: READ,
  temenara_renewals_scan: READ,
  temenara_dashboard_manifest: READ,
  temenara_app_link: READ,
};
