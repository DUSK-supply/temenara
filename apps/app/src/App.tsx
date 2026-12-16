import { Route, Routes } from "react-router-dom";
import { Shell } from "./components/Shell";
import { Overview } from "./pages/Overview";
import { Profile } from "./pages/Profile";
import { Clients } from "./pages/Clients";
import { Waitlist } from "./pages/Waitlist";
import { Diary } from "./pages/Diary";
import { Invoices } from "./pages/Invoices";
import { MtdTax } from "./pages/MtdTax";
import { Compliance } from "./pages/Compliance";
import { Frameworks } from "./pages/Frameworks";
import { Cpd } from "./pages/Cpd";
import { Integrations } from "./pages/Integrations";
import { Settings } from "./pages/Settings";

export function App() {
  return (
    <Routes>
      <Route element={<Shell />}>
        <Route index element={<Overview />} />
        <Route path="profile" element={<Profile />} />
        <Route path="clients" element={<Clients />} />
        <Route path="waiting-list" element={<Waitlist />} />
        <Route path="diary" element={<Diary />} />
        <Route path="invoices" element={<Invoices />} />
        <Route path="mtd" element={<MtdTax />} />
        <Route path="compliance" element={<Compliance />} />
        <Route path="frameworks" element={<Frameworks />} />
        <Route path="cpd" element={<Cpd />} />
        <Route path="integrations" element={<Integrations />} />
        <Route path="settings" element={<Settings />} />
        <Route path="*" element={<p>That page does not exist.</p>} />
      </Route>
    </Routes>
  );
}
