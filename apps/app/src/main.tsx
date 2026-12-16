import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import "@fontsource/instrument-sans/400.css";
import "@fontsource/instrument-sans/600.css";
import "./styles.css";
import { App } from "./App";
import { EntitlementProvider } from "./entitlement";

const root = document.getElementById("root");
if (!root) throw new Error("Missing #root element");

createRoot(root).render(
  <StrictMode>
    <EntitlementProvider>
      <BrowserRouter>
        <App />
      </BrowserRouter>
    </EntitlementProvider>
  </StrictMode>,
);
