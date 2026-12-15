import { describe, expect, it } from "vitest";
import { asPlan, rpc } from "./helpers";

describe("resources", () => {
  it("guest can list and read the directory of professional bodies", async () => {
    const list = await rpc("resources/list", {}, asPlan("guest"));
    const uris = list.body.result.resources.map((r: { uri: string }) => r.uri);
    expect(uris).toContain("temenara://directory/bodies");
    const read = await rpc("resources/read", { uri: "temenara://directory/bodies" }, asPlan("guest"));
    const doc = JSON.parse(read.body.result.contents[0].text);
    expect(doc.bodies.length).toBeGreaterThan(0);
    for (const b of doc.bodies) expect(b.site_url).toMatch(/^https:\/\//);
  });

  it("guest can read one body's official sources, each with a check date", async () => {
    const read = await rpc("resources/read", { uri: "temenara://directory/bodies/bacp" }, asPlan("guest"));
    const doc = JSON.parse(read.body.result.contents[0].text);
    expect(doc.sources.length).toBeGreaterThan(0);
    for (const s of doc.sources) expect(s.checked).toMatch(/^\d{4}-\d{2}-\d{2}$/);
  });

  it("an unknown body is not found, not an empty success", async () => {
    const read = await rpc("resources/read", { uri: "temenara://directory/bodies/nope" }, asPlan("guest"));
    expect(read.body.error).toBeTruthy();
  });

  it("stored legal documents are not offered to guests but are to starter", async () => {
    const g = await rpc("resources/templates/list", {}, asPlan("guest"));
    const s = await rpc("resources/templates/list", {}, asPlan("starter"));
    const names = (r: typeof g) => (r.body.result.resourceTemplates ?? []).map((t: { uriTemplate: string }) => t.uriTemplate);
    expect(names(g).some((u: string) => u.includes("legal"))).toBe(false);
    expect(names(s).some((u: string) => u.includes("legal"))).toBe(true);
  });
});
