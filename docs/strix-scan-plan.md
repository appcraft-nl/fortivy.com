# Strix scan plan for own domains (starting with appcraft.nl)

> Source: this file was moved from the Claude Doc [Strix scan plan for own domains](https://claude.ai/artifact/Lz57HfajuFSNQXQkv9JHKs) on 2026-12-15. The repo copy is now the main version; edit it here.

Dec 15, 2026 @Sander Hahn

## Goal and summary

Scan appcraft.nl with [Strix](https://github.com/usestrix/strix) as Fortivy's first real target. The run proves the pipeline end to end, measures what an AI run really costs per domain, and produces the first sample Fortivy report. After that, the same steps repeat for Sander's other domains.

A security researcher can also run the engagement by hand (see the manual workflow section), which needs no AI model. The work runs in five gated steps: written scope and permissions, a lab setup, passive recon only, active Strix runs under hard limits, then cost review and the sample report. No packet goes to appcraft.nl until Sander signs off on the scope sheet (gate G1), and no active test runs until gate G2.

Strix runs on `inceptron/zai-org/GLM-5.3-Flash` through the [orq.ai](https://docs.orq.ai/docs/ai-gateway/features/openai-compatible-api.md) AI gateway. This avoids the block that Anthropic's generally available Claude models place on most offensive cyber work. A Claude run is optional and needs Anthropic's [Cyber Verification Program](https://anthropic.com/news/cyber-verification-program) (CVP) first.

## Authorization and scope

Owning appcraft.nl covers the domain, but not every server behind it. Each host must be checked for who runs it, and third-party hosts need their own permission or stay out of scope.

1. **Prove ownership.** Export the SIDN registration record for appcraft.nl and keep it in the engagement folder. Add a DNS TXT record such as `fortivy-verify=<token>`, the same check Fortivy will ask clients for.
2. **Fill the scope sheet** using the [Authorization & Scope template](contracts/authorization-and-scope.md). Sander signs it as both client and tester, so the flow gets a real trial run.
3. **Map each host to its operator** after passive recon (Phase 1). Every host gets one row in the table below.
4. **Check each provider's testing policy** and file a notice where one is required. Hosts whose provider forbids testing, or whose policy is unclear, stay passive-only.
5. **Gate G1:** Sander approves the final host list. Only listed hosts reach the egress allowlist.

| Host type | Typical operator | Active testing allowed? | Action |
| --- | --- | --- | --- |
| VPS or dedicated server Sander runs | Sander, on a hosting provider | Usually yes; check the provider's AUP | Read the AUP, then notify abuse@ if it asks |
| AWS, Azure or GCP | Cloud provider | Yes, for most services, under their pentest policy | Follow the policy, no DoS, no attacks on the provider's own infrastructure |
| CDN or WAF in front (such as Cloudflare) | CDN | Test the origin through the CDN at low rates only | Allowlist the scanner IP in the WAF so blocks don't skew results |
| Managed hosting, site builder or SaaS (shared hosting, Webflow, Shopify, a mail provider) | Third party | Often no, or only under their bug bounty | Passive only unless written permission exists |
| Client demos and shares hosted on appcraft.nl | Sander, but clients' content | Yes, but client data is involved | Keep out of the first run, or use only test shares holding no client data |
| Subdomains pointing to services no longer in use | Unknown | No | Report them as a takeover risk, never probe them |

Set the rules of engagement in writing: test window (for example weekdays 20:00–23:00 CET), one fixed source IP, a stop contact (Sander's phone), and a kill switch (`docker stop` plus closing the egress allowlist).

## Setup

Strix runs on one EU scan server, inside Docker, behind Fortivy's own scope-enforcing egress proxy. The server is separate from the Fortivy app servers.

**Scan host**

- One EU VPS (4 vCPU, 8 GB RAM) with a fixed IPv4 address, used only for scanning. This is the address given to providers and allowlisted in any WAF.
- Docker plus Strix, installed with `pipx install strix-agent` and pinned to one version. Record the version and the sandbox image digest in every run log. The sandbox image is pulled on the first run.
- The only route out is the egress proxy: a Squid or mitmproxy allowlist of the G1 hosts, plus the orq.ai endpoint (my.orq.ai). Everything else is dropped by the firewall (nftables). This is the hard scope boundary, because Strix's `--instruction` scoping is advice to the agent, not enforcement.
- Rate limit at the proxy: at most 5 requests per second per host to start with, plus a global cap.

**LLM backend**

| Option | Setting | Use in this plan |
| --- | --- | --- |
| GLM-5.3-Flash through orq.ai | `STRIX_LLM=openai/inceptron/zai-org/GLM-5.3-Flash`, `LLM_API_BASE=https://my.orq.ai/v3/router`, `LLM_API_KEY=<orq.ai key>` | Main engine for every run |
| Ollama on an EU GPU server | `STRIX_LLM=ollama/<model>`, `LLM_API_BASE=http://<host>:11434` | Fallback, plus one comparison run on the same target |
| Claude API (optional) | `STRIX_LLM=anthropic/claude-sonnet-5-5` | One comparison run, only after CVP is approved |

- The first `openai/` in `STRIX_LLM` tells Strix to use its OpenAI-style client. The rest is orq.ai's model id. Check the exact id on orq.ai's model page, then test it with run R0 before going live.
- orq.ai supports tool calling and streaming on `/chat/completions`, which Strix needs. Reasoning models fail on tool calls there unless reasoning is turned off. If GLM-5.3-Flash returns a 400 on tool calls, that is the first thing to check.
- Create a separate orq.ai project and API key for scanning, with a budget limit, so cost can be read per run.
- Scan traffic and findings pass through orq.ai to Inceptron, the provider serving the model. For appcraft.nl this is Sander's own data. For clients, both must be named in the DPA, with their hosting region and retention terms.

**Caido**

Strix's sandbox includes the [Caido](https://caido.io/blog/2026-06-01-strix-partner/) proxy. Caido's announcement says only that Basic is "free forever" and gives no commercial terms. Running scans on Sander's own domains needs no answer yet. Before any paid client scan, get written terms from Caido or replace the proxy.

## Phase 1: passive recon

Phase 1 builds the asset list without sending a single request to appcraft.nl's own servers. Its output is the host table that Sander approves at G1. It uses Fortivy's standard ProjectDiscovery tools, not Strix, so it can run before CVP is approved.

1. **Subdomains:** `subfinder -d appcraft.nl` using passive sources only, plus certificate transparency logs (crt.sh).
2. **DNS:** `dnsx` for A, AAAA, CNAME, MX, TXT, NS and CAA records. These queries go to public resolvers, not to appcraft.nl's web servers.
3. **Hosting:** ASN and owner lookup for every IP (`asnmap`, WHOIS), to fill in the operator column of the scope table.
4. **Mail and domain hygiene:** SPF, DKIM selectors, DMARC policy, DNSSEC, MTA-STS. These go straight into the report as low-effort findings.
5. **Dangling records:** CNAMEs pointing to unclaimed services, flagged as a takeover risk.
6. **History:** Wayback Machine URLs for old paths and parameters, used later as Strix hints.

The output is one JSON file of assets, each tagged with its operator, IP, ASN and proposed status (active, passive-only or excluded). This is the input both for G1 and for the report's asset inventory.

## Phase 2: active Strix runs

Active runs step up one level at a time, and each step needs a clean previous run. They start only after gate G2: Sander has approved the host list, the orq.ai key passed run R0, and the egress proxy has been checked by trying to reach a host that is not on the list.

| Run | Target | Strix mode | Allowed actions | Time cap | Spend cap |
| --- | --- | --- | --- | --- | --- |
| R0 dry run | Local staging copy of the site, or [OWASP Juice Shop](https://github.com/juice-shop/juice-shop) | `--scan-mode quick` | Everything | 15 min | EUR 3 |
| R1 | Main www host | `quick` | GET, HEAD and OPTIONS only, enforced at the proxy | 15 min | EUR 3 |
| R2 | All G1 hosts | `standard` | GET, HEAD and OPTIONS only | 45 min | EUR 10 |
| R3 (optional) | One chosen host, inside the test window | `standard` | POST to known forms, no deletes, no account changes | 45 min | EUR 10 |

Each run is started the same way:

```
strix -n --target https://www.appcraft.nl --scan-mode quick \
  --instruction "Only test hosts in scope.txt. Verify only, no destructive actions, no brute force, no DoS, max 5 req/s. Stop on any sign of real user data." \
  --output-dir runs/2026-12-R1
```

**Safety limits, enforced outside the agent**

- Host allowlist and HTTP method filter at the egress proxy. The agent cannot widen either.
- A rate limit per host and a global cap at the proxy.
- Wall-clock limit through `timeout`, with the container killed at the cap.
- Budget limit on the scan project's orq.ai API key.
- A watcher that stops the run on 5xx bursts (more than 20 per minute) or on any request outside the allowlist.
- No brute force or credential stuffing, and no tests against mail, DNS or hosting control panels.
- Uptime monitoring on the site during each run. If the site degrades, the run stops and the cause is written down.

## Manual workflow for a security researcher

A human researcher can run the whole engagement by hand, with Strix as an optional helper rather than the engine. This route needs no AI model, so it can start as soon as G1 is signed. It reuses the same scope sheet, scan server, egress proxy and report template as the AI route, so the two results can be compared.

**Before testing**

- [ ] Signed authorization letter from Sander (the owner) naming the researcher, the G1 hosts, the test window, the source IP and the allowed actions. Use the [Authorization & Scope template](contracts/authorization-and-scope.md).
- [ ] NDA, plus the researcher's professional liability insurance if they are external.
- [ ] Notices filed with the hosting providers that require them (see the scope table).
- [ ] Researcher works from the scan server or a VPN through it, so all traffic leaves from the one known IP and passes the egress allowlist.
- [ ] A stop contact and a kill switch agreed, as in the rules of engagement.

**Testing steps**, following the [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) (WSTG). The WSTG IDs below let findings map straight into the report.

| Step | What the researcher does | Tools | WSTG area |
| --- | --- | --- | --- |
| 1. Passive recon | Review the Phase 1 asset JSON, add OSINT (GitHub code search, leaked credentials in public breach data, job ads naming the tech stack) | subfinder, crt.sh, Wayback, GitHub search | INFO |
| 2. Light active mapping | Confirm live hosts, ports and tech stack at low rate | `httpx`, `nmap -sV --top-ports 1000 -T2`, `whatweb` | INFO, CONF |
| 3. Crawl and map the app | Browse every page by hand through the proxy, then crawl. List the endpoints, parameters, forms, APIs and roles | Burp Suite or [OWASP ZAP](https://www.zaproxy.org/), `katana` | INFO-06, INFO-07 |
| 4. Configuration and TLS | Security headers, TLS setup, exposed files (`.git`, backups, `.env`), admin panels, error pages, CORS | `testssl.sh`, `nuclei` with safe templates, manual checks | CONF, CRYP |
| 5. Authentication and sessions | Login, password reset, MFA, cookie flags, session expiry, logout. No brute force; a few tries with test accounts only | Proxy, test accounts | ATHN, SESS |
| 6. Authorization | Change object IDs and roles between two test accounts (IDOR), check forced browsing and admin functions | Proxy, Autorize-style replay | ATHZ |
| 7. Input handling | XSS, SQL and template injection, SSRF, open redirects, file upload, on every parameter from step 3. Proofs of concept stay harmless (`alert`, `sleep`, a callback to the researcher's own server) | Proxy repeater, `sqlmap --risk=1 --level=1` only on a confirmed suspect | INPV |
| 8. Business logic and client side | Workflow abuse, price or quantity tampering on demo flows, DOM XSS, client-side secrets | Browser dev tools, proxy | BUSL, CLNT |
| 9. Optional Strix second opinion | Point Strix at one endpoint or finding with `--instruction` to look for missed variants. A human confirms every result | Strix with GLM-5.3-Flash through orq.ai | Any |
| 10. Evidence and reporting | For each finding: request and response, screenshot, steps to reproduce, CVSS 4.0, fix advice. Load it into Fortivy's finding table | Proxy export, report template | REPT |

**Rules during testing**

- Stay inside the G1 host list and the test window. Anything outside it found by accident is written down, not tested.
- Stop and call Sander at once on real personal data, client data from the demo platform, or signs of an earlier compromise. This is human gate 4 in the MVP spec.
- No DoS, no brute force, no changes to or deletion of real data, no social engineering, and no tests on mail or hosting control panels unless written into scope.
- Keep a timestamped log of what was tested and when, so any alert on the site can be matched to a test.

**Time estimate**

A small site like appcraft.nl takes a researcher about 2–4 days: half a day of recon and mapping, 1–2 days of testing, and 1 day of evidence and reporting. Log these hours in the cost CSV next to the AI runs, so Fortivy can price a human-led tier.

## Cost measurement

The goal is a measured cost per domain per month, set against Fortivy's budget of EUR 4–15 per client per month for AI runs. The [Strix FAQ](https://www.mintlify.com/usestrix/strix/resources/faq) estimates USD 0.50–2 for a quick scan, USD 2–8 for standard and USD 5–20 for deep. These are the provider's own numbers; this plan measures them on a real site.

For every run, log these fields in one CSV:

| Field | Source |
| --- | --- |
| Input, output and cached tokens | orq.ai usage and cost logs for the scan project, filtered by run time |
| Cost in EUR | Tokens times the list price on the run date |
| Wall-clock time and number of HTTP requests | `timeout` and the egress proxy logs |
| Hosts and endpoints covered | Proxy logs and Strix `findings.json` |
| Raw findings, confirmed findings and false positives | Analyst review |
| Cost per confirmed finding | Computed |
| Ollama runs: GPU hours times the hourly rate | GPU server billing |

Run R1 and R2 on GLM-5.3-Flash through orq.ai, then once on Ollama, on the same target in the same week. That gives two numbers each for cost, findings and false positives. Add a Claude run later if CVP is approved. A monthly Fortivy cycle is likely one standard run per domain plus quick reruns to retest fixes, so the target to beat is EUR 15 for that whole cycle.

## Turning results into a sample Fortivy report

The raw Strix output never goes to a client directly. Each finding passes the analyst gate first, and the sample report is built from confirmed findings only.

1. **Import:** Strix writes `findings.json`, `report.md`, `report.html` and logs to `strix_runs/<run>/`. A small importer maps each finding into Fortivy's finding table (asset, title, severity, evidence, proof-of-concept request, first seen).
2. **Merge:** combine the Phase 1 hygiene findings and the nuclei template results with the Strix findings, and remove duplicates by asset, CWE and endpoint.
3. **Analyst gate:** Sander re-runs each proof of concept by hand and marks it confirmed, false positive or accepted risk. The false-positive rate goes into the cost CSV.
4. **Score:** CVSS 4.0 per finding, plus a plain-language business impact line in Dutch and English.
5. **Render** the monthly report template: an executive summary with a score and trend, the asset inventory, findings by severity with fix steps, a retest status column, and an appendix on method and scope.
6. **Anonymize the sample:** copy it as "Example BV" with hosts and IPs changed, for use on the website and in sales calls. The real version stays private.

Fix real findings on appcraft.nl before the sample is published, and re-run R1 to show the retest flow in the report.

## Order of work, approvals and open questions

The whole plan fits into two to three weeks. Everything up to G1 can start now.

1. Week 1: create the orq.ai scan project and key, prove domain ownership, set up the scan server and egress proxy, run Phase 1.
2. Week 1: **G1**, Sander approves the host list and the rules of engagement.
3. Week 1: run R0 against the local lab target to check that GLM-5.3-Flash works with Strix through orq.ai.
4. Week 2: **G2**, Sander approves the first active run. Then run R1 and R2, plus the Ollama comparison.
5. Week 2–3: analyst review, cost CSV, sample report, fixes and retest.

**Approvals needed from Sander**

- [ ] OK to run Phase 1 passive recon on appcraft.nl
- [ ] G1: final host list and rules of engagement
- [ ] G2: first active Strix run (R1)
- [ ] R3: any test beyond GET, HEAD and OPTIONS (for the manual workflow too)

**Open questions**

- Where is appcraft.nl hosted, and which subdomains belong to a third party (site builder, mail, the client demo platform)?
- Where does Inceptron host GLM-5.3-Flash, and what are its and orq.ai's data retention terms? Both go into the DPA before client scans. Is a Flash model strong enough, or does R2 show a need for a larger model?
- Caido's commercial terms, which must be settled before the first paid client.
- Which Ollama model and GPU server should be used for the fallback comparison?
- Which of Sander's other domains come next?

## Sources

- [Strix README](https://github.com/usestrix/strix), opened 2026-12-15
- [Strix FAQ: scan modes, costs, output files](https://www.mintlify.com/usestrix/strix/resources/faq)
- [Anthropic Cyber Verification Program](https://anthropic.com/news/cyber-verification-program)
- [Caido and Strix partnership](https://caido.io/blog/2026-06-01-strix-partner/)
- [Fortivy MVP spec](mvp-spec.md)
- [orq.ai OpenAI-compatible API](https://docs.orq.ai/docs/ai-gateway/features/openai-compatible-api.md)
