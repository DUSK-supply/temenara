# Draft: legal sources registry

Status: draft for T13 to turn into `temenara/skills/legal-sources/references/registry-<country>.md`. Author: T10a. Date: 15 Dec 2026.
Design: `docs/specs/legal-fetch.md`. Holds official URLs only. No body text.

## How to read this file

Columns: `id`, document type (`index`, `ethics`, `conduct`, `complaints`, `compliance`, `guidance`, `regulator`), title as the body words it, URL, `watch` (Y = monitor this page), status, checked.

Status codes
- `ok`: a direct request returned 200 on 2026-12-15.
- `ok-fc`: the page resolved through Firecrawl on 2026-12-15; a direct automated request returned 403. Fetch with Firecrawl, or by hand.
- `unverified`: the URL came from a search result or the body's own page, but was not requested directly. Check before release.

Verification method: HTTP status from a direct GET following redirects (`ok`), or Firecrawl scrape or search index (`ok-fc`). A 200 shows the address resolves. It does not show the document is the current version. The fetch step reads the page's own date and version.

Register rule: documents marked "proposed", "draft" or "consultation" are not listed. Two versions of one document are listed with a note, and the fetch step picks the one the body's page says is in force.

Doc type taxonomy maps to store folders: `ethics` and `conduct` to Ethics and conduct; `complaints` to Complaints and discipline; `compliance` to Registration and compliance; `regulator` and `guidance` to Regulators and law.

## UK

Bodies in this section: BACP, COSRT, UKCP, BPC, NCPS, ACC, HGI, BABCP, ACP, COSCA, plus statutory regulator HCPC and learned society BPS. Many practitioners hold more than one membership. A body not here: use `add` mode.

### BACP (British Association for Counselling and Psychotherapy), bacp.co.uk

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-BACP-01 | index | Ethical Framework for the Counselling Professions (hub page) | https://www.bacp.co.uk/events-and-resources/ethics-hub/ethical-framework-for-the-counselling-professions/ | Y | ok | 2026-12-15 |
| UK-BACP-02 | ethics | Ethical Framework for the Counselling Professions 2026 (PDF) | https://www.bacp.co.uk/media/26718/bacp-ethical-framework-for-the-counselling-professions-2026.pdf | Y | ok | 2026-12-15 |
| UK-BACP-03 | ethics | Ethical Framework for the Counselling Professions 2018 (PDF). Possibly superseded by UK-BACP-02: check the hub page for the version in force and its effective date | https://www.bacp.co.uk/media/3103/bacp-ethical-framework-for-the-counselling-professions-2018.pdf | N | ok | 2026-12-15 |
| UK-BACP-04 | complaints | Professional Conduct (protecting the public) | https://www.bacp.co.uk/about-us/protecting-the-public/professional-conduct/ | Y | ok | 2026-12-15 |
| UK-BACP-05 | index | Protecting the public | https://www.bacp.co.uk/about-us/protecting-the-public/ | Y | ok | 2026-12-15 |

### COSRT (College of Sexual and Relationship Therapists), cosrt.org.uk

Index page lists every policy. Watch it. Titles below follow the file names on the index page.

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-COSRT-01 | index | Key Policies and Documents | https://www.cosrt.org.uk/policies-and-governance/ | Y | ok-fc | 2026-12-15 |
| UK-COSRT-02 | ethics | Code of Ethics and Practice 2022 | https://www.cosrt.org.uk/wp-content/uploads/2022/02/COSRT-Code-of-Ethics-and-Practice-2022.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-03 | complaints | Conduct Procedure | https://www.cosrt.org.uk/wp-content/uploads/2025/09/Conduct-Procedure-JC-261126.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-04 | complaints | Sanctions Protocol 2022 | https://www.cosrt.org.uk/wp-content/uploads/2022/02/COSRT-Sanctions-Protocol-2022.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-05 | complaints | Staff and Service Complaints Policy | https://www.cosrt.org.uk/wp-content/uploads/2024/05/Staff-and-Service-Complaints-Policy.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-06 | compliance | Safeguarding policy | https://www.cosrt.org.uk/wp-content/uploads/2025/10/Safeguarding-policy.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-07 | compliance | Supervision policy | https://www.cosrt.org.uk/wp-content/uploads/2025/10/Supervision-policy.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-08 | compliance | Service User Agreement policy | https://www.cosrt.org.uk/wp-content/uploads/2025/10/Service-User-Agreement-policy.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-09 | compliance | Social Media Member policy | https://www.cosrt.org.uk/wp-content/uploads/2025/10/Social-Media-Member-policy.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-10 | compliance | Annual re-registration policy | https://www.cosrt.org.uk/wp-content/uploads/2025/10/Annual-re-registration-policy.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-11 | compliance | Annual audit policy | https://www.cosrt.org.uk/wp-content/uploads/2025/10/Annual-audit-policy.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-12 | compliance | Professional Executor policy | https://www.cosrt.org.uk/wp-content/uploads/2025/10/Professional-Executor-policy.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-13 | compliance | Break in practice policy | https://www.cosrt.org.uk/wp-content/uploads/2026/10/Break-in-practice-policy-.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-14 | compliance | Re-entry policy | https://www.cosrt.org.uk/wp-content/uploads/2025/10/Re-entry-policy.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-15 | compliance | Legal names and the COSRT registers requirements policy | https://www.cosrt.org.uk/wp-content/uploads/2026/10/Legal-names-and-the-COSRT-registers-requirements-policy.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-16 | compliance | Reapplication, resubmission and appeal policy | https://www.cosrt.org.uk/wp-content/uploads/2025/10/Reapplication-resubmission-and-appeal-policy.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-17 | compliance | Terms and Conditions of Membership and Accreditation | https://www.cosrt.org.uk/wp-content/uploads/2020/06/Terms-and-Conditions-of-Membership-and-Accreditation.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-18 | compliance | Terms and Conditions of the COSRT Registers | https://www.cosrt.org.uk/wp-content/uploads/2026/10/Terms-and-Conditions-of-the-COSRT-Registers.pdf | N | ok-fc | 2026-12-15 |
| UK-COSRT-19 | compliance | Privacy Policy | https://www.cosrt.org.uk/wp-content/uploads/2024/05/Privacy-Policy.pdf | N | ok-fc | 2026-12-15 |

Rows 02 to 19 appear as links on the index page (scraped 2026-12-15). Of these, 02 to 04 and 06 to 10, 12 and 19 were also requested directly and returned 403 to an automated client; the rest were not requested directly. Governance papers on the same page (accounts, strategy, reserves) are not listed because they do not bear on a practitioner's duties.

### UKCP (UK Council for Psychotherapy), psychotherapy.org.uk

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-UKCP-01 | index | Standards, guidance and policies | https://www.psychotherapy.org.uk/ukcp-members/standards-guidance-and-policies/ | Y | ok | 2026-12-15 |
| UK-UKCP-02 | ethics | Code of Ethics and Professional Practice 2019 (PDF), live from 1 October 2019 | https://www.psychotherapy.org.uk/media/bkjdm33f/ukcp-code-of-ethics-and-professional-practice-2019.pdf | N | ok | 2026-12-15 |
| UK-UKCP-03 | ethics | Code of Ethics (web page) | https://www.psychotherapy.org.uk/about-ukcp/how-we-are-structured/ukcp-committees/ethics-committee/code-of-ethics/ | Y | unverified | 2026-12-15 |
| UK-UKCP-04 | complaints | Complaints and Conduct Process | https://www.psychotherapy.org.uk/ukcp-members/complaints/ | Y | ok | 2026-12-15 |
| UK-UKCP-05 | complaints | How to make a complaint | https://www.psychotherapy.org.uk/ukcp-members/complaints/how-to-make-a-complaint/ | N | ok | 2026-12-15 |
| UK-UKCP-06 | guidance | Guidelines for Working Online/Remotely (2021) | https://www.psychotherapy.org.uk/media/jrohoner/ukcp-guidelines-for-working-online-or-remotely-v1.pdf | N | ok | 2026-12-15 |

### BPC (British Psychoanalytic Council), bpc.org.uk

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-BPC-01 | conduct | Standards of Conduct, Practice and Ethics and Guidance (hub page) | https://www.bpc.org.uk/professionals/registrants-hub/requirements/standards-of-conduct-practice-and-ethics/ | Y | ok-fc | 2026-12-15 |
| UK-BPC-02 | conduct | Standards of Conduct, Practice and Ethics 2024 (PDF). Replaces the Code of Ethics and Ethical Guidelines from 1 April 2025, per the BPC's own wording | https://www.bpc.org.uk/download/12595/Standards-of-Conduct-Practice-and-Ethics-2024-FINAL.pdf | N | ok-fc | 2026-12-15 |
| UK-BPC-03 | complaints | How to raise concerns about a Registrant | https://www.bpc.org.uk/regulation/complaint-handling/ | Y | ok-fc | 2026-12-15 |
| UK-BPC-04 | complaints | Concerns (regulation and fitness to practise) | https://www.bpc.org.uk/regulation/ | Y | ok-fc | 2026-12-15 |

### NCPS (National Counselling and Psychotherapy Society), ncps.com

Note: the domain is ncps.com, not ncps.org.uk.

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-NCPS-01 | ethics | Code of Ethics | https://ncps.com/about-us/code-of-ethics | Y | ok | 2026-12-15 |
| UK-NCPS-02 | complaints | Complaints and concerns procedure | https://ncps.com/complaints/complaints-concerns-procedure | Y | ok | 2026-12-15 |

### ACC (Association of Christian Counsellors), acc-uk.org

Assumption: "ACC" means this body. To confirm with Dan.

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-ACC-01 | index | Ethics, policies, standards and governance | https://www.acc-uk.org/about-acc/ethics-policies-and-governance/ | Y | ok | 2026-12-15 |

The index page links the ACC Ethical Framework and complaints process. T13 or the first fetch run reads the links from this page. Do not guess their addresses.

### HGI (Human Givens Institute), hgi.org.uk

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-HGI-01 | index | Ethics and Conduct Policy | https://www.hgi.org.uk/about-us/policies/ethics-and-conduct-policy/ | Y | ok | 2026-12-15 |
| UK-HGI-02 | complaints | Complaints Procedure | https://www.hgi.org.uk/about-us/policies/ethics-and-conduct-policy/complaints/ | N | ok | 2026-12-15 |
| UK-HGI-03 | complaints | How the HGI deals with complaints against therapists | https://www.hgi.org.uk/our-registers/raising-concerns/how-the-hgi-deals-with-complaints/ | N | ok | 2026-12-15 |

### BABCP (British Association for Behavioural and Cognitive Psychotherapies), babcp.com

Not listed: a "BABCP-Standards-2026-Proposed" PDF in search results. It is a proposal.

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-BABCP-01 | conduct | Standards of Conduct, Performance and Ethics | https://babcp.com/about/who-are-babcp/our-policies/standards-of-conduct-performance-ethics/ | Y | ok | 2026-12-15 |
| UK-BABCP-02 | compliance | Duty of Candour | https://babcp.com/about/who-are-babcp/our-policies/duty-of-candour/ | N | ok | 2026-12-15 |
| UK-BABCP-03 | complaints | Complaints, Declarations and Disciplinary Procedure: introduction | https://babcp.com/about/raising-a-concern/babcp-complaints-declarations-and-disciplinary-procedure/introduction/ | Y | ok | 2026-12-15 |
| UK-BABCP-04 | complaints | How to make a complaint | https://babcp.com/about/raising-a-concern/babcp-complaints-declarations-and-disciplinary-procedure/how-to-make-a-complaint/ | N | ok | 2026-12-15 |

### ACP (Association of Child Psychotherapists), childpsychotherapy.org.uk

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-ACP-01 | ethics | Code of Professional Conduct and Ethics | https://childpsychotherapy.org.uk/acp-register-standards/standards-practice/code-professional-conduct-and-ethics | Y | ok | 2026-12-15 |
| UK-ACP-02 | complaints | Complain about an ACP Member | https://childpsychotherapy.org.uk/acp-register-standards/how-complain-0/complain-about-acp-member | Y | ok | 2026-12-15 |

### COSCA (Counselling and Psychotherapy in Scotland), cosca.org.uk

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-COSCA-01 | index | COSCA website (find the current Statement of Ethics and Complaints Procedure pages from here) | https://www.cosca.org.uk/ | Y | ok | 2026-12-15 |
| UK-COSCA-02 | ethics | Statement of Ethics and Code of Practice (download link; the file may be replaced, so confirm it is the current edition) | https://www.cosca.org.uk/download_file/view/1677/261 | Y | ok | 2026-12-15 |

COSCA's Complaints Procedure address was not confirmed. First fetch run: read it from UK-COSCA-01.

### HCPC (Health and Care Professions Council), statutory regulator for registered practitioner psychologists and arts therapists

Applies to practitioners registered with the HCPC, not to counsellors or psychotherapists as such.

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-HCPC-01 | regulator | Standards of conduct, performance and ethics | https://www.hcpc-uk.org/standards/standards-of-conduct-performance-and-ethics/ | Y | ok | 2026-12-15 |
| UK-HCPC-02 | regulator | Standards of conduct, performance and ethics (PDF) | https://www.hcpc-uk.org/globalassets/resources/standards/standards-of-conduct-performance-and-ethics.pdf | N | ok | 2026-12-15 |
| UK-HCPC-03 | regulator | Concerns (fitness to practise) | https://www.hcpc-uk.org/concerns/ | Y | ok | 2026-12-15 |

### BPS (British Psychological Society), bps.org.uk

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| UK-BPS-01 | ethics | Code of Ethics and Conduct | https://www.bps.org.uk/guideline/code-ethics-and-conduct | Y | ok | 2026-12-15 |

The BPS page says concerns about a member follow the Member Conduct Rules. First fetch run: read the link from UK-BPS-01.

## Ireland

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| IE-IACP-01 | ethics | Code of Ethics and Practice for Counsellors / Psychotherapists (IACP) | https://www.iacp.ie/iacp-code-of-ethics-and-practice | Y | ok | 2026-12-15 |
| IE-IACP-02 | complaints | Complaints (IACP) | https://www.iacp.ie/complaints | Y | ok | 2026-12-15 |
| IE-PSI-01 | ethics | Code of Ethics (Psychological Society of Ireland, web page) | https://www.psychologicalsociety.ie/Article/Code-of-Ethics-1 | Y | ok-fc | 2026-12-15 |
| IE-PSI-02 | ethics | Code of Professional Ethics, Aug 2025 (PDF) | https://www.psychologicalsociety.ie/source/Governance/Code%20of%20Professional%20Ethics%20(Aug%202025).pdf | N | ok | 2026-12-15 |
| IE-CORU-01 | regulator | CORU, statutory regulator (find the Psychologists Registration Board code of professional conduct from here) | https://www.coru.ie/ | Y | ok | 2026-12-15 |

Gaps: IAHIP and other Irish bodies. Use `add` mode. Note for the fetch step: regulation of counsellors and psychotherapists in Ireland is changing, so read the current position from CORU's own site rather than assume it.

## United States

Practice law is set by state licensing boards. The registry lists national bodies and codes. State board and state law: use `add` mode, searching the board's own `.gov` site.

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| US-ACA-01 | ethics | 2014 ACA Code of Ethics (PDF) | https://www.counseling.org/docs/default-source/default-document-library/ethics/2014-aca-code-of-ethics.pdf | N | ok | 2026-12-15 |
| US-ACA-02 | complaints | Counseling Ethics and ACA Code of Ethics resources, ethics complaint route | https://www.counseling.org/resources/ethics | Y | ok | 2026-12-15 |
| US-APA-01 | ethics | Ethical Principles of Psychologists and Code of Conduct | https://www.apa.org/ethics/code | Y | ok | 2026-12-15 |
| US-APA-02 | complaints | Complaints regarding APA members | https://www.apa.org/ethics/complaint | Y | ok | 2026-12-15 |
| US-AAMFT-01 | ethics | AAMFT Code of Ethics (web page; revised code effective 1 January 2026, per the page) | https://www.aamft.org/AAMFT/web/Action-Advocacy/Code-of-Ethics-New.aspx | Y | ok | 2026-12-15 |
| US-AAMFT-02 | complaints | Ethics complaint process | https://www.aamft.org/web/web/Action-Advocacy/Ethics-Complaint-Process.aspx | Y | ok | 2026-12-15 |
| US-NBCC-01 | ethics | NBCC Code of Ethics (PDF) | https://nbcc.org/assets/ethics/nbcccodeofethics.pdf | N | ok | 2026-12-15 |
| US-NASW-01 | ethics | NASW Code of Ethics | https://www.socialworkers.org/About/Ethics/Code-of-Ethics/Code-of-Ethics-English | Y | ok | 2026-12-15 |
| US-HHS-01 | guidance | HIPAA Privacy Rule for professionals (US federal health privacy) | https://www.hhs.gov/hipaa/for-professionals/privacy/index.html | Y | unverified | 2026-12-15 |

## Canada

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| CA-CCPA-01 | ethics | CCPA Code of Ethics 2020 (PDF) | https://www.ccpa-accp.ca/wp-content/uploads/2020/05/CCPA-2020-Code-of-Ethics-E-Book-EN.pdf | N | ok | 2026-12-15 |
| CA-CCPA-02 | conduct | CCPA Standards of Practice (PDF; covers handling of complaints against members) | https://www.ccpa-accp.ca/wp-content/uploads/2021/10/CCPA-Standards-of-Practice-ENG-Sept-29-Web-file.pdf | N | ok | 2026-12-15 |
| CA-CRPO-01 | regulator | CRPO Professional Practice Standards (Ontario) | https://crpo.ca/practice-standards/ | Y | ok-fc | 2026-12-15 |
| CA-CPA-01 | ethics | Canadian Code of Ethics for Psychologists, 4th edition (PDF) | https://cpa.ca/docs/File/Ethics/CPA_Code_2017_4thEd.pdf | N | ok | 2026-12-15 |

Gaps: other provincial colleges (Quebec, British Columbia, Alberta and others). Use `add` mode, province first. Privacy law differs by province.

## Australia

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| AU-PACFA-01 | ethics | PACFA Code of Ethics 2017 (PDF; includes a Complaints section) | https://pacfa.org.au/common/Uploaded%20files/PCFA/Documents/Documents%20and%20Forms/PACFA-Code-of-Ethics-2017.pdf | N | ok | 2026-12-15 |
| AU-ACA-01 | ethics | Australian Counselling Association Code of Ethics and Practice | https://theaca.net.au/viewdocument/code-of-ethics-and-practice-1 | Y | ok | 2026-12-15 |
| AU-APS-01 | ethics | APS Code of Ethics (PDF) | https://www.psychology.org.au/getmedia/d873e0db-7490-46de-bb57-c31bb1553025/APS-Code-of-Ethics.pdf | N | ok | 2026-12-15 |
| AU-PBA-01 | regulator | Psychology Board of Australia: Code of conduct for psychologists | https://www.psychologyboard.gov.au/Standards-and-Guidelines/Professional-practice-standards/Code-of-conduct.aspx | Y | ok | 2026-12-15 |

Note: the Board's page shows a code of conduct dated 1 December 2025. The fetch step reads the date from the page.

## New Zealand

| id | type | title | URL | watch | status | checked |
|---|---|---|---|---|---|---|
| NZ-NZAC-01 | ethics | NZAC Code of Ethics 2002, revised 2020 (PDF) | https://nzac.org.nz/document/6629/NZAC-Code-of-Ethics-2002-Revised-2020.pdf | N | ok | 2026-12-15 |
| NZ-NZPS-01 | ethics | New Zealand Psychological Society: Code of Ethics | https://www.psychology.org.nz/members/professional-resources/code-ethics | Y | ok | 2026-12-15 |
| NZ-NZPB-01 | regulator | New Zealand Psychologists Board: Core competencies and Code of Ethics (links to Complaints and Concerns) | https://psychologistsboard.org.nz/already-registered/core-competencies-and-code-of-ethics/ | Y | ok | 2026-12-15 |
| NZ-PBANZ-01 | regulator | Psychotherapists Board of Aotearoa New Zealand: Standards of Ethical Conduct 2022 (PDF) | https://pbanz.org.nz/common/Uploaded%20files/Consultations/Psychotherapist%20Standards%20of%20Ethical%20Conduct.%20%202022.pdf | N | ok | 2026-12-15 |

The PBANZ file sits in a "Consultations" folder. The fetch step checks that the 2022 standards were adopted and whether a newer version exists.

## Counts and verification summary

- Rows: UK 52 (BACP 5, COSRT 19, UKCP 6, BPC 4, NCPS 2, ACC 1, HGI 3, BABCP 4, ACP 2, COSCA 2, HCPC 3, BPS 1), Ireland 5, US 9, Canada 4, Australia 4, New Zealand 4. Total 78. T13 checks its carried-over row count against this.
- Direct GET results on 2026-12-15: 69 URLs tested. 51 returned 200. 18 returned 403 to an automated client (COSRT 11, BPC 4, PSI web page, HHS, CRPO). Of those 18, COSRT, BPC, PSI web page and CRPO resolved through Firecrawl (`ok-fc`); HHS stays `unverified`.
- Not covered: statutory registers beyond HCPC, state boards in the US, other provinces, Wales/Scotland/Northern Ireland-specific regulators beyond COSCA, languages other than English.
- Practitioners with a body not listed: `add` mode, search the body's own domain only, confirm each URL with the practitioner.
