import { useState } from "react";
import { NavLink, Outlet } from "react-router-dom";
import { useEntitlement, type Feature } from "../entitlement";
import { Badge } from "./ui";

interface Item { to: string; label: string; feature?: Feature }
const GROUPS: { title: string; items: Item[] }[] = [
  { title: "Today", items: [{ to: "/", label: "Overview" }, { to: "/diary", label: "Diary and capacity" }, { to: "/waiting-list", label: "Waiting list" }] },
  { title: "Clients", items: [{ to: "/clients", label: "Clients" }, { to: "/invoices", label: "Invoices" }] },
  { title: "Money and tax", items: [{ to: "/mtd", label: "MTD and tax", feature: "mtd" }] },
  { title: "Standards", items: [
    { to: "/compliance", label: "Compliance", feature: "compliance" },
    { to: "/frameworks", label: "Frameworks", feature: "frameworks" },
    { to: "/cpd", label: "CPD and supervision" },
  ] },
  { title: "Practice", items: [
    { to: "/profile", label: "Practice profile" },
    { to: "/integrations", label: "Integrations" },
    { to: "/settings", label: "Settings and plan" },
  ] },
];

export function Shell() {
  const [open, setOpen] = useState(false);
  const { plan, can } = useEntitlement();
  return (
    <div className="shell">
      <a className="skip" href="#main">Skip to content</a>
      <header className="topbar">
        <button type="button" className="menu-btn" aria-expanded={open} aria-controls="nav" onClick={() => setOpen((o) => !o)}>
          Menu
        </button>
        <span className="brand">Temenara</span>
        <Badge tone={plan === "practice" ? "good" : "neutral"}>{plan === "practice" ? "Practice" : "Starter"}</Badge>
      </header>
      <nav id="nav" className={open ? "nav open" : "nav"} aria-label="Main">
        <div className="brand desktop-only">Temenara</div>
        {GROUPS.map((g) => (
          <div key={g.title} className="nav-group">
            <h2 className="nav-title">{g.title}</h2>
            <ul>
              {g.items.map((i) => (
                <li key={i.to}>
                  <NavLink to={i.to} end={i.to === "/"} onClick={() => setOpen(false)}>
                    {i.label}
                    {i.feature && !can(i.feature) && <span className="lock"> Practice</span>}
                  </NavLink>
                </li>
              ))}
            </ul>
          </div>
        ))}
        <p className="muted small nav-foot">Demo data. Client codes and initials only.</p>
      </nav>
      <main id="main" tabIndex={-1}>
        <Outlet />
      </main>
    </div>
  );
}
