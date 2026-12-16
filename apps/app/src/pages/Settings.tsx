import { Card, PageHeader } from "../components/ui";
import { useEntitlement } from "../entitlement";

export function Settings() {
  const { plan, setPlan } = useEntitlement();
  return (
    <>
      <PageHeader title="Settings and plan" />
      <div className="grid-2">
        <Card title="Starter" note="Free. The everyday basics.">
          <ul className="plain">
            <li>Practice profile</li><li>Clients, waiting list and diary</li><li>Invoices and payment status</li><li>CPD and supervision log</li>
          </ul>
        </Card>
        <Card title="Practice" note="Pricing to be confirmed.">
          <ul className="plain">
            <li>Everything in Starter</li><li>MTD and tax quarters</li><li>Policy drift, audits and diffs</li><li>Your bodies' frameworks and procedures</li><li>Accounting and HMRC connections</li>
          </ul>
        </Card>
      </div>
      <Card title="Demo plan switch" note="Development only. In production your plan comes from your account.">
        <fieldset className="row plain-fieldset">
          <legend className="sr-only">Demo plan</legend>
          <button type="button" className={plan === "starter" ? "button" : "button ghost"} aria-pressed={plan === "starter"} onClick={() => setPlan("starter")}>Starter</button>
          <button type="button" className={plan === "practice" ? "button" : "button ghost"} aria-pressed={plan === "practice"} onClick={() => setPlan("practice")}>Practice</button>
        </fieldset>
      </Card>
    </>
  );
}
