import { createContext, useContext, useMemo, useState, type ReactNode } from "react";
import type { Plan } from "./data/types";

// Mock entitlement flag. In production the plan comes from the signed-in account (see docs/specs).
export type Feature =
  | "mtd" | "compliance" | "frameworks" | "integrations-advanced" | "capacity-scanner";

const PRACTICE_ONLY: ReadonlySet<Feature> = new Set<Feature>([
  "mtd", "compliance", "frameworks", "integrations-advanced", "capacity-scanner",
]);

interface Ctx {
  plan: Plan;
  setPlan: (p: Plan) => void;
  can: (f: Feature) => boolean;
}

const EntitlementContext = createContext<Ctx | null>(null);

export function EntitlementProvider({ children }: { children: ReactNode }) {
  const [plan, setPlan] = useState<Plan>("starter");
  const value = useMemo<Ctx>(
    () => ({ plan, setPlan, can: (f) => plan === "practice" || !PRACTICE_ONLY.has(f) }),
    [plan],
  );
  return <EntitlementContext.Provider value={value}>{children}</EntitlementContext.Provider>;
}

export function useEntitlement(): Ctx {
  const ctx = useContext(EntitlementContext);
  if (!ctx) throw new Error("useEntitlement must be used inside EntitlementProvider");
  return ctx;
}
