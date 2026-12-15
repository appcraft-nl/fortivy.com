# Testing Authorization and Scope Agreement

> Source: this file was moved from the Claude Doc [Fortivy contract templates](https://claude.ai/artifact/J6GRwbtz7LVuAxscm1swE4#20075529-ba78) on 2026-12-15. The repo copy is now the main version; edit it here.

**TEMPLATE. Review by a Dutch lawyer (criminal and ICT law) required before use. Not legal advice.** The Platform fills the \[bracketed\] fields from verified data; the signer confirms them before signing.

This agreement gives Fortivy the explicit, written permission it needs to test the Customer's systems. Without it, testing could constitute unauthorized access to a computer system under Article 138ab of the Dutch Criminal Code.

## Parties

1. **\[Customer legal name\]**, KvK \[number\], \[address\] ("Customer"), represented by \[signer name\], \[role\].
2. **\[Fortivy B.V.\]**, KvK \[number\], \[address\] ("Fortivy").

## 1. Authorization

1.1 The Customer authorizes Fortivy, its employees and its subcontracted security analysts bound by confidentiality, to perform the security testing described in this agreement against the Assets in Schedule A, during the term of this agreement.

1.2 This authorization covers only the Assets, test types, time windows and source IP addresses stated in this agreement. Anything else is out of scope and Fortivy will not test it.

1.3 The Customer declares that this authorization constitutes its consent to the access and testing described, for the purposes of Article 138ab and related provisions of the Dutch Criminal Code and equivalent laws in other jurisdictions where Assets are located.

## 2. Customer declarations

The signer declares that:

(a) they are authorized to sign this agreement on behalf of the Customer;

(b) the Customer owns or controls every Asset in Schedule A, or has the written permission of the owner to authorize this testing;

(c) where an Asset is hosted by a third party (cloud, hosting, CDN, SaaS provider), the Customer has checked that the provider's terms permit this testing, or has obtained the provider's permission;

(d) the Customer will notify Fortivy without delay if it stops controlling an Asset or withdraws a permission.

## 3. Permitted and prohibited testing

3.1 **Permitted (automated, non-intrusive):** passive reconnaissance; DNS enumeration of the verified root domains; HTTP and TLS probing; port and service discovery; detection of known vulnerabilities, misconfigurations, exposed services and data; email security checks; retests of reported Findings.

3.2 **Permitted only if ticked in Schedule A:** authenticated application testing with test accounts the Customer provides; manual penetration testing under a separate statement of work.

3.3 **Prohibited unless separately agreed in writing:** denial-of-service or load testing; social engineering or phishing; physical testing; brute-forcing of production credentials; exploitation that modifies, deletes or exfiltrates data beyond the minimum needed to prove a Finding; persistence or lateral movement; testing of third-party systems not listed in Schedule A.

## 4. Rules of engagement

4.1 Testing takes place in the time windows stated in Schedule A, from the source IP addresses published at \[URL of scanner IP page\].

4.2 Fortivy applies rate limits and automatic back-off, and pauses testing of a host that shows signs of degradation.

4.3 Either party may stop all testing at any time. The Customer can do so with the "Stop all testing" button in the Platform or by contacting \[emergency phone/email\]. Fortivy will stop within \[60 minutes\] of a request by phone or email, and within 1 minute of using the button.

4.4 If Fortivy finds a critical vulnerability, evidence of an existing compromise, or illegal content, it will notify the Customer's emergency contact without undue delay and will not investigate further without instruction.

4.5 If testing reveals a vulnerability in a third party's product or service, Fortivy may report it to that vendor under coordinated vulnerability disclosure, without identifying the Customer unless the Customer agrees.

## 5. Data encountered during testing

5.1 Fortivy collects only the data needed to demonstrate and fix a Finding. Where personal data or secrets (passwords, keys, tokens) are encountered, Fortivy records the minimum evidence, masks the secret in reports and does not use it.

5.2 Processing of personal data is governed by the Data Processing Agreement.

## 6. Liability

The liability provisions of the Fortivy General Terms and Conditions apply. The Customer accepts that security testing carries a residual risk of service disruption despite the precautions in article 4.

## 7. Term and changes

7.1 This agreement is effective from signature and remains in force while the Customer's subscription is active, with a maximum of 12 months. The Platform asks for re-confirmation before expiry.

7.2 Adding Assets requires verification of control and a new or amended Schedule A, signed through the Platform. Removing Assets takes effect immediately.

7.3 The Customer may revoke this authorization at any time through the Platform or in writing; testing stops immediately.

## Schedule A: Scope

| Field | Value |
| --- | --- |
| Verified root domains | \[example.nl, verified by DNS TXT on date\] |
| Included subdomains | \[All subdomains discovered under the verified roots, except exclusions\] |
| IP addresses / ranges | \[Only if proof of control provided; otherwise none\] |
| Exclusions | \[hosts, paths or third-party services not to test\] |
| Test types | \[Automated non-intrusive: yes\] \[Authenticated testing: yes/no\] \[Manual pentest: yes/no\] |
| Time windows | \[Weekdays 01:00 to 06:00 CET / custom\] |
| Maximum request rate | \[10 requests per second per host\] |
| Fortivy source IPs | \[list or URL\] |
| Emergency contact (Customer) | \[name, phone, email\] |
| Technical contact (Customer) | \[name, email\] |
| Fortivy emergency contact | \[phone, email\] |

## Signature

Signed electronically through the Fortivy Platform.

|  |  |
| --- | --- |
| Signer name and role | \[ \] |
| Signer email (verified) | \[ \] |
| Date and time (UTC) | \[ \] |
| IP address | \[ \] |
| Document hash (SHA-256) | \[ \] |
| Scope version | \[ \] |

---

**Notes for the lawyer**

- Confirm that a simple electronic signature (click-wrap with email verification and audit trail) is sufficient evidence of consent under Article 138ab, or whether an advanced electronic signature should be required for some tiers.
- Advise on wording when the Customer authorizes testing of assets owned by a group company or client (agencies and MSPs).
- Confirm the position on third-party hosting providers that have not explicitly consented.
- Consider whether the 4.4 duty to notify of an existing compromise creates obligations under the Cyberbeveiligingswet for in-scope Customers.
