import { api } from "../data/api";
import { useData } from "../data/useData";
import type { DiarySlot } from "../data/types";
import { Async, Badge, Card, PageHeader, PlanGate, Stat, Table } from "../components/ui";

export function Diary() {
  const diary = useData(api.diary);
  const cap = useData(api.capacity);
  return (
    <>
      <PageHeader title="Diary and capacity" intro="This week, by client code. Free slots are what you could offer from the waiting list." />
      <PlanGate feature="capacity-scanner">
        <Async state={cap}>
          {(c) => (
            <div className="stats">
              <Stat label="Booked" value={`${c.booked}`} note={`of ${c.weeklyTarget} target`} />
              <Stat label="Free slots" value={`${c.freeSlots}`} note="this week" />
              <Stat label="Cancellations" value={`${c.cancellations}`} note="this week" />
            </div>
          )}
        </Async>
      </PlanGate>
      <Card title="This week">
        <Async state={diary}>
          {(rows) => (
            <Table<DiarySlot & { id: string }>
              caption="Diary this week"
              rows={rows.map((r) => ({ ...r, id: `${r.day}-${r.time}` }))}
              columns={[
                { header: "Day", cell: (r) => r.day },
                { header: "Time", cell: (r) => r.time },
                { header: "Client code", cell: (r) => r.clientId ?? "None" },
                { header: "Type", cell: (r) => <Badge tone={r.kind === "free" ? "good" : "neutral"}>{r.kind}</Badge> },
              ]}
            />
          )}
        </Async>
      </Card>
    </>
  );
}
