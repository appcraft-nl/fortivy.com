# Fortivy contract templates

> Source: this file was moved from the Claude Doc [Fortivy contract templates](https://claude.ai/artifact/J6GRwbtz7LVuAxscm1swE4#40c1c398-2d3f) on 2026-12-15. The repo copy is now the main version; edit it here.

Dec 13, 2026 · @Sander Hahn

**DRAFT TEMPLATES. NOT LEGAL ADVICE. Every template in this doc must be reviewed and adapted by a Dutch lawyer (ICT/privacy and criminal-law specialist) before use.**

Fortivy needs six documents before the first active scan of a customer: four that every customer accepts at signup, one published policy, and one for partners from month 7.

## The templates

| Template | Who signs or sees it | When | How the platform handles it |
| --- | --- | --- | --- |
| [Terms of Service](terms-of-service.md) | Every customer | Signup | Click-accept with stored version and timestamp |
| [Authorization & Scope](authorization-and-scope.md) | Customer signer with authority | After domain verification, before any active scan; again for scope changes and yearly | Generated from verified domains, e-signed in the platform, hash stored |
| [DPA (GDPR)](dpa.md) | Every customer | Signup (incorporated in the terms), downloadable signed copy | Click-accept; sub-processor changes emailed 30 days ahead |
| [Privacy Statement](privacy-statement.md) | Public | Website footer, signup | Published page |
| [Responsible Disclosure](responsible-disclosure.md) | Public, security researchers | Website and security.txt from launch | Published page; reports go to an inbox triaged by the platform |
| [Partner Agreement](partner-agreement.md) | MSPs, agencies, consultants | Partner onboarding | E-signed in the partner portal |

## Additional documents to add later

- **Statement of work for manual pentests:** scope, dates, testers, deliverables and price for each manual engagement (month 13).
- **Service level agreement:** uptime, support response times and report delivery dates, for the Business tier.
- **Subcontractor agreement for freelance analysts:** confidentiality, data protection, authorization limits and liability (needed in month 2, before the first analyst sees customer data).
- **Attestation letter template:** a one-page letter for customers to share with auditors and buyers.

## Lawyer review checklist

- [ ] Authorization agreement suffices as consent under Article 138ab Dutch Criminal Code, including the e-signature method
- [ ] Liability cap and exclusions hold up under Articles 6:233 and 6:237 Dutch Civil Code, and match the insurance policy
- [ ] DPA roles, sub-processors and LLM transfer basis are correct
- [ ] Mandate wording for partners signing on behalf of end clients
- [ ] Safe-harbour wording in the disclosure policy
- [ ] Dutch-language versions prepared and the prevailing language decided
- [ ] Freelance analyst subcontractor agreement drafted
