/**
 * Pluggable authentication. The tool layer only ever sees a `Principal` (account ID and plan).
 * How the principal is established is swapped here:
 *   - "dev"   : header-based stub for local work. Refused unless AUTH_MODE is exactly "dev".
 *   - "oauth" : bearer token validated by the auth server (ticket B1); see src/index.ts.
 *   - unset   : deny everything (fail closed).
 */
import { type Plan, parsePlan } from "./entitlements";

export interface Principal {
  accountId: string;
  plan: Plan;
}

export type AuthResult =
  | { ok: true; principal: Principal }
  | { ok: false; status: 401 | 403 | 503; code: string; message: string };

export interface AuthEnv {
  AUTH_MODE?: string;
}

export interface AuthProvider {
  authenticate(request: Request, env: AuthEnv): Promise<AuthResult>;
}

export const GUEST: Principal = { accountId: "guest", plan: "guest" };

const deny = (status: 401 | 403 | 503, code: string, message: string): AuthResult => ({ ok: false, status, code, message });

/** Validate token props (as stored by the auth server's completeAuthorization). Unknown plan is denied. */
export function principalFromProps(props: unknown): AuthResult {
  if (props === null || typeof props !== "object") return deny(403, "invalid_props", "Token carries no account.");
  const { accountId, plan } = props as { accountId?: unknown; plan?: unknown };
  if (typeof accountId !== "string" || accountId.length === 0 || accountId.length > 100) {
    return deny(403, "invalid_props", "Token carries no account.");
  }
  const parsed = parsePlan(plan);
  if (parsed === null) return deny(403, "unknown_plan", "Token carries an unknown plan.");
  return { ok: true, principal: { accountId, plan: parsed } };
}

/** Dev stub. Headers: x-temenara-dev-plan, x-temenara-dev-account. No plan header means guest. */
export const devAuthProvider: AuthProvider = {
  async authenticate(request, env) {
    if (env.AUTH_MODE !== "dev") return deny(503, "dev_auth_disabled", "Dev auth is not enabled.");
    const plan = request.headers.get("x-temenara-dev-plan");
    if (plan === null) return { ok: true, principal: GUEST };
    return principalFromProps({ accountId: request.headers.get("x-temenara-dev-account") ?? "acc_dev", plan });
  },
};

export const denyAllProvider: AuthProvider = {
  async authenticate() {
    return deny(503, "auth_not_configured", "Authentication is not configured.");
  },
};

/** "oauth" is handled in index.ts because the resource server wraps the whole handler. */
export function selectAuthProvider(env: AuthEnv): AuthProvider {
  return env.AUTH_MODE === "dev" ? devAuthProvider : denyAllProvider;
}
