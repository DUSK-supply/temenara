import { api } from "../data/api";
import { useData } from "../data/useData";
import type { WaitlistEntry } from "../data/types";
import { Async, Badge, PageHeader, Table } from "../components/ui";

export function Waitlist() {
  const state = useData(api.waitlist);
  return (
    <>
      <PageHeader title="Waiting list" intro="In the order people joined. Matching to free slots is done with you, never sent automatically." />
      <Async state={state} empty={(d) => d.length === 0}>
        {(rows) => (
          <Table<WaitlistEntry>
            caption="Waiting list"
            rows={rows}
            columns={[
              { header: "Code", cell: (r) => <strong>{r.id}</strong> },
              { header: "Initials", cell: (r) => r.initials },
              { header: "Waiting since", cell: (r) => r.waitingSince },
              { header: "Preferred days", cell: (r) => r.preferredDays.join(", ") },
              { header: "Work", cell: (r) => r.modality },
              { header: "Status", cell: (r) => <Badge tone={r.status === "new" ? "warn" : "neutral"}>{r.status}</Badge> },
            ]}
          />
        )}
      </Async>
    </>
  );
}
