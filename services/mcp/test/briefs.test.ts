import { createHash } from "node:crypto";
import { describe, expect, it } from "vitest";
import { AGENT_TIERS } from "../src/agents";
import { BRIEFS } from "../src/briefs.generated";

describe("served agent briefs", () => {
  it("has a brief for every tiered agent and no unowned brief", () => {
    expect(Object.keys(BRIEFS).sort()).toEqual(Object.keys(AGENT_TIERS).sort());
  });

  it("the guest agents are never served", () => {
    for (const id of ["send-gate-reviewer", "privacy-reviewer"]) expect(BRIEFS[id]).toBeUndefined();
  });

  it("digests match the text served", () => {
    for (const [id, b] of Object.entries(BRIEFS)) {
      expect(createHash("sha256").update(b.markdown, "utf8").digest("hex"), id).toBe(b.sha256);
    }
  });

  it("briefs hold no real client IDs", () => {
    for (const [id, b] of Object.entries(BRIEFS)) {
      expect(b.markdown, id).not.toMatch(/\b(IND-[1-9]\d{2}|CPL-[1-9]\d{2}-[AB])\b/);
    }
  });
});
