import { env } from "cloudflare:workers";
import worker from "../src/index";

const ctx = { waitUntil() {}, passThroughException() {} } as unknown as ExecutionContext;

export type Headers_ = Record<string, string>;

export async function rpc(method: string, params: unknown, headers: Headers_ = {}, id = 1) {
  const res = await worker.fetch(
    new Request("http://localhost:8787/mcp", {
      method: "POST",
      headers: {
        host: "localhost:8787",
        "content-type": "application/json",
        accept: "application/json, text/event-stream",
        ...headers,
      },
      body: JSON.stringify({ jsonrpc: "2.0", id, method, params }),
    }),
    env as Env,
    ctx,
  );
  const text = await res.text();
  // The handler answers as JSON or as one SSE event; accept both.
  const dataLine = text.split("\n").find((l: string) => l.startsWith("data:"));
  const body = dataLine ? JSON.parse(dataLine.slice(5)) : text ? JSON.parse(text) : null;
  return { status: res.status, body };
}

export const asPlan = (plan: string): Headers_ => ({
  "x-temenara-dev-plan": plan,
  "x-temenara-dev-account": "acc_test_001",
});

export async function listToolNames(plan: string): Promise<string[]> {
  const { body } = await rpc("tools/list", {}, asPlan(plan));
  return (body.result.tools as { name: string }[]).map((t) => t.name).sort();
}

export async function callTool(plan: string, name: string, args: unknown) {
  return rpc("tools/call", { name, arguments: args }, asPlan(plan));
}
