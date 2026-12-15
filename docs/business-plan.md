# Fortivy business plan

> Source: this file was moved from the Claude Doc [Fortivy business plan](https://claude.ai/artifact/JQeEGURJmbzoGgGf2m2R85) on 2026-12-15. The repo copy is now the main version; edit it here.

Dec 13, 2026 · @Sander Hahn

## Summary

Fortivy sells continuous, AI-driven external security testing as a monthly subscription to European SMBs and scale-ups (20 to 500 staff), starting in the Netherlands. Every customer gets verified-scope reconnaissance, vulnerability scanning, AI triage that removes false positives, and a plain-language monthly report they can hand to an auditor, insurer or customer.

- **Why now:** the Dutch Cyberbeveiligingswet (NIS2) took effect on 15 August 2026 and puts a duty of care and board accountability on thousands of organizations. Their suppliers feel the same pressure through security questionnaires.
- **Wedge:** priced between a free scanner and a €10k+ manual pentest, with the report quality of the latter. AI does recon, triage, reporting and retests; humans sign off on criticals and run optional manual tests.
- **Model:** self-serve SaaS tiers from €149 to €1,490 per month, plus manual pentests and a partner channel through MSPs and web agencies.
- **Targets (assumptions, to validate with design partners):** 10 design partners by month 3, 60 paying customers and about €20k MRR by month 12, 250 customers and about €95k MRR by month 24.
- **Operating principle:** every step that can run unattended does; humans stay on legal authorization edge cases, critical-finding confirmation, manual exploitation and customer escalations.

## Problem and market

SMBs need recurring proof of security but cannot afford recurring pentests. A single manual web pentest in the Netherlands typically costs €5k to €15k and is a snapshot that is stale within weeks.

**Regulatory pull.** The [Cyberbeveiligingswet](https://www.rijksoverheid.nl/actueel/nieuws/2026/08/15/cyberbeveiligingswet-en-wet-weerbaarheid-kritieke-entiteiten-vanaf-vandaag-van-kracht) implements NIS2 and has applied since 15 August 2026 to essential and important entities in 18 sectors. They must register with the NCSC, take proportionate risk-management measures (zorgplicht), report significant incidents (meldplicht), and their boards must approve and oversee those measures. NIS2 also makes supply-chain security part of the duty of care, so in-scope companies push requirements down to their suppliers.

**Other pull factors.**

- ISO 27001 and SOC 2 audits ask for evidence of regular vulnerability management.
- Cyber insurers increasingly scan applicants and ask for external exposure data.
- Enterprise buyers send security questionnaires that ask "when was your last pentest?"
- DORA applies to financial entities and their ICT suppliers.

**Ideal customer profile (first 12 months).**

1. Dutch SaaS and scale-ups (20 to 200 staff) selling to enterprises or government.
2. NIS2 "important entities" with small IT teams: logistics, manufacturing, waste, food, digital providers.
3. Web and digital agencies that host many client sites (sold through the partner channel).

**Buyer:** CTO, IT manager or compliance/ISO officer. **Trigger events:** an upcoming audit, an enterprise deal blocked by a questionnaire, an insurance renewal, or a recent incident.

Market sizing is an open question for the first month: pull the count of Dutch companies with 20 to 500 staff in the target sectors from CBS/KvK data, and the number of entities registered under the Cbw once the NCSC publishes it.

## Offering

Three subscription tiers share one platform; the difference is coverage, scan frequency and human involvement.

| Tier | Price (ex. VAT) | Assets | Scanning | Human involvement | Best for |
| --- | --- | --- | --- | --- | --- |
| Essentials | €149/mo | 1 root domain, up to 25 hosts | Monthly full recon + scan, weekly new-asset check | Analyst confirms any critical before it is reported | Small SaaS, agencies' clients |
| Professional | €499/mo | 3 root domains, up to 150 hosts | Continuous monitoring, daily new-asset and new-CVE checks, on-demand retests | As Essentials, plus a quarterly 30-minute review call | Scale-ups, NIS2 important entities |
| Business | from €1,490/mo | 10+ domains, authenticated web app testing | Continuous, plus authenticated DAST on 2 apps | Annual manual pentest (3 days) included, named analyst | Companies with audit or enterprise-buyer pressure |

**Add-ons and services**

- Manual web/API pentest: from €4,500 for 3 days, scoped through the platform.
- Pentest attestation letter for customers and auditors: included in Professional and Business.
- Vulnerability disclosure (VDP) inbox: a hosted security.txt and triaged report inbox for the customer's own disclosure policy, €99/mo.
- Partner (white-label) pricing for MSPs and agencies: 25 to 35% margin on list price.

**What every report contains:** executive summary, risk trend versus last month, new and resolved findings, each finding with evidence, CVSS and an AI-adjusted real-world severity, fix steps for the detected stack, and a compliance mapping (ISO 27001 Annex A 8.8, NIS2 Art. 21, SOC 2 CC7.1).

## Competition

Fortivy's gap is the middle: more trustworthy and audit-ready than self-serve scanners, far cheaper and more continuous than manual pentest firms, and Dutch-language and NIS2-native.

| Company | Model | Price signal | Strength | Where Fortivy wins |
| --- | --- | --- | --- | --- |
| [Zerocopter](https://www.zerocopter.com/) (NL) | Vetted-hacker community: CVD, recon, pentesting, bug bounty | Quote-based | Dutch trust brand, human researcher network | Fixed monthly price, instant self-serve onboarding, AI report every month |
| [ScriptJacker](https://scriptjacker.in/) | Manual pentest firm: web, API, mobile, cloud, red team, LLM testing | Quote-based, scope call | Depth of manual testing | Continuous coverage between tests, a fraction of the cost |
| [Intruder](https://www.intruder.io/pricing) (UK) | Self-serve vulnerability scanning + AI analyst | Free tier; AI web app pentests from $3,500 | Polished product, free entry | EU/Dutch data residency, human-confirmed criticals, NIS2/Dutch reporting |
| [Detectify](https://detectify.com/pricing) (SE) | Attack surface monitoring + app scanning | Published tiers | Strong crowdsourced payloads | Plain-language reports for non-security buyers, attestation letters |
| Local MSPs / IT firms | Resell scanners, ad-hoc reports | Varies | Existing client relationships | Turn them into partners rather than competitors |

Defensibility comes from three things that compound: the triage dataset (every confirmed or rejected finding trains better severity and false-positive models), the partner channel, and trust signals (certifications, insurance, disclosure track record).

## Pricing and unit economics

Target gross margin is 75% or more on subscriptions; the main variable cost is analyst minutes, so triage quality drives margin directly. All figures below are planning estimates to be replaced with measured costs after the design-partner phase.

| Cost per customer per month (est.) | Essentials | Professional | Business |
| --- | --- | --- | --- |
| Servers, shared (app + scanner servers, EU) | €4 | €15 | €45 |
| LLM usage (triage + report) | €4 | €15 | €40 |
| Analyst time (at €60/h loaded) | 10 min = €10 | 30 min = €30 | 3 h = €180 |
| Mollie fees, email relay, off-site backups | €3 | €5 | €10 |
| Included manual pentest (amortised) | – | – | €300 |
| **Total cost** | **€21** | **€65** | **€575** |
| **Gross margin** | **86%** | **87%** | **61%** |

**Notes**

The platform runs on a lean, self-hosted stack (one Python app with SQLite, scanner servers, the Claude API, Mollie for payments), so fixed infrastructure costs stay around €100 to €200 a month for the first year; the per-customer server line above spreads that cost.

- Business tier margin is lower because of the included manual pentest; it pays for itself through upsell and retention, and its price floor should rise once demand is proven.
- Annual prepay at a 15% discount improves cash flow and cuts churn.
- Target CAC payback under 6 months; target logo churn under 2% per month.
- Lead-magnet free scans cost roughly €3 each in compute and tokens; cap them at one per verified domain.

## Go-to-market

Lead with a free, passive exposure check, convert through a verified free first scan, and scale through partners who already own the customer relationship.

1. **Free exposure check (passive only).** A visitor enters a domain; Fortivy runs only passive OSINT (certificate transparency, DNS, public breach and tech-fingerprint data), so no authorization is needed. The result is a teaser score with the count of findings by severity, gated behind email signup.
2. **Free first full scan.** After signup, the customer verifies domain ownership by DNS TXT record and e-signs the authorization. The first active scan and report are free; the paywall is on monthly continuity, retests and the attestation letter.
3. **Design partners (months 1 to 3).** Ten friendly companies from Sander's network get free Professional for 6 months in exchange for weekly feedback, a testimonial and a case study.
4. **Partner channel (from month 4).** MSPs, web agencies, hosting companies and ISO/NIS2 consultants resell or white-label Fortivy at 25 to 35% margin. An agency with 50 client sites is worth 50 Essentials subscriptions.
5. **Content and authority.** A monthly "Dutch exposure report" with anonymized aggregate statistics, NIS2 checklists in Dutch, talks at local meetups (OWASP Netherlands chapter, security conferences), and a public disclosure track record.
6. **Outbound, triggered.** Automated monitoring of signals such as new Cbw registrations, funding rounds and job posts for ISO officers feeds a short, personalized email sequence. Never scan a prospect's assets actively without their authorization; outbound only cites passive, public information.

**Funnel targets (assumptions):** 2,000 free checks per month by month 12, 10% sign up, 30% of signups verify and run a first scan, 25% of those convert to paid.

## Team and operations

Fortivy can run with one founder plus one part-time security analyst until about 50 customers, because the platform does onboarding, scanning, triage, reporting, billing and retests (see the automation blueprint).

| Role | When | Why |
| --- | --- | --- |
| Founder (Sander): product, engineering, sales | Day 1 | Builds the MVP and sells to design partners |
| Freelance OSCP-certified analyst, \~8 h/week | Month 2 | Confirms critical findings, signs off reports, credibility |
| Dutch ICT/privacy lawyer (retainer) | Month 1 | Reviews contracts, authorization flow and DPA |
| Accountant / bookkeeper | Month 1 | BV setup, VAT, Mollie reconciliation |
| Full-time security engineer/analyst | \~50 customers or €15k MRR | Manual pentests, analyst queue, detection templates |
| Partner/sales manager | \~€30k MRR | Runs the MSP and agency channel |
| Customer success (part-time) | \~150 customers | Onboarding calls for Business tier, renewals |

**Company setup:** a Dutch BV (private limited company) to separate liability, a KvK registration, a VAT number, a business bank account, and professional indemnity plus cyber liability insurance in place before the first active scan.

## Legal and trust foundations

Unauthorized intrusion into a computer system is a crime under Article 138ab of the Dutch Criminal Code (computervredebreuk), so written, verified authorization from the asset owner comes before every active scan, with no exceptions.

- **Ownership verification:** a DNS TXT record (or a file at /.well-known/) per root domain, re-checked before every scan. IP ranges need proof from the hosting provider or RIR records.
- **Signed authorization and scope agreement:** e-signed by someone with authority to bind the customer, listing assets, test types, time windows and emergency contacts.
- **Third-party hosting:** customers confirm their hosting/cloud provider's testing policy allows scanning; shared hosting and CDNs are excluded unless the provider permits.
- **Contracts:** terms of service, authorization and scope agreement, GDPR data processing agreement, privacy statement, responsible disclosure policy and partner agreement (see the contract templates doc). All need review by a Dutch lawyer.
- **Insurance:** professional indemnity (beroepsaansprakelijkheid) and cyber liability, with cover that explicitly includes security testing.
- **Data protection:** EU-only hosting, encryption at rest, findings retained 24 months by default, and secrets/credentials found during scans masked in reports.
- **Certifications roadmap:** analysts with OSCP in year 1; ISO 27001 for Fortivy itself in year 2; consider CCV Pentest certification (Dutch quality mark for pentest providers) once manual testing is a meaningful revenue line.
- **Own disclosure policy:** publish security.txt and a responsible disclosure policy for Fortivy's own systems from launch.

## Financial projection

```mermaid
xychart-beta
    title "Planned MRR grows to about €95k by month 24"
    x-axis "Month" [M1, M2, M3, M4, M5, M6, M7, M8, M9, M10, M11, M12, M13, M14, M15, M16, M17, M18, M19, M20, M21, M22, M23, M24]
    y-axis "MRR (€, planning assumption)" 0 --> 100000
    bar [0, 0, 0, 1500, 2736, 4312, 6240, 8532, 10880, 13608, 16728, 19920, 24864, 29920, 35432, 41064, 47168, 53400, 59760, 66612, 73232, 80352, 87608, 95000]
    line [15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000]
    line [30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000, 30000]
```

Bars: MRR = customers × blended ARPU. Lines: hiring thresholds, security engineer at €15k MRR and partner manager at €30k MRR. Month 12: €20k with 60 customers; month 24: €95k with 250 customers. Months 1 to 3 are free design partners with no revenue; blended ARPU rises from €300 to €380 as customers move up tiers.

| Month | Customers | ARPU (€) | MRR (€) |
| --- | --- | --- | --- |
| 4 | 5 | 300 | 1,500 |
| 6 | 14 | 308 | 4,312 |
| 9 | 34 | 320 | 10,880 |
| 12 | 60 | 332 | 19,920 |
| 15 | 103 | 344 | 35,432 |
| 18 | 150 | 356 | 53,400 |
| 21 | 199 | 368 | 73,232 |
| 24 | 250 | 380 | 95,000 |


The plan reaches about €20k MRR (€240k ARR) at month 12 and €95k MRR (€1.14M ARR) at month 24, with the dashed lines marking the MRR levels that fund each key hire. Manual pentest revenue comes on top and is not in the chart.

**Start-up costs (first 6 months, est.):** €8k to €15k for the BV, lawyer review of contracts, insurance, a freelance analyst and cloud costs. The plan assumes Sander self-funds until about month 9; a small angel or innovation-credit round (for example RVO's innovatiekrediet or a regional fund) is optional, not required.

## Roadmap

```mermaid
flowchart TB
    p1["<b>1 · Foundation</b> (month 0 to 1)<br/>Dutch BV, insurance, lawyer review of contracts, MVP build starts"]
    g0{{"Ready: insurance active, contracts reviewed,<br/>scope engine tested on own domains"}}
    p2["<b>2 · MVP and design partners</b> (month 1 to 3)<br/>Scanner, AI triage and monthly report live for 10 free design partners"]
    ga{{"<b>Gate A:</b> 8 of 10 partners rate reports useful ·<br/>zero safety incidents · false positives under 10%"}}
    p3["<b>3 · Paid launch</b> (month 4 to 6)<br/>Self-serve signup, e-signing, Mollie billing; Essentials and Professional on sale"]
    gb{{"Gate B: 20 paying customers · churn under 3% a month"}}
    p4["<b>4 · Partner channel and continuous monitoring</b> (month 7 to 12)<br/>Partner programme for MSPs and agencies, continuous monitoring, first full-time hire"]
    gc{{"Gate C: €15k MRR · 5 active partners"}}
    p5["<b>5 · Expand</b> (month 13 to 24)<br/>Business tier, manual pentests, ISO 27001 for Fortivy, first customers in Belgium and Germany"]

    p1 --> g0 --> p2 --> ga --> p3 --> gb --> p4 --> gc --> p5

    classDef key fill:#dbeafe,stroke:#2563eb,stroke-width:2px;
    class ga key
```

Each phase starts only when the gate above it is met; if Gate A fails, Fortivy stays free with design partners and iterates on report quality rather than pushing paid launch.

## Risks and mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| A scan hits an asset the customer does not own | Criminal and civil liability, reputational damage | DNS/file ownership proof per root domain, re-verified before each run; scope engine blocks anything out of scope; IPs need extra proof |
| A scan disrupts a customer's production system | Damages claim, churn | Non-destructive templates only by default, rate limits, time windows, one-click kill switch, liability cap in ToS, insurance |
| AI reports a false critical or misses one | Lost trust, liability | Human analyst confirms every critical/high before release; customer-facing "confidence" field; no warranty of completeness in ToS |
| LLM leaks customer data | GDPR breach | EU-hosted or zero-retention model endpoints, DPA with the model provider, no training on customer data, minimal data in prompts |
| Commodity competition (Intruder, free tools) | Price pressure | Win on Dutch/NIS2 focus, human-confirmed findings, attestation letters and the partner channel |
| Founder bandwidth | Slow growth, burnout | Automate everything in the blueprint first; freelance analyst from month 2 |
| Scanning infrastructure flagged as abusive by the cloud provider | Workers shut down | Tell the provider in advance, use a provider that permits security scanning, publish scanner IPs and a contact page |
| Regulation changes (Cbw sector rules, EU AI Act) | Compliance rework | Lawyer retainer, keep humans accountable for decisions, log AI decisions for audit |

## Sources

- [Rijksoverheid: Cyberbeveiligingswet and Wwke in force from 15 August 2026](https://www.rijksoverheid.nl/actueel/nieuws/2026/08/15/cyberbeveiligingswet-en-wet-weerbaarheid-kritieke-entiteiten-vanaf-vandaag-van-kracht)
- [KvK: Cyberbeveiligingswet guidance for businesses](https://www.kvk.nl/wetten-en-regels/cyberbeveiligingswet-zorg-dat-je-er-klaar-voor-bent/)
- [Kiwa: CCV Keurmerk Pentesten](https://www.kiwa.com/nl/nl/services/certificering/ccv-keurmerk-pentesten/)
- [Zerocopter](https://www.zerocopter.com/)
- [ScriptJacker](https://scriptjacker.in/)
- [Intruder pricing](https://www.intruder.io/pricing)
- [Detectify pricing](https://detectify.com/pricing)

Prices, costs and growth targets in this plan are planning assumptions, not sourced figures.
