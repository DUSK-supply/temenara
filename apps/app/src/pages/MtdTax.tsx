import { api } from "../data/api";
import { useData } from "../data/useData";
import type { MtdQuarter } from "../data/types";
import { Async, Badge, PageHeader, PlanGate, Table } from "../components/ui";

const gbp = (n: number) => `£${n.toLocaleString("en-GB")}`;

export function MtdTax() {
  const state = useData(api.mtdQuarters);
  return (
    <>
      <PageHeader title="MTD and tax" intro="Figures are prepared for you to review and submit. This is not tax advice." />
      <PlanGate feature="mtd">
        <Async state={state}>
          {(rows) => (
            <Table<MtdQuarter & { id: string }>
              caption="Quarterly updates"
              rows={rows.map((r) => ({ ...r, id: r.label }))}
              columns={[
                { header: "Quarter", cell: (r) => <strong>{r.label}</strong> },
                { header: "Period", cell: (r) => r.period },
                { header: "Deadline", cell: (r) => r.deadline },
                { header: "Income", align: "right", cell: (r) => gbp(r.incomeGbp) },
                { header: "Expenses", align: "right", cell: (r) => gbp(r.expensesGbp) },
                { header: "Status", cell: (r) => <Badge tone={r.status === "submitted" ? "good" : r.status === "ready-to-review" ? "warn" : "neutral"}>{r.status}</Badge> },
              ]}
            />
          )}
        </Async>
      </PlanGate>
    </>
  );
}
