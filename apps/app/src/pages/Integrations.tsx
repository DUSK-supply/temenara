import { api } from "../data/api";
import { useData } from "../data/useData";
import type { Integration } from "../data/types";
import { Async, Badge, PageHeader, Table } from "../components/ui";
import { useEntitlement } from "../entitlement";

export function Integrations() {
  const state = useData(api.integrations);
  const { can } = useEntitlement();
  return (
    <>
      <PageHeader title="Integrations" intro="Connect the tools you already use. Connecting is not built yet; this shows what is planned." />
      <Async state={state}>
        {(rows) => (
          <Table<Integration>
            caption="Integrations"
            rows={rows}
            columns={[
              { header: "Tool", cell: (r) => <strong>{r.name}</strong> },
              { header: "Purpose", cell: (r) => r.purpose },
              {
                header: "Status",
                cell: (r) =>
                  r.status === "practice-only" && !can("integrations-advanced")
                    ? <Badge tone="neutral">Practice plan</Badge>
                    : <Badge tone={r.status === "connected" ? "good" : "neutral"}>{r.status === "practice-only" ? "available" : r.status}</Badge>,
              },
            ]}
          />
        )}
      </Async>
    </>
  );
}
