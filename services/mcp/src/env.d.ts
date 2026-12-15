import type { AuthorizationServerBinding } from "@cloudflare/workers-oauth-provider";

declare global {
  interface Env {
    /** "dev" for local header-based fake auth, "oauth" with the auth server, anything else denies. */
    AUTH_MODE?: string;
    MCP_SERVER_URL: string;
    AUTH_SERVER_URL: string;
    /** Service Binding to the OAuth authorization server (ticket B1). Absent until it exists. */
    AUTH_SERVER?: AuthorizationServerBinding<{ accountId: string; plan: string }>;
  }
}
