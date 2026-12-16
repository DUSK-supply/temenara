// Typed async facade over the mock data. Swap the bodies for real fetch calls later;
// pages only ever import from this file, never from ./mock.
import * as m from "./mock";

const later = <T,>(value: T): Promise<T> => Promise.resolve(structuredClone(value));

export const api = {
  profile: () => later(m.profile),
  overview: () => later(m.overview),
  clients: () => later(m.clients),
  waitlist: () => later(m.waitlist),
  diary: () => later(m.diary),
  capacity: () => later(m.capacity),
  invoices: () => later(m.invoices),
  mtdQuarters: () => later(m.mtdQuarters),
  drift: () => later(m.drift),
  audits: () => later(m.audits),
  diffs: () => later(m.diffs),
  frameworks: () => later(m.frameworks),
  cpd: () => later(m.cpd),
  integrations: () => later(m.integrations),
};

export type Api = typeof api;
