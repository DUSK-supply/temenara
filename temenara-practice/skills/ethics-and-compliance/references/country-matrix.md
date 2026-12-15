# Country matrix

What the plugin knows for each supported country, and where to check it. This is orientation, not legal or tax advice: always point the practitioner to the official page and mark anything unconfirmed [CONFIRM]. Laws and thresholds change, so check the page before quoting a date or figure.

Supported at launch: **United Kingdom** (full). **United States, Canada and Australia**: ethics frameworks and data law are covered; tax is a FLAG (no tax module yet; on the roadmap). **Any other country**: FLAG for data law and tax, and the practitioner names their professional body.

## United Kingdom (UK)

| Area | What applies | Official source |
| --- | --- | --- |
| Data law | UK GDPR and the Data Protection Act 2018. Health and sex-life information about clients is special category data: a lawful basis plus an Article 9 condition, data minimisation, security, retention limits and a privacy notice. Most practices pay the ICO data protection fee | ico.org.uk (guide to the UK GDPR; data protection fee) |
| Breaches | Report a notifiable breach to the ICO within 72 hours of becoming aware | ico.org.uk (personal data breaches) |
| Subject access | Respond within one month (extendable in limited cases) | ico.org.uk (right of access) |
| Tax module | `uk-mtd-sa`: Self Assessment, and Making Tax Digital for Income Tax where it applies (sole traders and landlords above the qualifying-income threshold, phased in from April 2026). Claude prepares figures and checklists; the practitioner or their agent submits | gov.uk/self-assessment-tax-returns; gov.uk (Making Tax Digital for Income Tax) |
| VAT | Whether registration is needed depends on turnover and on whether the service counts as exempt health care (which turns on the practitioner's registration). A question for the accountant [CONFIRM] | gov.uk (VAT Notice 701/57: health professionals) |
| Ethics bodies | BACP (Ethical Framework for the Counselling Professions), UKCP (Code of Ethics and Professional Practice), COSRT (Code of Ethics and Practice), NCPS (Code of Ethics), BABCP (Standards of Conduct), BPS (Code of Ethics and Conduct), HCPC (Standards of Conduct, Performance and Ethics, for registered practitioner psychologists) | Each body's own website |
| Records retention | Set by the professional body's guidance, insurer and data law. Commonly several years after the end of therapy; never guess a figure [CONFIRM] | Professional body; ico.org.uk |

## United States (US)

| Area | What applies | Official source |
| --- | --- | --- |
| Data law | HIPAA Privacy and Security Rules if the practice is a covered entity (for example it bills insurance electronically); psychotherapy notes have extra protection. State privacy and mental-health confidentiality laws also apply. 42 CFR Part 2 for some substance-use records | hhs.gov/hipaa; the state licensing board |
| Breaches | HIPAA breach notification rules; state breach laws | hhs.gov/hipaa (breach notification) |
| Tax module | FLAG: no tax module yet. Point to the official source and the practitioner's tax professional. Do not prepare estimates or forms | irs.gov (self-employed individuals); the state revenue department |
| Ethics bodies | ACA (Code of Ethics), APA (Ethical Principles of Psychologists and Code of Conduct), AAMFT (Code of Ethics), NASW (Code of Ethics), NBCC (Code of Ethics), plus the state licensing board's rules | Each body's own website |
| Records retention | Set by state law and the licensing board [CONFIRM] | State licensing board |

## Canada (CA)

| Area | What applies | Official source |
| --- | --- | --- |
| Data law | PIPEDA for private-sector personal information, and provincial health privacy laws where they apply (for example PHIPA in Ontario, HIA in Alberta, PIPA in British Columbia, Law 25 in Quebec) | priv.gc.ca; the provincial privacy commissioner |
| Breaches | Report breaches that create a real risk of significant harm (PIPEDA), plus provincial rules | priv.gc.ca (breaches) |
| Tax module | FLAG: no tax module yet. Point to the official source and the practitioner's accountant | canada.ca/revenue-agency; the provincial revenue agency |
| Ethics bodies | CCPA (Code of Ethics), CPA (Canadian Code of Ethics for Psychologists), and the provincial regulatory college where one exists (for example CRPO in Ontario) | Each body's own website |
| Records retention | Set by the provincial college and law [CONFIRM] | Provincial college |

## Australia (AU)

| Area | What applies | Official source |
| --- | --- | --- |
| Data law | Privacy Act 1988 and the Australian Privacy Principles; health information is sensitive information. State health records laws may also apply (for example the Health Records Act 2001 in Victoria, HRIPA in New South Wales) | oaic.gov.au; the state health complaints or privacy body |
| Breaches | Notifiable Data Breaches scheme | oaic.gov.au (notifiable data breaches) |
| Tax module | FLAG: no tax module yet. Point to the official source and the practitioner's tax agent | ato.gov.au |
| Ethics bodies | PACFA (Code of Ethics), ACA, the Australian Counselling Association (Code of Conduct), APS (Code of Ethics), and the Psychology Board of Australia via AHPRA for registered psychologists | Each body's own website |
| Records retention | Set by state law, the professional body and the insurer [CONFIRM] | State health records body |

## Any other country (OTHER)

- Data law: FLAG. If the practice is in the EU or EEA, the EU GDPR applies (special category data, as in the UK row) [CONFIRM]; otherwise ask the practitioner which law applies and record it.
- Tax: FLAG. No module. Official source and the practitioner's adviser only.
- Ethics: record the professional body the practitioner names and its framework.

## How skills use this

- `country` in the settings file picks the row. `tax_module` is `uk-mtd-sa` only when `country` is UK; everywhere else it is `flag`, and tax skills show: "FLAG: there is no tax module for [country] yet. Your tax professional and [official source] are the place to check. I have not prepared anything."
- `ethics_bodies` decides which framework the compliance, renewals, CPD and email skills refer to. Never quote a framework the practitioner has not named.
- When a row says [CONFIRM], say so in the output.

- Official addresses of each body's ethical framework, codes and complaints procedures: the legal-sources skill (temenara-starter) or legal-fetch (Temenara Practice). Never quote a rule from memory.
