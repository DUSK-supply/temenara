import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";

const root = resolve(import.meta.dirname, "..");
const pkg = JSON.parse(readFileSync(resolve(root, "package.json"), "utf8")) as {
  exports: Record<string, string>;
};

describe("@temenara/billing exports map", () => {
  it("declares the agreed subpaths", () => {
    expect(Object.keys(pkg.exports).sort()).toEqual(
      [".", "./config", "./entitlements", "./paddle", "./plans", "./webhook"].sort(),
    );
  });

  it.each(Object.entries(pkg.exports))("%s points at a file that exists", (_subpath, target) => {
    expect(existsSync(resolve(root, target))).toBe(true);
  });
});
