/**
 * Plan entitlement model for the MCP server.
 *
 * Local stand-in for `packages/entitlements` (ticket M2), which does not exist yet.
 * Same shape as docs/specs/api-and-data.md section 3 so the swap is an import change:
 * plan -> capability matrix, `can(plan, capability)`. `effectivePlan()` (subscription state to
 * plan) belongs to M2 and is not built here; this server receives an already-resolved plan.
 */

export const PLANS = [
  "guest",
  "starter",
  "practice_trial",
  "practice",
  "practice_past_due",
  "practice_cancelled",
] as const;
export type Plan = (typeof PLANS)[number];

export type Tier = "guest" | "starter" | "practice";
const TIER_RANK: Record<Tier, number> = { guest: 0, starter: 1, practice: 2 };

/** One capability per tool. `readOnly` marks capabilities a cancelled practice may still use. */
export const CAPABILITIES = {
  "mcp.plan.status": { tier: "guest", readOnly: true },
  "mcp.directory.bodies": { tier: "guest", readOnly: true },
  "mcp.directory.sources": { tier: "guest", readOnly: true },
  "mcp.reference.get": { tier: "starter", readOnly: true },
  "mcp.profile.get": { tier: "starter", readOnly: true },
  "mcp.profile.put": { tier: "starter", readOnly: false },
  "mcp.reminders.set": { tier: "starter", readOnly: false },
  "mcp.reminders.list": { tier: "starter", readOnly: true },
  "mcp.legal.doc_get": { tier: "starter", readOnly: true },
  "mcp.legal.fetch_run": { tier: "practice", readOnly: false },
  "mcp.legal.doc_search": { tier: "practice", readOnly: true },
  "mcp.legal.diff": { tier: "practice", readOnly: true },
  "mcp.policy.drift_check": { tier: "practice", readOnly: true },
  "mcp.compliance.audit_run": { tier: "practice", readOnly: true },
  "mcp.mtd.calendar": { tier: "practice", readOnly: true },
  "mcp.mtd.check": { tier: "practice", readOnly: true },
  "mcp.year_end.pack_build": { tier: "practice", readOnly: true },
  "mcp.reconcile.match": { tier: "practice", readOnly: true },
  "mcp.cpd.ledger_add": { tier: "practice", readOnly: false },
  "mcp.cpd.ledger_report": { tier: "practice", readOnly: true },
  "mcp.waitlist.score": { tier: "practice", readOnly: true },
  "mcp.capacity.scan": { tier: "practice", readOnly: true },
  "mcp.renewals.scan": { tier: "practice", readOnly: true },
  "mcp.dashboard.manifest": { tier: "practice", readOnly: true },
  "mcp.invoice.status_list": { tier: "practice", readOnly: true },
  "mcp.app.link": { tier: "practice", readOnly: true },
} as const satisfies Record<string, { tier: Tier; readOnly: boolean }>;

export type Capability = keyof typeof CAPABILITIES;

/** Narrow an untrusted value (token props, header) to a known plan. Anything else is null. */
export function parsePlan(value: unknown): Plan | null {
  return typeof value === "string" && (PLANS as readonly string[]).includes(value)
    ? (value as Plan)
    : null;
}

function tierOf(plan: Plan): Tier {
  if (plan === "guest") return "guest";
  if (plan === "starter" || plan === "practice_cancelled") return "starter";
  return "practice";
}

/**
 * True when the plan may list and call the capability. Unknown plans and unknown capabilities
 * are denied, so a bad token prop can never widen access.
 */
export function can(plan: string, capability: string): boolean {
  const parsed = parsePlan(plan);
  if (parsed === null || !Object.hasOwn(CAPABILITIES, capability)) return false;
  const def = CAPABILITIES[capability as Capability];
  if (TIER_RANK[tierOf(parsed)] >= TIER_RANK[def.tier]) return true;
  // Cancelled practices keep read-only access to their own data for the grace window.
  return parsed === "practice_cancelled" && def.readOnly;
}

export function capabilitiesFor(plan: string): Capability[] {
  return (Object.keys(CAPABILITIES) as Capability[]).filter((cap) => can(plan, cap));
}
