import { describe, expect, it } from "vitest";
import worker from "../src/index";
import { devAuthProvider, principalFromProps, selectAuthProvider } from "../src/auth";

const req = (headers: Record<string, string> = {}) =>
  new Request("http://localhost:8787/mcp", { headers });

describe("dev auth stub", () => {
  it("is refused unless AUTH_MODE is dev", async () => {
    const r = await devAuthProvider.authenticate(req({ "x-temenara-dev-plan": "practice" }), {
      AUTH_MODE: "oauth",
    } as never);
    expect(r.ok).toBe(false);
  });

  it("maps headers to a principal and defaults to guest", async () => {
    const env = { AUTH_MODE: "dev" } as never;
    const a = await devAuthProvider.authenticate(
      req({ "x-temenara-dev-plan": "starter", "x-temenara-dev-account": "acc_1" }),
      env,
    );
    expect(a).toEqual({ ok: true, principal: { accountId: "acc_1", plan: "starter" } });
    const b = await devAuthProvider.authenticate(req(), env);
    expect(b).toMatchObject({ ok: true, principal: { plan: "guest" } });
  });

  it("denies an unknown plan with 403", async () => {
    const r = await devAuthProvider.authenticate(req({ "x-temenara-dev-plan": "root" }), {
      AUTH_MODE: "dev",
    } as never);
    expect(r).toMatchObject({ ok: false, status: 403 });
  });
});

describe("fail closed", () => {
  it("selects a denying provider when AUTH_MODE is unset or unknown", async () => {
    for (const mode of [undefined, "", "none", "DEV"]) {
      const r = await selectAuthProvider({ AUTH_MODE: mode } as never).authenticate(req(), {} as never);
      expect(r).toMatchObject({ ok: false, status: 503 });
    }
  });

  it("the Worker refuses requests when auth is not configured", async () => {
    const res = await worker.fetch(
      new Request("http://localhost:8787/mcp", { method: "POST", body: "{}" }),
      {} as never,
      { waitUntil() {}, passThroughException() {} } as never,
    );
    expect(res.status).toBe(503);
  });
});

describe("principalFromProps (OAuth token props)", () => {
  it("accepts well-formed props", () => {
    expect(principalFromProps({ accountId: "acc_9", plan: "practice" })).toEqual({
      ok: true,
      principal: { accountId: "acc_9", plan: "practice" },
    });
  });

  it("rejects missing, malformed and unknown-plan props", () => {
    for (const p of [undefined, null, {}, { accountId: "a" }, { accountId: "", plan: "practice" }, { accountId: "a", plan: "wizard" }]) {
      expect(principalFromProps(p)).toMatchObject({ ok: false });
    }
  });
});
