export const dynamic = "force-static";

/** Liveness check. Returns no data about users, plans or configuration. */
export function GET(): Response {
  return Response.json({ ok: true }, { headers: { "Cache-Control": "no-store" } });
}
