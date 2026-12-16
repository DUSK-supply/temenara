import { bindings, defineConfig } from "cf/config";

// Secrets are set with `wrangler secret put` (see README). Client ID and redirect URI are not secret.
export default defineConfig({
  worker: {
    name: "temenara-site",
    compatibilityDate: "2026-12-01",
    compatibilityFlags: ["nodejs_compat"],
    env: {
      WORKOS_CLIENT_ID: bindings.secret(),
      WORKOS_API_KEY: bindings.secret(),
      WORKOS_REDIRECT_URI: bindings.secret(),
      WORKOS_COOKIE_PASSWORD: bindings.secret(),
    },
  },
});
