/**
 * Which plan owns each served agent brief (docs/specs/product-ladder.md section 3).
 * The two guest agents (send-gate-reviewer, privacy-reviewer) carry their full text in the plugin
 * and are never served. Agents cannot be delivered over MCP, so a plugin shell calls
 * `temenara_agent_brief` and follows the brief it returns.
 */
export type AgentTier = "starter" | "practice";

export const AGENT_TIERS: Record<string, AgentTier> = {
  "setup-researcher": "starter",
  "weekly-brief-writer": "starter",
  "notion-librarian": "starter",
  "books-reconciler": "practice",
  "capacity-scanner": "practice",
  "compliance-auditor": "practice",
  "consistency-checker": "practice",
  "contacts-auditor": "practice",
  "design-agent": "practice",
  "month-end-preparer": "practice",
  "policy-drift-watcher": "practice",
  "renewals-watcher": "practice",
  "waitlist-matcher": "practice",
  "website-checker": "practice",
};
