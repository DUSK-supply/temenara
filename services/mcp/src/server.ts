import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import type { Principal } from "./auth";
import { can } from "./entitlements";
import { BODIES, findBody } from "./registry";
import { runTool, TOOLS } from "./tools";

const json = (uri: URL, data: unknown) => ({
  contents: [{ uri: uri.href, mimeType: "application/json", text: JSON.stringify(data) }],
});

/**
 * One server per request, built for one principal. Tools and resources the plan cannot use are
 * never registered, so they do not appear in listings. Calls re-check entitlement anyway (runTool).
 */
export function createTemenaraServer(principal: Principal): McpServer {
  const server = new McpServer({ name: "temenara-mcp", version: "0.0.1" });

  for (const def of TOOLS) {
    if (!can(principal.plan, def.capability)) continue;
    server.registerTool(
      def.name,
      {
        title: def.title,
        description: def.description,
        inputSchema: def.input,
        outputSchema: def.output,
        annotations: def.annotations,
      },
      async (args) => runTool(def, principal, args),
    );
  }

  // Resources: the official-URL registry for professional bodies (guest and above).
  if (can(principal.plan, "mcp.directory.bodies")) {
    server.registerResource(
      "directory-bodies",
      "temenara://directory/bodies",
      { title: "Professional bodies", description: "Professional bodies by country with official site URLs.", mimeType: "application/json" },
      async (uri) =>
        json(uri, { mock: true, bodies: BODIES.map(({ sources: _s, ...b }) => b) }),
    );
  }

  if (can(principal.plan, "mcp.directory.sources")) {
    server.registerResource(
      "directory-body",
      new ResourceTemplate("temenara://directory/bodies/{body}", {
        list: async () => ({
          resources: BODIES.map((b) => ({ uri: `temenara://directory/bodies/${b.id}`, name: b.short_name })),
        }),
      }),
      { title: "Official sources for a body", description: "Official ethics, conduct and complaints URLs with check dates.", mimeType: "application/json" },
      async (uri, vars) => {
        const body = findBody(String(vars.body));
        if (!body) throw new Error(`Unknown body: ${String(vars.body)}`);
        return json(uri, { mock: true, body: body.id, sources: body.sources });
      },
    );
  }

  // Stored legal documents: Starter and above. Stub only; B5 stores real copies in R2.
  if (can(principal.plan, "mcp.legal.doc_get")) {
    server.registerResource(
      "legal-document",
      new ResourceTemplate("temenara://legal/{body}/{doc}", { list: undefined }),
      { title: "Stored legal document", description: "A stored Markdown copy of one official document, with source and dates.", mimeType: "application/json" },
      async (uri, vars) => {
        if (!findBody(String(vars.body))) throw new Error(`Unknown body: ${String(vars.body)}`);
        return json(uri, { mock: true, status: "not_retrieved", message: "Not retrieved, fetch manually." });
      },
    );
  }

  return server;
}
