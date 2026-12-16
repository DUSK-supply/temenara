import { describe, expect, it } from "vitest";
import { HINTS } from "../src/hints";
import { TOOLS } from "../src/tools";

describe("annotation hint map (source of truth for directory annotations)", () => {
  it("has an entry for every tool and no entry for a tool that does not exist", () => {
    expect(Object.keys(HINTS).sort()).toEqual(TOOLS.map((t) => t.name).sort());
  });

  it("every tool carries a title and exactly one of readOnly or destructive", () => {
    for (const t of TOOLS) {
      expect(t.title, t.name).toBeTruthy();
      const h = HINTS[t.name];
      if (!h) throw new Error(`no hints for ${t.name}`);
      expect(h.readOnlyHint !== h.destructiveHint, t.name).toBe(true);
      expect(t.annotations, t.name).toEqual(h);
    }
  });

  it("tool names are 64 characters or fewer", () => {
    for (const t of TOOLS) expect(t.name.length, t.name).toBeLessThanOrEqual(64);
  });
});
