import { describe, expect, it } from "vitest";
import { toJSONSchema } from "zod";
import { CAPABILITIES, type Plan } from "../src/entitlements";
import { FORBIDDEN_FIELD_NAMES, findForbiddenKeys } from "../src/privacy";
import { runTool, TOOLS } from "../src/tools";

const principal = (plan: Plan) => ({ accountId: "acc_test_001", plan });

describe("catalogue contract", () => {
  it("has a tool for every capability and no extras", () => {
    expect(TOOLS.map((t) => t.capability).sort()).toEqual(Object.keys(CAPABILITIES).sort());
  });

  it("uses temenara_<area>_<verb> names under 64 characters", () => {
    for (const t of TOOLS) {
      expect(t.name, t.name).toMatch(/^temenara_[a-z0-9]+(_[a-z0-9]+)+$/);
      expect(t.name.length).toBeLessThan(64);
    }
  });

  it("describes what the tool does, never instructs Claude, and says what it does not do", () => {
    for (const t of TOOLS) {
      expect(t.description, t.name).not.toMatch(/^Use (when|this)/i);
      expect(t.description, t.name).not.toMatch(/\b(you must|always call|call this|ignore previous|then call)\b/i);
      expect(t.description, t.name).toMatch(/Does not /);
      expect(t.title.length, t.name).toBeGreaterThan(0);
    }
  });

  it("reads are readOnly; state-changing tools are destructive and need an idempotency key", () => {
    for (const t of TOOLS) {
      const props = (toJSONSchema(t.input) as { properties?: Record<string, unknown> }).properties ?? {};
      if (CAPABILITIES[t.capability].readOnly) {
        expect(t.annotations.readOnlyHint, t.name).toBe(true);
        expect(t.annotations.destructiveHint, t.name).toBe(false);
      } else {
        expect(t.annotations.readOnlyHint, t.name).toBe(false);
        expect(t.annotations.destructiveHint, t.name).toBe(true);
        expect(Object.keys(props), t.name).toContain("idempotency_key");
      }
    }
  });
});

describe("privacy contract", () => {
  it("no input schema declares a client-data field name, at any depth", () => {
    for (const t of TOOLS) {
      expect(findForbiddenKeys(toJSONSchema(t.input)), t.name).toEqual([]);
    }
  });

  it("every input schema rejects unknown fields", () => {
    for (const t of TOOLS) {
      const schema = toJSONSchema(t.input) as { additionalProperties?: unknown };
      expect(schema.additionalProperties, t.name).toBe(false);
    }
  });

  it("no mock output contains a forbidden field name", async () => {
    for (const t of TOOLS) {
      const result = await runTool(t, principal("practice"), t.sample);
      expect(result.isError, t.name).toBeFalsy();
      expect(findForbiddenKeys(result.structuredContent), t.name).toEqual([]);
    }
  });

  it("the forbidden list covers the obvious names", () => {
    for (const k of ["name", "email", "phone", "notes", "diagnosis"]) {
      expect(FORBIDDEN_FIELD_NAMES).toContain(k);
    }
  });
});

describe("defence in depth: runTool re-checks entitlement on every call", () => {
  it("returns plan_required when the plan lacks the capability, without running the tool", async () => {
    const practiceTool = TOOLS.find((t) => t.name === "temenara_mtd_calendar");
    if (!practiceTool) throw new Error("tool missing");
    const result = await runTool(practiceTool, principal("starter"), {});
    expect(result.isError).toBe(true);
    expect(result.structuredContent).toMatchObject({ error: { code: "plan_required" } });
  });

  it("returns invalid_input for bad arguments", async () => {
    const t = TOOLS.find((x) => x.name === "temenara_mtd_calendar");
    if (!t) throw new Error("tool missing");
    const result = await runTool(t, principal("practice"), { extra: true });
    expect(result.structuredContent).toMatchObject({ error: { code: "invalid_input" } });
  });
});
