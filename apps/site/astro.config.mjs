import cloudflare from '@astrojs/cloudflare';
import authkit from '@workos/authkit-astro';
import { defineConfig } from 'astro/config';

// Pages are prerendered; only /account and the auth routes run on the Worker.
export default defineConfig({
  site: 'https://temenara-site.cool-voice-5c22.workers.dev',
  output: 'static',
  adapter: cloudflare(),
  trailingSlash: 'never',
  build: { format: 'file' },
  integrations: [authkit({ callbackPath: '/auth/callback', protectedRoutes: ['/account'], afterSignOutUrl: '/signed-out', hydrateClient: false })],
});
