# Fortivy business plan

> Source: this file was moved from the Claude Doc [Fortivy business plan](https://claude.ai/artifact/JQeEGURJmbzoGgGf2m2R85) on 2026-12-15. The repo copy is now the main version; edit it here.

Dec 13, 2026 · @Sander Hahn

## Summary

Fortivy sells continuous, AI-driven external security testing as a monthly subscription to European SMBs (small and medium-sized businesses) and scale-ups (young companies growing fast after the startup stage; both with 20 to 500 staff), starting in the Netherlands. Every customer gets verified-scope reconnaissance (mapping everything a company exposes to the internet, limited to assets it has proven it owns), vulnerability scanning, AI triage that removes false positives (triage: sorting findings by real risk; false positives: reported problems that turn out not to be real), and a plain-language monthly report they can hand to an auditor, insurer or customer.

- **Why now:** the Dutch Cyberbeveiligingswet (NIS2: the EU cybersecurity directive that this Dutch law puts into effect) took effect on 15 August 2026 and puts a duty of care and board accountability on thousands of organizations. Their suppliers feel the same pressure through security questionnaires.
- **Wedge (the narrow first offer that gets you into a market):** priced between a free scanner and a €10k+ manual pentest (penetration test: security experts try to break in, with permission), with the report quality of the latter. AI does recon, triage, reporting and retests; humans sign off on criticals and run optional manual tests.
- **Model:** self-serve (customers sign up and pay without talking to sales) SaaS tiers (SaaS: software as a service, rented online by subscription; tiers: price levels) from €149 to €1,490 per month, plus manual pentests and a partner channel through MSPs (partner channel: other companies selling it for you; MSPs: managed service providers, IT firms that run IT for other companies) and web agencies.
- **Targets (assumptions, to validate with design partners; design partners: the first friendly customers, who use the product free and help shape it):** 10 design partners by month 3. The original target of €20k MRR (monthly recurring revenue: subscription income per month) at month 12 and €95k at month 24 is the upper bound. The Base scenario reaches about €12k MRR at month 12 and €45k at month 24, and needs about €20k of cash (see Financial projection).
- **Operating principle:** every step that can run unattended does; humans stay on legal authorization edge cases, critical-finding confirmation, manual exploitation and customer escalations.

## Problem and market

SMBs need recurring proof of security but cannot afford recurring pentests. A single manual web pentest in the Netherlands typically costs €5k to €15k and is a snapshot that is stale within weeks.

**Regulatory pull.** The [Cyberbeveiligingswet](https://www.rijksoverheid.nl/actueel/nieuws/2026/08/15/cyberbeveiligingswet-en-wet-weerbaarheid-kritieke-entiteiten-vanaf-vandaag-van-kracht) implements NIS2 and has applied since 15 August 2026 to essential and important entities in 18 sectors. They must register with the NCSC, take proportionate risk-management measures (zorgplicht), report significant incidents (meldplicht), and their boards must approve and oversee those measures. NIS2 also makes supply-chain security part of the duty of care, so in-scope companies push requirements down to their suppliers.

**Other pull factors.**

- ISO 27001 (the international standard for managing information security) and SOC 2 (a US audit standard for how service companies protect customer data) audits ask for evidence of regular vulnerability management.
- Cyber insurers increasingly scan applicants and ask for external exposure data.
- Enterprise buyers send security questionnaires that ask "when was your last pentest?"
- DORA (the EU Digital Operational Resilience Act) applies to financial entities and their ICT suppliers.

**Ideal customer profile (first 12 months; the type of customer you target first).**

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
| Professional | €499/mo | 3 root domains, up to 150 hosts | Continuous monitoring, daily new-asset and new-CVE checks (CVE: a publicly registered known vulnerability with an ID number), on-demand retests (re-checking a finding after the customer says it is fixed) | As Essentials, plus a quarterly 30-minute review call | Scale-ups, NIS2 important entities |
| Business | from €1,490/mo | 10+ domains, authenticated web app testing | Continuous, plus authenticated DAST (dynamic application security testing: attacking a running web app while logged in) on 2 apps | Annual manual pentest (3 days) included, named analyst | Companies with audit or enterprise-buyer pressure |

**Add-ons and services**

- Manual web/API pentest: from €4,500 for 3 days, scoped through the platform.
- Pentest attestation letter (a signed letter confirming the test took place and what it found) for customers and auditors: included in Professional and Business.
- Vulnerability disclosure (VDP: a public policy that tells outsiders how to report security holes they find) inbox: a hosted security.txt (a standard file on a website that says where to report security issues) and triaged report inbox for the customer's own disclosure policy, €99/mo.
- Partner (white-label: resold under the partner's own brand) pricing for MSPs and agencies: 25 to 35% margin on list price.

**What every report contains:** executive summary, risk trend versus last month, new and resolved findings, each finding with evidence, CVSS (the standard 0 to 10 severity score) and an AI-adjusted real-world severity, fix steps for the detected stack, and a compliance mapping (ISO 27001 Annex A 8.8, NIS2 Art. 21, SOC 2 CC7.1).

## Competition

Fortivy's gap is the middle: more trustworthy and audit-ready than self-serve scanners, far cheaper and more continuous than manual pentest firms, and Dutch-language and NIS2-native.

| Company | Model | Price signal | Strength | Where Fortivy wins |
| --- | --- | --- | --- | --- |
| [Zerocopter](https://www.zerocopter.com/) (NL) | Vetted-hacker community: CVD, recon, pentesting, bug bounty (CVD: coordinated vulnerability disclosure, an agreed process for reporting and fixing found holes; bug bounty: paying outside hackers per valid bug) | Quote-based | Dutch trust brand, human researcher network | Fixed monthly price, instant self-serve onboarding, AI report every month |
| [ScriptJacker](https://scriptjacker.in/) | Manual pentest firm: web, API, mobile, cloud, red team, LLM testing | Quote-based, scope call | Depth of manual testing | Continuous coverage between tests, a fraction of the cost |
| [Intruder](https://www.intruder.io/pricing) (UK) | Self-serve vulnerability scanning + AI analyst | Free tier; AI web app pentests from $3,500 | Polished product, free entry | EU/Dutch data residency, human-confirmed criticals, NIS2/Dutch reporting |
| [Detectify](https://detectify.com/pricing) (SE) | Attack surface monitoring + app scanning | Published tiers | Strong crowdsourced payloads | Plain-language reports for non-security buyers, attestation letters |
| Local MSPs / IT firms | Resell scanners, ad-hoc reports | Varies | Existing client relationships | Turn them into partners rather than competitors |

Defensibility (how hard it is for competitors to copy you) comes from three things that compound: the triage dataset (every confirmed or rejected finding trains better severity and false-positive models), the partner channel, and trust signals (certifications, insurance, disclosure track record).

## Pricing and unit economics (revenue and cost per customer)

Target gross margin (the share of revenue left after the direct cost of serving the customer) is 75% or more on subscriptions; the main variable cost is analyst minutes, so triage quality drives margin directly. All figures below are planning estimates to be replaced with measured costs after the design-partner phase.

| Cost per customer per month (est.) | Essentials | Professional | Business |
| --- | --- | --- | --- |
| Servers, shared (app + scanner servers, EU) | €4 | €15 | €45 |
| LLM usage (triage + report; LLM: large language model, the AI) | €4 | €15 | €40 |
| Analyst time (at €60/h loaded; loaded: including taxes, overhead and idle time) | 10 min = €10 | 30 min = €30 | 3 h = €180 |
| Mollie fees, email relay, off-site backups | €3 | €5 | €10 |
| Included manual pentest (amortised: the yearly cost spread over 12 months) | – | – | €300 |
| **Total cost** | **€21** | **€65** | **€575** |
| **Gross margin** | **86%** | **87%** | **61%** |

**Notes**

The platform runs on a lean, self-hosted stack (one Python app with SQLite, scanner servers, the Claude API, Mollie for payments), so fixed infrastructure costs stay around €100 to €200 a month for the first year; the per-customer server line above spreads that cost.

- Business tier margin is lower because of the included manual pentest; it pays for itself through upsell (selling an existing customer a bigger plan or extra service) and retention (customers staying), and its price floor (the lowest price offered) should rise once demand is proven.
- Annual prepay (paying for a year up front) at a 15% discount improves cash flow and cuts churn (customers cancelling).
- Target CAC payback (CAC: customer acquisition cost, what it costs to win one customer; payback: the months of revenue needed to earn that back) under 6 months; target logo churn (the share of customers who cancel each month; customers are called logos because their logos end up on your website) under 2% per month.
- Lead-magnet free scans (lead magnet: a free offer that attracts potential customers) cost roughly €3 each in compute and tokens; cap them at one per verified domain.

## Go-to-market (how you reach and win customers)

Lead with a free, passive exposure check, convert through a verified free first scan, and scale through partners who already own the customer relationship.

1. **Free exposure check (passive only).** A visitor enters a domain; Fortivy runs only passive OSINT (certificate transparency, DNS, public breach and tech-fingerprint data), so no authorization is needed. OSINT is open-source intelligence: information anyone can find in public sources. Certificate transparency logs list every HTTPS certificate issued, which reveals subdomains. The result is a teaser score with the count of findings by severity, gated behind email signup.
2. **Free first full scan.** After signup, the customer verifies domain ownership by DNS TXT record and e-signs the authorization. The first active scan and report are free; the paywall (the point where the customer has to start paying) is on monthly continuity, retests and the attestation letter.
3. **Design partners (months 1 to 3).** Ten friendly companies from Sander's network get free Professional for 6 months in exchange for weekly feedback, a testimonial and a case study (testimonial: a quote recommending you; case study: a published story of how a customer used the product).
4. **Partner channel (from month 4).** MSPs, web agencies, hosting companies and ISO/NIS2 consultants resell or white-label Fortivy at 25 to 35% margin. An agency with 50 client sites is worth 50 Essentials subscriptions.
5. **Content and authority.** A monthly "Dutch exposure report" with anonymized aggregate statistics, NIS2 checklists in Dutch, talks at local meetups (OWASP Netherlands chapter, security conferences), and a public disclosure track record.
6. **Outbound, triggered.** (outbound: you contact prospects first, instead of waiting for them to find you; triggered: timed by events that signal a need) Automated monitoring of signals such as new Cbw registrations, funding rounds and job posts for ISO officers feeds a short, personalized email sequence. Never scan a prospect's assets actively without their authorization; outbound only cites passive, public information.

**Funnel targets (funnel: the steps from first visit to paying customer, with people dropping off at each step; assumptions):** in the Base scenario, 750 free checks per month by month 12 and 1,500 by month 24; 10% sign up, 30% of signups verify and run a first scan, 20% of those convert to paid. Partners and direct sales add the rest (see Financial projection).

## Team and operations

Fortivy can run with one founder plus one part-time security analyst until about 50 customers, because the platform does onboarding, scanning, triage, reporting, billing and retests (see the automation blueprint).

| Role | When | Why |
| --- | --- | --- |
| Founder (Sander): product, engineering, sales | Day 1 | Builds the MVP and sells to design partners |
| Freelance OSCP-certified (OSCP: a well-known hands-on pentesting certification) analyst, \~8 h/week | Month 2 | Confirms critical findings, signs off reports, credibility |
| Dutch ICT/privacy lawyer (retainer: a fixed monthly fee for being available) | Month 1 | Reviews contracts, authorization flow and DPA |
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

The original targets (60 customers and €20k MRR at month 12, 250 customers and €95k MRR at month 24) are the upper bound. Three driver-based scenarios below test them. The model is [finance/scenario_model.py](finance/scenario_model.py): change the inputs and run `python3 docs/finance/scenario_model.py` to regenerate the tables. Replace the inputs with measured values after Gate A (the first go/no-go checkpoint in the Roadmap: the next phase starts only when its gate is met).

```mermaid
xychart-beta
    title "MRR by scenario against the original target"
    x-axis "Month" [M1, M2, M3, M4, M5, M6, M7, M8, M9, M10, M11, M12, M13, M14, M15, M16, M17, M18, M19, M20, M21, M22, M23, M24]
    y-axis "MRR (€, planning assumption)" 0 --> 100000
    bar [0, 0, 0, 1500, 2736, 4312, 6240, 8532, 10880, 13608, 16728, 19920, 24864, 29920, 35432, 41064, 47168, 53400, 59760, 66612, 73232, 80352, 87608, 95000]
    line [0, 0, 0, 600, 1500, 2500, 7200, 8700, 10500, 12500, 14800, 17400, 20600, 23900, 27400, 30900, 34500, 38300, 42100, 46100, 50100, 54200, 58400, 62700]
    line [0, 0, 0, 600, 1200, 2000, 5400, 6500, 7700, 9100, 10600, 12300, 14500, 16800, 19200, 21700, 24300, 27000, 29800, 32700, 35700, 38800, 41900, 45100]
    line [0, 0, 0, 300, 600, 1000, 2800, 3200, 3600, 4000, 4500, 5000, 5600, 6300, 6900, 7600, 8300, 9000, 9700, 10400, 11200, 11900, 12700, 13400]
```

Bars: original target. Lines, top to bottom: High, Base, Low. The step at month 7 is the design partners starting to pay.

| Scenario | Customers M12 | MRR M12 | Customers M24 | MRR M24 | ARPU M24 | Lowest cumulative cash | Monthly result positive (incl. founder pay) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Low | 17 | €4,962 | 49 | €13,423 | €271 | −€47,237 (M19) | M20 |
| Base | 45 | €12,286 | 163 | €45,125 | €276 | −€20,257 (M6) | M11 |
| High | 63 | €17,368 | 223 | €62,723 | €282 | −€19,562 (M6) | M10 |

**What the model shows**

- **ARPU, not customer count, is the main gap to the original target.** High reaches close to the planned customer numbers but only €63k MRR at month 24, because blended ARPU (average revenue per user: the average monthly revenue per customer across all tiers) settles around €280 instead of rising to €380. Partner discounts, the Essentials-heavy partner mix and annual-prepay discounts all pull it down. Reaching €95k needs either more Business-tier customers or higher prices.
- **Base is the planning case.** It reaches Gate C (€15k MRR) around month 14, not month 12, and needs about €20k of cash before it turns positive.
- **Low still needs funding.** Cumulative cash bottoms out near −€47k at month 19, with no full-time hire in 24 months. If Gate B results point to Low, raise a small round or keep a side income rather than hiring.
- Manual pentest revenue is not in the model and comes on top.

**Inputs by scenario**

| Input | Low | Base | High |
| --- | --- | --- | --- |
| Free exposure checks per month, M12 → M24 | 300 → 600 | 750 → 1,500 | 1,200 → 2,000 |
| Check → signup → verified scan → paid | 8% · 25% · 15% | 10% · 30% · 20% | 10% · 30% · 20% |
| Direct sales from network and outbound, per month | 1 | 1.5 | 1.5 |
| Design partners converting to paid Professional at month 7 | 3 of 10 | 5 of 10 | 7 of 10 |
| Active partners, M12 → M24 | 2 → 4 | 3 → 8 | 4 → 8 |
| New customers per partner per month | 0.5 | 0.75 | 0.75 |
| Monthly logo churn | 4% | 3% | 2% |
| Revenue on annual prepay (15% discount) | 20% | 25% | 30% |

Shared assumptions: paid launch in month 4, partners from month 7, Business tier from month 13. Direct customers split 60% Essentials and 40% Professional, then 55/40/5 once Business is on sale. Partner customers split 80% Essentials and 20% Professional, and Fortivy keeps 70% of list price. Variable costs per customer are those in the unit economics table.

**Costs**

| Cost | Amount (est.) | From |
| --- | --- | --- |
| BV setup and lawyer review of the contract set | €8,500 one-off | Month 1 |
| Infrastructure | €150/mo | Month 1 |
| Lawyer retainer | €300/mo | Month 1 |
| Accountant | €250/mo | Month 1 |
| Professional indemnity and cyber insurance | €400/mo | Month 1 |
| Tools and SaaS (incl. Lettermint, Proton Mail) | €200/mo | Month 1 |
| Freelance analyst minimum (hours beyond it are in variable costs) | €1,000/mo | Month 2 until the first hire |
| Marketing | €750/mo | Month 4 |
| Founder pay (employer cost) | €5,000/mo | Month 10 |
| Security engineer | €8,000/mo | MRR ≥ €15k |
| Partner manager | €7,000/mo | MRR ≥ €30k |
| Customer success (part-time) | €3,000/mo | 150 customers |

Cumulative cash counts no founder pay for months 1 to 9, so Sander's own living costs for that period come on top. Start-up costs are higher than the earlier €8k to €15k estimate: the Base case needs about €20k in the business by month 6. RVO's innovatiekrediet or a regional fund remain options.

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
| A scan disrupts a customer's production system | Damages claim, churn | Non-destructive templates only by default, rate limits (caps on how many requests are sent per second), time windows, one-click kill switch (a button that stops all scanning at once), liability cap in ToS, insurance |
| AI reports a false critical or misses one | Lost trust, liability | Human analyst confirms every critical/high before release; customer-facing "confidence" field; no warranty of completeness in ToS |
| LLM leaks customer data | GDPR breach | EU-hosted or zero-retention model endpoints (AI services that do not store what you send them), DPA with the model provider, no training on customer data, minimal data in prompts |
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
