# Fortivy automation blueprint

> Source: this file was moved from the Claude Doc [Fortivy automation blueprint](https://claude.ai/artifact/LcgXFsfNKihVWHj2hqJtum) on 2026-12-15. The repo copy is now the main version; edit it here.

Dec 13, 2026 · @Sander Hahn

## Summary

Fortivy's whole customer lifecycle runs on the platform without staff, from the free check to renewal, except for five human gates. Those gates sit where a wrong automated decision would be illegal, harmful to a customer, or damaging to trust.

**Fully automated:** lead capture, signup (lead: a potential customer; capture: getting their contact details), domain verification, contract acceptance and e-signing, payment and invoicing, scheduling, recon, scanning, AI triage of low and medium findings (triage: sorting findings by real risk), report generation and delivery, retests, dunning (automatically chasing failed or late payments), renewal reminders, offboarding and data deletion.

**Human gates (target: under 20 minutes per customer per month)**

1. Critical and high findings, and any finding the AI is unsure about, before they reach a report.
2. Scope exceptions: IP ranges, shared hosting, CDNs and partner-signed authorizations.
3. Safety incidents: a customer complaint, a kill-switch use or an abuse report.
4. Evidence of an existing compromise or illegal content found during a scan.
5. Anything outside the standard product: manual pentests, custom contracts, disputes.

The design rule is that automation may always stop or narrow testing on its own, but only a human may widen it.

## End-to-end flow

```mermaid
flowchart TB
    s1["1 Free exposure check (passive only)"] --> s2["2 Signup, KvK and VAT check"]
    s2 --> s3["3 Domain verification"]
    s3 --> s4["4 Contracts and e-signature"]
    s4 --> s5["5 Payment and invoicing"]
    s5 --> s6["6 Pre-flight, recon and scanning"]
    s6 --> s7["7 AI triage"]
    s7 --> s8["8 Report delivery"]
    s8 --> s9["9 Retests and new-asset alerts"]
    s9 -- monthly cycle --> s6
    s9 --> s10["10 Renewal, dunning, offboarding"]
    s10 --> s11["11 Support assistant"]

    g2["Gate 2 · Scope exceptions<br/><small>IP ranges, CDNs, partner signatures</small>"] -.-> s3
    g3["Gate 3 · Safety incidents<br/><small>kill switch used, abuse reports</small>"] -.-> s6
    g4["Gate 4 · Compromise found<br/><small>existing breach or illegal content</small>"] -.-> s6
    g1["Gate 1 · Finding confirmation<br/><small>criticals, highs, low AI confidence</small>"] -.-> s7
    g5["Gate 5 · Non-standard requests<br/><small>pentests, disputes, custom contracts</small>"] -.-> s11

    classDef gate fill:#dbeafe,stroke:#2563eb,stroke-width:2px;
    class g1,g2,g3,g4,g5 gate
```

White boxes run on the platform without staff; blue boxes are the human gates in the analyst console. Stages 6 to 9 repeat every month.

A gate only receives work when its trigger fires; on a normal month, a customer with no critical findings passes through every stage without anyone at Fortivy touching it.

## Stage by stage

| Stage | What the platform does on its own | Trigger | Human gate |
| --- | --- | --- | --- |
| 1. Lead capture | Passive free exposure check (CT logs, DNS, tech fingerprint, breach data); scores and teaser report; email capture; adds lead to CRM (customer relationship management: the system that tracks leads and customers) with a lead score (a number for how likely a lead is to buy) | Visitor enters a domain | None (passive only, no packets to the target) |
| 2. Nurture (regular, useful emails that keep a lead interested until they are ready to buy) | Email sequence tailored to findings and sector (e.g. NIS2 sector), invitation to a free first scan | Lead captured | None |
| 3. Signup | Account, organization, 2FA, KvK and VAT lookup and validation | Visitor signs up | None |
| 4. Domain verification | Issues DNS TXT token, polls DNS every 5 minutes for 72 hours, emails reminders, marks verified | Domain added | IP ranges, CDNs and shared hosting go to gate 2 |
| 5. Contracts | Click-accept of terms, DPA and privacy statement; generates the Authorization and Scope Agreement from verified data; email-verified e-signature; stores signed PDF, hash and audit trail | Domain verified | Partner signing for an end client goes to gate 2 |
| 6. Payment | Mollie checkout and recurring payments (iDEAL, SEPA Direct Debit, card), VAT calculated in the app including reverse charge for EU B2B (business to business), PDF invoices, plan limits | Plan chosen or free trial ends | None |
| 7. Scheduling | Books monthly runs in the customer's time window; spreads load across workers | Authorization signed and plan active | None |
| 8. Pre-flight | Re-verifies DNS token, authorization validity, payment status, time window; aborts and notifies on any failure | Every run | None |
| 9. Recon and scanning | Passive then active discovery, scope check per request, non-intrusive templates, back-off on errors | Pre-flight passed | Kill switch is always available to customer and admin |
| 10. Triage | Dedupe, false-positive filter, severity adjustment, fix guidance, confidence score | Scan finished | Criticals, highs and confidence under 0.8 go to gate 1 |
| 11. Reporting | Builds web and PDF report in Dutch or English, executive summary, trend, compliance mapping; emails and posts to Slack/Teams | Triage done and gate 1 cleared | Reports containing criticals need analyst approval (gate 1) |
| 12. Remediation | Customer marks findings fixed or accepted risk; reminders for open criticals after 7 and 14 days | Report published | None |
| 13. Retest | Runs only the relevant checks; closes or reopens with evidence | Finding marked fixed | Inconclusive results go to gate 1 |
| 14. New-asset alerts | Flags new subdomains and services between runs (Professional and up); auto-adds them to scope only if under a verified root | Daily discovery | Anything outside verified roots goes to gate 2 |
| 15. Billing operations | Renewals, failed-payment retries and dunning emails, plan upgrades when limits are hit, annual-plan offers | Mollie webhooks | None |
| 16. Customer success | Health score from logins, open criticals and retests; check-in emails; churn-risk alert (churn: customers cancelling) to Sander | Weekly | Churn-risk accounts get a human call (optional) |
| 17. Renewal of authorization | Asks the signer to reconfirm scope 30 days before expiry; pauses scanning if not reconfirmed | 11 months after signature | None |
| 18. Offboarding | Stops all testing, offers report export for 30 days, deletes data per the DPA, sends deletion confirmation | Cancellation or non-payment | None |
| 19. Support | AI assistant answers product and report questions from docs and the customer's own findings | Customer message | Escalates disputes, billing problems and anything about scope to gate 5 |

## Human-in-the-loop gates

Each gate is a queue in the analyst console with a response target; the platform pages the on-duty person when a target is at risk.

| Gate | What lands in the queue | Why a human | Who | Response target |
| --- | --- | --- | --- | --- |
| 1. Finding confirmation | Critical and high findings, AI confidence under 0.8, inconclusive retests, any report with a critical | A false critical damages trust; a missed one creates liability | Security analyst (OSCP or equivalent) | Criticals: 4 business hours. Others: before the report date |
| 2. Scope exceptions | IP ranges, CDN or shared-hosting assets, partner-signed authorizations, assets outside verified roots | Widening scope is the one step that can make testing illegal | Sander or analyst, with written reasoning logged | 2 business days |
| 3. Safety incidents | Customer reports disruption, kill switch used, abuse complaint to scanner IPs, cloud-provider notice | Needs judgment, apology and root-cause analysis | Sander | Acknowledge within 1 hour during business hours |
| 4. Compromise or illegal content | Signs of an existing breach (web shells, defacement, leaked data), child sexual abuse material or other illegal content | Legal duties and evidence handling; must not be investigated further by automation | Sander + lawyer on call | Notify customer within 4 hours; illegal content per legal advice |
| 5. Non-standard requests | Manual pentests, custom contracts, disputes, refunds above a threshold, regulator or police requests | Commercial and legal judgment | Sander | 2 business days |

**What humans never need to do:** onboarding calls (calls to set up a new customer), sending contracts, chasing signatures, invoicing, scheduling scans, writing reports, chasing retests, or deleting data. If any of these shows up as manual work, it is a bug in the platform.

**Learning loop:** every gate-1 decision (confirm, downgrade, reject as false positive; false positive: a reported problem that turns out not to be real) is stored as labelled data. Each month, compare AI verdicts with analyst decisions and raise the auto-release threshold only for categories where the AI matched the analyst at least 98% of the time over 100 or more cases.

## Safety automation

Safety controls are code paths that run on every request, so they never depend on someone remembering a step.

- **Scope enforcement in the worker:** each outgoing request resolves its target and checks it against the signed scope version; a miss drops the request and raises an alert. DNS answers that point outside verified ranges (for example a CNAME to a SaaS provider) are not followed for active testing.
- **Authorization as a hard dependency:** no valid, unexpired, unrevoked authorization means the scheduler cannot create a job.
- **Continuous verification:** the DNS token is checked before every run; if it disappears, scanning pauses and the customer is asked to re-verify.
- **Kill switches:** customer "stop all testing" button, per-customer admin switch and a global switch. All stop workers within 60 seconds and are logged.
- **Adaptive rate limiting:** default 10 requests per second per host, halved on errors or latency increases, paused after repeated 5xx responses.
- **Template allow-list:** only reviewed, non-intrusive templates may run; new community templates are quarantined until reviewed.
- **Prompt-injection defence:** content from scanned sites never reaches a model as instructions, and model output cannot change scope, schedules or templates.
- **Abuse handling:** a public page lists scanner IPs and a contact form; abuse reports are matched automatically to the scan job and customer, and open gate 3.
- **Tamper-evident audit log:** authorizations, scope versions, jobs, kill-switch events and gate decisions are append-only, with hashes chained daily.

## Services: built in and external

Fortivy self-hosts nearly everything on a lean stack: one Python app (FastAPI, Jinja and htmx) with a SQLite database and a SQLite-backed job queue, plus scanner servers. Only payments, email (Lettermint for the app, Proton Mail for people) and the LLM stay external.

| Need | Built in or external | Automates |
| --- | --- | --- |
| Payments and subscriptions | External: Mollie (iDEAL, SEPA Direct Debit, cards, recurring payments) | Checkout, recurring charges, failed-payment retries |
| VAT and invoices | Built in: VAT rules in the app (21% NL, reverse charge for VIES-verified EU businesses) and PDF invoices | Correct invoices without an extra tax service |
| E-signatures | Built in: click-to-accept with logged signature and audit trail | Terms, DPA, authorization and partner agreements |
| Company data | External lookups: KvK API and EU VIES VAT check | Validates customer and signer company details at signup |
| Authentication | Built in: passkeys, or password plus TOTP | Login security, password resets |
| Job queue and scheduling | Built in: Huey on SQLite | Monthly runs, retests, reminders, dunning emails |
| Transactional and nurture email | External: Lettermint (EU) via its API; sequences sent by the app | Verification reminders, reports, dunning, nurture |
| Inbound email | External: Lettermint inbound on `in.fortivy.com`, delivered to the app as signed webhooks; security@ and privacy@ are Proton Mail mailboxes | Customer replies to reports and reminders land on the right account and ticket |
| CRM | Built in at first: a leads table and simple pipeline view in the admin console | Lead scoring, partner deal registration |
| AI | External: Claude API behind one interface, open model via Ollama as fallback | Triage, report writing, support assistant |
| Backups | Built in: Litestream streams SQLite to encrypted off-site EU storage | Point-in-time recovery |
| Secrets | Built in: SOPS-encrypted env files | No secrets service |
| Bookkeeping | External: Dutch accounting software, fed by a monthly export of Mollie payouts and invoices | Reconciliation, VAT returns |
| Monitoring and alerting | Lightweight uptime and error alerts (self-hosted or a free tier) | Platform health, gate response targets |
| Threat intelligence feeds | Public feeds: CISA KEV, FIRST EPSS, NVD (KEV: US list of vulnerabilities known to be exploited; EPSS: likelihood a vulnerability gets exploited soon; NVD: the US database of all registered vulnerabilities) | Severity context and new-CVE checks (CVE: a publicly registered known vulnerability) against the asset inventory |

## Operating metrics to watch

A weekly automated digest to Sander shows these numbers against target; anything red links to the queue or account behind it.

| Metric | Target | Why it matters |
| --- | --- | --- |
| Analyst minutes per customer per month | Under 20 (Essentials under 10) | The main driver of gross margin (the share of revenue left after the direct cost of serving customers) |
| Share of findings auto-released without review | Rising monthly, never for criticals | Shows the AI is earning trust |
| False-positive rate in published reports | Under 5% | Customer trust |
| Gate 1 criticals reviewed within 4 business hours | 100% | Customers act on criticals fast |
| Signup to first report, median | Under 24 hours | Activation and conversion |
| Domain verification completion | Over 70% of signups | The largest expected funnel drop (funnel: the steps from first visit to paying customer) |
| Out-of-scope requests blocked by the scope engine | Monitored; any spike investigated | Early warning of a scope bug |
| Safety incidents | 0 | Legal and reputational risk |
| Findings fixed within 30 days | Over 50% | Proof the product creates value; retention |
| Monthly logo churn (the share of customers who cancel each month; customers are called logos) | Under 2% | Revenue durability |
| Manual tasks logged outside the gates | 0 | Each one is an automation bug |
