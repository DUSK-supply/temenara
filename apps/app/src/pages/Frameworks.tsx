import { api } from "../data/api";
import { useData } from "../data/useData";
import type { Framework } from "../data/types";
import { Async, Badge, PageHeader, PlanGate, Table } from "../components/ui";

export function Frameworks() {
  const state = useData(api.frameworks);
  return (
    <>
      <PageHeader title="Frameworks" intro="Ethical frameworks, conduct and complaints procedures from your accrediting bodies, each with its source and date fetched." />
      <PlanGate feature="frameworks">
        <Async state={state} empty={(d) => d.length === 0}>
          {(rows) => (
            <Table<Framework>
              caption="Frameworks and procedures"
              rows={rows}
              columns={[
                { header: "Body", cell: (r) => <strong>{r.body}</strong> },
                { header: "Document", cell: (r) => r.title },
                { header: "Type", cell: (r) => r.kind },
                { header: "Source", cell: (r) => <a href={r.sourceUrl} rel="noreferrer noopener" target="_blank">Official site</a> },
                { header: "Fetched", cell: (r) => r.fetched ?? <Badge tone="warn">Not retrieved, fetch manually</Badge> },
                { header: "Re-check", cell: (r) => r.recheck ?? "None" },
              ]}
            />
          )}
        </Async>
      </PlanGate>
    </>
  );
}
