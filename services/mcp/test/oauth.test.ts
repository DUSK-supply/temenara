import { describe, expect, it } from "vitest";
import worker from "../src/index";

const baseEnv = {
  AUTH_MODE: "oauth",
  MCP_SERVER_URL: "http://localhost:8787/mcp",
  AUTH_SERVER_URL: "http://localhost:8788",
};

const fakeAuthServer = (props: unknown) => ({
  validateToken: async (resource: string, token: string) =>
    token === "good"
      ? { props, audience: resource, expiresAt: 4102444800, scope: ["mcp:read"], userId: "u1", clientId: "c1" }
      : null,
});

const call = (env: object, headers: Record<string, string>, method = "tools/list") =>
  worker.fetch(
    new Request("http://localhost:8787/mcp", {
      method: "POST",
      headers: { host: "localhost:8787", "content-type": "application/json", accept: "application/json, text/event-stream", ...headers },
      body: JSON.stringify({ jsonrpc: "2.0", id: 1, method, params: {} }),
    }),
    env as never,
    { waitUntil() {}, passThroughException() {}, props: {} } as never,
  );

const toolCount = async (res: Response) => {
  const text = await res.text();
  const line = text.split("\n").find((l) => l.startsWith("data:"));
  return JSON.parse(line ? line.slice(5) : text).result.tools.length as number;
};

describe("oauth mode", () => {
  it("serves public tools when no token is presented (guest)", async () => {
    const res = await call({ ...baseEnv, AUTH_SERVER: fakeAuthServer({}) }, {});
    expect(res.status).toBe(200);
    expect(await toolCount(res)).toBe(3);
  });

  it("rejects an invalid token with 401", async () => {
    const res = await call({ ...baseEnv, AUTH_SERVER: fakeAuthServer({}) }, { authorization: "Bearer bad" });
    expect(res.status).toBe(401);
  });

  it("lists tools for the plan carried in the token props", async () => {
    const env = { ...baseEnv, AUTH_SERVER: fakeAuthServer({ accountId: "acc_1", plan: "starter" }) };
    const res = await call(env, { authorization: "Bearer good" });
    expect(res.status).toBe(200);
    expect(await toolCount(res)).toBe(9);
  });

  it("denies a valid token whose props carry an unknown plan", async () => {
    const env = { ...baseEnv, AUTH_SERVER: fakeAuthServer({ accountId: "acc_1", plan: "wizard" }) };
    const res = await call(env, { authorization: "Bearer good" });
    expect(res.status).toBe(403);
  });
});
