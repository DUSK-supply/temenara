import { api } from "../data/api";
import { useData } from "../data/useData";
import type { AuditItem, DiffEntry, DriftItem } from "../data/types";
import { Async, Badge, Card, PageHeader, PlanGate, Table } from "../components/ui";

export function Compliance() {
  const drift = useData(api.drift);
  const audits = useData(api.audits);
  const diffs = useData(api.diffs);
  return (
    <>
      <PageHeader title="Compliance" intro="Changes to the documents you rely on, and checks on your own records. Prompts for your judgement, not legal advice." />
      <PlanGate feature="compliance">
        <Card title="Policy drift">
          <Async state={drift}>
            {(rows) => (
              <Table<DriftItem>
                caption="Policy drift"
                rows={rows}
                columns={[
                  { header: "Body", cell: (r) => <strong>{r.body}</strong> },
                  { header: "Document", cell: (r) => r.document },
                  { header: "Changed", cell: (r) => r.changed },
                  { header: "Level", cell: (r) => <Badge tone={r.severity === "action" ? "alert" : r.severity === "review" ? "warn" : "neutral"}>{r.severity}</Badge> },
                  { header: "What changed", cell: (r) => r.summary },
                ]}
              />
            )}
          </Async>
        </Card>
        <Card title="Audits">
          <Async state={audits}>
            {(rows) => (
              <Table<AuditItem>
                caption="Audits"
                rows={rows}
                columns={[
                  { header: "Area", cell: (r) => r.area },
                  { header: "Last run", cell: (r) => r.lastRun },
                  { header: "Result", cell: (r) => <Badge tone={r.result === "clear" ? "good" : "warn"}>{r.result}</Badge> },
                  { header: "Open items", align: "right", cell: (r) => r.openItems },
                ]}
              />
            )}
          </Async>
        </Card>
        <Card title="Recent diffs">
          <Async state={diffs}>
            {(rows) => (
              <Table<DiffEntry>
                caption="Document diffs"
                rows={rows}
                columns={[
                  { header: "Document", cell: (r) => r.document },
                  { header: "Fetched", cell: (r) => r.fetched },
                  { header: "Added lines", align: "right", cell: (r) => `+${r.added}` },
                  { header: "Removed lines", align: "right", cell: (r) => `-${r.removed}` },
                ]}
              />
            )}
          </Async>
        </Card>
      </PlanGate>
    </>
  );
}
