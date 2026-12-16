import { cloudflareTest } from "@cloudflare/vitest-plugin";
import { defineConfig } from "vitest/config";

export default defineConfig({
  plugins: [
    cloudflareTest({
      wrangler: { configPath: "./wrangler.jsonc" },
      miniflare: {
        compatibilityDate: "2026-08-22", // newest date the bundled workerd supports; deploy uses wrangler.jsonc
        bindings: { AUTH_MODE: "dev" },
      },
    }),
  ],
  test: {
    include: ["test/**/*.test.ts"],
  },
});
