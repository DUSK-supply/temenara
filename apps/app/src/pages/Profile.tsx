import { api } from "../data/api";
import { useData } from "../data/useData";
import { Async, Card, PageHeader } from "../components/ui";

export function Profile() {
  const state = useData(api.profile);
  return (
    <>
      <PageHeader title="Practice profile" intro="Settings the assistant reads before it does anything. Saved once, reused everywhere." />
      <Async state={state}>
        {(p) => (
          <Card>
            <dl className="defs">
              <dt>Practice</dt><dd>{p.practiceName}</dd>
              <dt>Country</dt><dd>{p.country}</dd>
              <dt>Modality</dt><dd>{p.modality}</dd>
              <dt>Accrediting bodies</dt><dd>{p.bodies.join(", ")}</dd>
              <dt>Session fee</dt><dd>£{p.sessionFeeGbp}</dd>
              <dt>VAT registered</dt><dd>{p.vatRegistered ? "Yes" : "No"}</dd>
            </dl>
            <p className="muted small">Editing is not built yet. This screen shows the mock profile.</p>
          </Card>
        )}
      </Async>
    </>
  );
}
