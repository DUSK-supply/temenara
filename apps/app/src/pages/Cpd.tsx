import { api } from "../data/api";
import { useData } from "../data/useData";
import type { CpdEntry } from "../data/types";
import { Async, Badge, PageHeader, Table } from "../components/ui";

export function Cpd() {
  const state = useData(api.cpd);
  return (
    <>
      <PageHeader title="CPD and supervision" intro="A running log for your accrediting body's requirements." />
      <Async state={state} empty={(d) => d.length === 0}>
        {(rows) => (
          <Table<CpdEntry>
            caption="CPD and supervision log"
            rows={rows}
            columns={[
              { header: "Date", cell: (r) => r.date },
              { header: "Type", cell: (r) => <Badge>{r.kind}</Badge> },
              { header: "Title", cell: (r) => r.title },
              { header: "Hours", align: "right", cell: (r) => r.hours },
            ]}
          />
        )}
      </Async>
    </>
  );
}
