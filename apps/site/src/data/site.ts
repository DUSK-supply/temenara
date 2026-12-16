export const nav = [
  { href: '/features', label: 'Features' },
  { href: '/plugin', label: 'Plugin' },
  { href: '/pricing', label: 'Pricing' },
  { href: '/docs', label: 'Docs' },
  { href: '/support', label: 'Support' },
];

// Facts from the owner (16 Dec 2026). A null value is left off the page, never invented. Not yet solicitor-reviewed.
export const legal = {
  controller: 'DUSK Technologies',
  entityName: 'Dan Mackenzie, a sole trader trading as DUSK Technologies',
  address: 'Brownshill Road, Stroud, Gloucestershire GL6 8AS',
  companyNumber: null as string | null,
  icoNumber: 'ZC322526 (data protection registration held by Suzanna Mackenzie\'s office)',
  supportEmail: 'info@dusk.solutions',
  privacyEmail: null as string | null,
  securityEmail: 'security@dusk.solutions',
  updated: '16 December 2026',
};

export const policies = [
  { href: '/privacy', label: 'Privacy policy', blurb: 'What we hold about you, why, and for how long.' },
  { href: '/terms', label: 'Terms of service', blurb: 'The terms for using Temenara.' },
  { href: '/cookies', label: 'Cookie policy', blurb: 'What this site stores on your device.' },
  { href: '/accessibility', label: 'Accessibility statement', blurb: 'How accessible this site is, and how to report a problem.' },
  { href: '/acceptable-use', label: 'Acceptable use', blurb: 'What you may and may not do with the service.' },
  { href: '/subprocessors', label: 'Sub-processors', blurb: 'The providers that process data for us.' },
  { href: '/retention', label: 'Data retention', blurb: 'How long each kind of data is kept.' },
  { href: '/your-data', label: 'Your data rights', blurb: 'See, correct, export or delete what we hold.' },
  { href: '/refunds', label: 'Cancellation and refunds', blurb: 'How cancelling and refunds will work.' },
  { href: '/vulnerability-reporting', label: 'Report a vulnerability', blurb: 'How to tell us about a security problem.' },
  { href: '/complaints', label: 'Complaints', blurb: 'How to complain, and where to go next.' },
];
