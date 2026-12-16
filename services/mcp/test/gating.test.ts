import { describe, expect, it } from "vitest";
import { CAPABILITIES, can, PLANS } from "../src/entitlements";
import { TOOLS } from "../src/tools";
import { asPlan, callTool, listToolNames, rpc } from "./helpers";

const expectedFor = (plan: string) =>
  TOOLS.filter((t) => can(plan, t.capability))
    .map((t) => t.name)
    .sort();

describe("tool listing is gated by plan, generated from the matrix", () => {
  for (const plan of PLANS) {
    it(`lists exactly the permitted tools for ${plan}`, async () => {
      expect(await listToolNames(plan)).toEqual(expectedFor(plan));
    });
  }

  it("guest sees only the public tools", async () => {
    expect(await listToolNames("guest")).toEqual([
      "temenara_agent_brief",
      "temenara_directory_bodies",
      "temenara_directory_sources",
      "temenara_plan_status",
    ]);
  });

  it("starter cannot list any practice tool", async () => {
    const names = await listToolNames("starter");
    const practice = TOOLS.filter((t) => CAPABILITIES[t.capability].tier === "practice");
    expect(practice.length).toBeGreaterThan(10);
    for (const t of practice) expect(names).not.toContain(t.name);
  });

  it("no token at all behaves as guest", async () => {
    const { body } = await rpc("tools/list", {});
    expect(body.result.tools.length).toBe(4);
  });
});

describe("tool calls are gated by plan", () => {
  it("starter calling a practice tool gets no result", async () => {
    const { body } = await callTool("starter", "temenara_mtd_calendar", {});
    expect(body.error ?? body.result?.isError).toBeTruthy();
    expect(JSON.stringify(body)).not.toContain("quarter_start");
  });

  it("guest calling a starter tool gets no result", async () => {
    const { body } = await callTool("guest", "temenara_reference_get", { key: "uk-tax-dates" });
    expect(body.error ?? body.result?.isError).toBeTruthy();
  });

  it("practice can call a practice tool", async () => {
    const { body } = await callTool("practice", "temenara_mtd_calendar", {});
    expect(body.result.isError).toBeFalsy();
    expect(body.result.structuredContent.mock).toBe(true);
  });

  it("an unknown plan is denied entirely, even the public tools", async () => {
    const list = await rpc("tools/list", {}, asPlan("superuser"));
    expect(list.status).toBe(403);
    const call = await callTool("superuser", "temenara_plan_status", {});
    expect(call.status).toBe(403);
  });
});

describe("input validation", () => {
  it("rejects unknown fields", async () => {
    const { body } = await callTool("practice", "temenara_mtd_calendar", { surprise: 1 });
    expect(body.error ?? body.result?.isError).toBeTruthy();
  });

  it("rejects fields that look like client data", async () => {
    const { body } = await callTool("practice", "temenara_waitlist_score", {
      slot: { weekday: 2, start: "10:00", minutes: 50 },
      client_ids: ["IND-001"],
      client_name: "Someone",
    });
    expect(body.error ?? body.result?.isError).toBeTruthy();
  });

  it("rejects malformed client IDs", async () => {
    const { body } = await callTool("practice", "temenara_waitlist_score", {
      slot: { weekday: 2, start: "10:00", minutes: 50 },
      client_ids: ["Jane Doe"],
    });
    expect(body.error ?? body.result?.isError).toBeTruthy();
  });

  it("requires an idempotency key on write tools", async () => {
    const { body } = await callTool("practice", "temenara_legal_fetch_run", { bodies: ["bacp"] });
    expect(body.error ?? body.result?.isError).toBeTruthy();
  });

  it("accepts a valid write call and echoes the idempotency key", async () => {
    const { body } = await callTool("practice", "temenara_legal_fetch_run", {
      bodies: ["bacp"],
      idempotency_key: "key-0001",
    });
    expect(body.result.isError).toBeFalsy();
    expect(body.result.structuredContent.idempotency_key).toBe("key-0001");
  });

});

describe("agent briefs by tier", () => {
  it("is listed for guests and returns plan_required for a core brief", async () => {
    expect(await listToolNames("guest")).toContain("temenara_agent_brief");
    const { body } = await callTool("guest", "temenara_agent_brief", { agent_id: "weekly-brief-writer" });
    expect(body.result.isError).toBe(true);
    expect(body.result.structuredContent.error.code).toBe("plan_required");
    expect(JSON.stringify(body)).not.toContain("Monday");
  });

  it("starter reads a core brief but not a practice brief", async () => {
    const core = await callTool("starter", "temenara_agent_brief", { agent_id: "weekly-brief-writer" });
    expect(core.body.result.isError).toBeFalsy();
    expect(core.body.result.structuredContent.markdown).toContain("weekly-brief-writer");
    const paid = await callTool("starter", "temenara_agent_brief", { agent_id: "books-reconciler" });
    expect(paid.body.result.structuredContent.error.code).toBe("plan_required");
    expect(JSON.stringify(paid.body)).not.toContain("reconcil");
  });

  it("practice reads a practice brief; guest agents are not served", async () => {
    const paid = await callTool("practice", "temenara_agent_brief", { agent_id: "books-reconciler" });
    expect(paid.body.result.isError).toBeFalsy();
    const guest = await callTool("practice", "temenara_agent_brief", { agent_id: "send-gate-reviewer" });
    expect(guest.body.result.structuredContent.error.code).toBe("not_found");
  });
});
