import { Link } from "react-router-dom";
import { api } from "../data/api";
import { useData } from "../data/useData";
import { Async, Card, PageHeader, Stat } from "../components/ui";

export function Overview() {
  const stats = useData(api.overview);
  const drift = useData(api.drift);
  return (
    <>
      <PageHeader title="Overview" intro="What needs your attention this week." />
      <Async state={stats}>
        {(s) => (
          <div className="stats">
            {s.map((x) => <Stat key={x.label} {...x} />)}
          </div>
        )}
      </Async>
      <div className="grid-2">
        <Card title="Needs a look">
          <ul className="plain">
            <li><Link to="/invoices">One invoice is overdue (IND-002).</Link></li>
            <li><Link to="/clients">Consent needs renewing for IND-002.</Link></li>
            <li><Link to="/waiting-list">Two couples-work enquiries are new.</Link></li>
          </ul>
        </Card>
        <Card title="Standards changes" note="Practice plan watches your bodies' documents for changes.">
          <Async state={drift}>
            {(d) => (
              <ul className="plain">
                {d.slice(0, 3).map((x) => <li key={x.id}>{x.body}: {x.document}, changed {x.changed}</li>)}
              </ul>
            )}
          </Async>
        </Card>
      </div>
    </>
  );
}
