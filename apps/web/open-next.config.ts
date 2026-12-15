import { defineCloudflareConfig } from "@opennextjs/cloudflare";

// Defaults only. No incremental cache or tag cache yet: nothing is cached or revalidated in M1.
// M2 decides whether `dangerous.headersAndCookiesPriority` is needed once WorkOS cookies are in play.
export default defineCloudflareConfig();
