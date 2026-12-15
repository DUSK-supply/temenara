import { api } from "../data/api";
import { useData } from "../data/useData";
import type { Client } from "../data/types";
import { Async, Badge, PageHeader, Table } from "../components/ui";

export function Clients() {
  const state = useData(api.clients);
  return (
    <>
      <PageHeader title="Clients" intro="Listed by client code and initials. Names and clinical notes are never shown here." />
      <p className="notice" role="note">Client records will be encrypted at rest. This demo holds codes and initials only.</p>
      <Async state={state} empty={(d) => d.length === 0}>
        {(rows) => (
          <Table<Client>
            caption="Clients"
            rows={rows}
            columns={[
              { header: "Code", cell: (r) => <strong>{r.id}</strong> },
              { header: "Initials", cell: (r) => r.initials },
              { header: "Type", cell: (r) => r.kind },
              { header: "Status", cell: (r) => <Badge tone={r.status === "active" ? "good" : "neutral"}>{r.status}</Badge> },
              { header: "Next session", cell: (r) => r.nextSession ?? "None booked" },
              { header: "Contract", cell: (r) => (r.contractSigned ? "Signed" : "Missing") },
              { header: "Consent", cell: (r) => (r.consentCurrent ? <Badge tone="good">Current</Badge> : <Badge tone="warn">Renew</Badge>) },
            ]}
          />
        )}
      </Async>
    </>
  );
}
