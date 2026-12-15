import { OAuthResourceServer } from "@cloudflare/workers-oauth-provider";
import { createMcpHandler } from "agents/mcp/server";
import { GUEST, type Principal, principalFromProps, selectAuthProvider } from "./auth";
import { createTemenaraServer } from "./server";

const problem = (status: number, code: string, message: string) =>
  new Response(JSON.stringify({ error: { code, message } }), {
    status,
    headers: { "content-type": "application/json" },
  });

/** Serve the MCP endpoint for an already-authenticated principal. A fresh server per request. */
function serve(principal: Principal, request: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
  const handler = createMcpHandler(() => createTemenaraServer(principal), { route: "/mcp" });
  return handler(request, env, ctx);
}

let resourceServer: OAuthResourceServer<Env, { accountId: string; plan: string }> | undefined;

function oauthResourceServer(env: Env) {
  resourceServer ??= new OAuthResourceServer<Env, { accountId: string; plan: string }>({
    resourceMetadata: { resource: env.MCP_SERVER_URL, authorization_servers: [env.AUTH_SERVER_URL] },
    requiredScopes: ["mcp:read"],
    validateToken: (e) => {
      if (!e.AUTH_SERVER) throw new Error("AUTH_SERVER binding is missing");
      return e.AUTH_SERVER.validateToken.bind(e.AUTH_SERVER);
    },
    handler: {
      fetch(request, e, ctx) {
        const auth = principalFromProps(ctx.props);
        if (!auth.ok) return problem(auth.status, auth.code, auth.message);
        return serve(auth.principal, request, e, ctx);
      },
    },
  });
  return resourceServer;
}

export default {
  async fetch(request, env, ctx): Promise<Response> {
    if (env.AUTH_MODE === "oauth") {
      // No token means guest (public tools only). A presented token must be valid, or 401.
      if (!request.headers.has("authorization")) return serve(GUEST, request, env, ctx);
      return oauthResourceServer(env).fetch(request, env, ctx);
    }
    const auth = await selectAuthProvider(env).authenticate(request, env);
    if (!auth.ok) return problem(auth.status, auth.code, auth.message);
    return serve(auth.principal, request, env, ctx);
  },
} satisfies ExportedHandler<Env>;
