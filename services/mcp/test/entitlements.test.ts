import { describe, expect, it } from "vitest";
import { CAPABILITIES, can, capabilitiesFor, parsePlan, PLANS } from "../src/entitlements";

const publicCaps = ["mcp.plan.status", "mcp.directory.bodies", "mcp.directory.sources", "mcp.agent_brief.get"] as const;

describe("parsePlan", () => {
  it("accepts every known plan", () => {
    for (const p of PLANS) expect(parsePlan(p)).toBe(p);
  });
  it("rejects unknown, empty and non-string values", () => {
    for (const v of ["admin", "", "PRACTICE", "practice ", undefined, null, 3, {}]) {
      expect(parsePlan(v)).toBeNull();
    }
  });
});

describe("can", () => {
  it("guest gets only the public tools", () => {
    expect(capabilitiesFor("guest").sort()).toEqual([...publicCaps].sort());
  });

  it("starter cannot use any practice capability", () => {
    for (const [cap, def] of Object.entries(CAPABILITIES)) {
      expect(can("starter", cap), cap).toBe(def.tier !== "practice");
    }
  });

  it("every practice-tier plan with full rights gets every capability", () => {
    for (const plan of ["practice", "practice_trial", "practice_past_due"] as const) {
      for (const cap of Object.keys(CAPABILITIES)) expect(can(plan, cap), `${plan}:${cap}`).toBe(true);
    }
  });

  it("cancelled practice keeps starter rights plus read-only practice capabilities", () => {
    for (const [cap, def] of Object.entries(CAPABILITIES)) {
      const expected = def.tier !== "practice" || def.readOnly;
      expect(can("practice_cancelled", cap), cap).toBe(expected);
    }
    expect(can("practice_cancelled", "mcp.legal.fetch_run")).toBe(false);
  });

  it("denies everything for an unknown plan, including public tools", () => {
    for (const cap of Object.keys(CAPABILITIES)) expect(can("superuser", cap)).toBe(false);
    expect(capabilitiesFor("superuser")).toEqual([]);
  });

  it("denies an unknown capability for every plan", () => {
    for (const plan of PLANS) expect(can(plan, "mcp.nope.nothing")).toBe(false);
  });
});
