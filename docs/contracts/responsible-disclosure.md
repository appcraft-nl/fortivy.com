# Responsible Disclosure Policy

> Source: this file was moved from the Claude Doc [Fortivy contract templates](https://claude.ai/artifact/J6GRwbtz7LVuAxscm1swE4#0e146cca-6096) on 2026-12-15. The repo copy is now the main version; edit it here.

**TEMPLATE. Review by a Dutch lawyer required before publishing. Not legal advice.** Follows the structure of the NCSC's Coordinated Vulnerability Disclosure guideline. Publish it at fortivy.\[tld\]/responsible-disclosure and reference it from /.well-known/security.txt. The same text, with names swapped, is the template for customers who buy the hosted VDP add-on.

**Fortivy Coordinated Vulnerability Disclosure Policy**

We build security tools, so we hold our own systems to a high standard. If you find a vulnerability in one of our systems, we want to hear about it and work with you to fix it.

## Scope

In scope: fortivy.\[tld\] and its subdomains, the Fortivy dashboard and API, and our scanner infrastructure.

Out of scope: third-party services we use (report those to the vendor), findings from automated scanners without a demonstrated impact, missing best-practice headers without a working exploit, social engineering and physical attacks, and denial-of-service.

## How to report

Email \[security@fortivy.tld\], encrypted with our PGP key at \[URL\] if possible. Please include:

- the vulnerability and where it is (URL, endpoint, parameter);
- the steps to reproduce it and, if possible, a proof of concept;
- the impact you believe it has;
- how we can contact you.

## What we ask of you

- Do not exploit the vulnerability beyond what is needed to demonstrate it. Do not access, change or delete data of others; if you accidentally access personal data, stop and tell us.
- Do not install backdoors or malware, do not use brute force, and do not degrade the service for others.
- Do not share the vulnerability with others until we have fixed it, or until 90 days after your report, whichever comes first, unless we agree otherwise.
- Delete any data you obtained as soon as you have reported it.

## What we promise

- We confirm receipt within 3 business days and give an initial assessment within 10 business days.
- We keep you informed of progress and aim to fix vulnerabilities within 90 days, faster for critical issues.
- If you follow this policy, we will not take legal action against you and will not report you to the police for this research. We cannot bind third parties or the Public Prosecution Service, which decides independently.
- We treat your report confidentially and do not share your personal data without your permission, unless the law requires it.
- With your permission, we credit you on our Hall of Fame page.
- We may offer a reward depending on severity and report quality. There is no obligation to reward.

## security.txt

```text
Contact: mailto:security@fortivy.tld
Expires: [date within one year]
Encryption: https://fortivy.tld/pgp-key.txt
Policy: https://fortivy.tld/responsible-disclosure
Preferred-Languages: nl, en
Canonical: https://fortivy.tld/.well-known/security.txt
```

---

**Notes for the lawyer**

- Confirm the safe-harbour wording, given that the Public Prosecution Service (OM) assesses CVD cases independently under its own guidance.
- For the customer VDP add-on: confirm that Fortivy acts as processor for reporter data and that the customer remains the policy owner.
