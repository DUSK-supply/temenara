import { defineConfig } from 'astro/config';

// Fully prerendered. Served by Cloudflare Workers Static Assets (see wrangler.jsonc).
export default defineConfig({
  site: 'https://temenara.dusk.solutions',
  output: 'static',
  trailingSlash: 'never',
  build: { format: 'file' },
});
