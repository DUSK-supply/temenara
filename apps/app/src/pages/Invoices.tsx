import { api } from "../data/api";
import { useData } from "../data/useData";
import type { Invoice } from "../data/types";
import { Async, Badge, PageHeader, Table } from "../components/ui";

const tone = { paid: "good", sent: "neutral", draft: "neutral", overdue: "alert" } as const;

export function Invoices() {
  const state = useData(api.invoices);
  return (
    <>
      <PageHeader title="Invoices" intro="Drafts wait for you to check them. Nothing is sent without your say-so." />
      <Async state={state} empty={(d) => d.length === 0}>
        {(rows) => (
          <Table<Invoice>
            caption="Invoices and payment status"
            rows={rows}
            columns={[
              { header: "Invoice", cell: (r) => <strong>{r.id}</strong> },
              { header: "Client code", cell: (r) => r.clientId },
              { header: "Issued", cell: (r) => r.issued },
              { header: "Amount", align: "right", cell: (r) => `£${r.amountGbp.toFixed(2)}` },
              { header: "Status", cell: (r) => <Badge tone={tone[r.status]}>{r.status}</Badge> },
            ]}
          />
        )}
      </Async>
    </>
  );
}
