import type { ReactNode } from "react";
import { Link } from "react-router-dom";
import type { DataState } from "../data/useData";
import { useEntitlement, type Feature } from "../entitlement";

export function PageHeader({ title, intro, action }: { title: string; intro?: string; action?: ReactNode }) {
  return (
    <header className="page-header">
      <div>
        <h1>{title}</h1>
        {intro && <p className="muted">{intro}</p>}
      </div>
      {action}
    </header>
  );
}

export function Card({ title, children, note }: { title?: string; children: ReactNode; note?: string }) {
  return (
    <section className="card">
      {title && <h2>{title}</h2>}
      {children}
      {note && <p className="muted small">{note}</p>}
    </section>
  );
}

export function Stat({ label, value, note }: { label: string; value: string; note: string }) {
  return (
    <div className="stat">
      <span className="muted small">{label}</span>
      <strong>{value}</strong>
      <span className="muted small">{note}</span>
    </div>
  );
}

type Tone = "neutral" | "good" | "warn" | "alert";
export function Badge({ tone = "neutral", children }: { tone?: Tone; children: ReactNode }) {
  return <span className={`badge badge-${tone}`}>{children}</span>;
}

export interface Column<T> {
  header: string;
  cell: (row: T) => ReactNode;
  align?: "right";
}

export function Table<T extends { id: string }>({ rows, columns, caption }: { rows: T[]; columns: Column<T>[]; caption: string }) {
  return (
    // biome-ignore lint/a11y/noNoninteractiveTabindex: scrollable region must be keyboard focusable (WCAG 2.1.1)
    <section className="table-wrap" tabIndex={0} aria-label={caption}>
      <table>
        <caption className="sr-only">{caption}</caption>
        <thead>
          <tr>
            {columns.map((c) => (
              <th key={c.header} scope="col" className={c.align === "right" ? "num" : undefined}>{c.header}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((r) => (
            <tr key={r.id}>
              {columns.map((c) => (
                <td key={c.header} data-label={c.header} className={c.align === "right" ? "num" : undefined}>{c.cell(r)}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

export function Async<T>({ state, empty, children }: { state: DataState<T>; empty?: (d: T) => boolean; children: (d: T) => ReactNode }) {
  if (state.status === "loading") return <div className="skeleton" aria-busy="true"><span className="sr-only">Loading</span></div>;
  if (state.status === "error") return <p role="alert" className="notice">{state.message}</p>;
  if (empty?.(state.data)) return <p className="muted">Nothing here yet.</p>;
  return <>{children(state.data)}</>;
}

const FEATURE_COPY: Record<Feature, string> = {
  mtd: "MTD and tax quarters",
  compliance: "Policy drift, audits and diffs",
  frameworks: "Accrediting bodies' frameworks",
  "integrations-advanced": "Accounting and HMRC connections",
  "capacity-scanner": "Capacity scanner",
};

export function PlanGate({ feature, children }: { feature: Feature; children: ReactNode }) {
  const { can } = useEntitlement();
  if (can(feature)) return <>{children}</>;
  return (
    <section className="gate" aria-label="Practice plan feature">
      <h2>{FEATURE_COPY[feature]} is part of the Practice plan</h2>
      <p className="muted">The Starter plan covers the everyday basics. Practice adds tax preparation, compliance watching and your professional bodies' documents.</p>
      <Link className="button" to="/settings">See plans</Link>
    </section>
  );
}
