# Data Processing Agreement

> Source: this file was moved from the Claude Doc [Fortivy contract templates](https://claude.ai/artifact/J6GRwbtz7LVuAxscm1swE4#9b16beea-97d2) on 2026-12-15. The repo copy is now the main version; edit it here.

**TEMPLATE. Review by a Dutch privacy lawyer required before use. Not legal advice.** Built around the requirements of Article 28(3) GDPR. The lawyer may prefer to base it on the NLdigital Data Pro Code model agreement, which many Dutch customers recognize.

**Data Processing Agreement (Verwerkersovereenkomst)** between \[Customer legal name\] ("Controller") and \[Fortivy B.V.\] ("Processor"), forming part of the Fortivy General Terms and Conditions.

## 1. Subject and roles

1.1 The Processor processes personal data on behalf of the Controller only to provide the Services. The nature, purpose, categories of data and data subjects are described in Annex 1.

1.2 For account, billing and marketing data about the Controller's own users, Fortivy is a controller; its Privacy Statement applies to that processing.

## 2. Instructions

2.1 The Processor processes personal data only on documented instructions from the Controller, including the agreement, the Authorization and configuration in the Platform, unless EU or Dutch law requires otherwise; in that case the Processor informs the Controller first, unless the law prohibits it.

2.2 The Processor informs the Controller immediately if it believes an instruction infringes the GDPR.

## 3. Confidentiality

The Processor ensures that everyone authorized to process the personal data is bound by confidentiality.

## 4. Security

4.1 The Processor implements the technical and organizational measures in Annex 2, appropriate to the risk as required by Article 32 GDPR.

4.2 The Processor may update the measures if the overall level of security is not reduced.

## 5. Sub-processors

5.1 The Controller gives general authorization for the sub-processors in Annex 3.

5.2 The Processor gives at least 30 days' notice of new or replaced sub-processors by email and on \[URL\]. The Controller may object on reasonable data-protection grounds; if the parties cannot resolve the objection, the Controller may terminate the affected Services and receive a pro-rata refund of prepaid fees.

5.3 The Processor imposes the same data-protection obligations on each sub-processor and remains liable for their performance.

## 6. International transfers

The Processor stores and processes personal data in the European Economic Area. Any transfer outside the EEA takes place only under Chapter V GDPR, for example an adequacy decision (including the EU-US Data Privacy Framework where the recipient is certified) or Standard Contractual Clauses with a transfer impact assessment.

## 7. Assistance

7.1 The Processor assists the Controller, taking into account the nature of the processing, in responding to data subject requests, and with data protection impact assessments and prior consultations.

7.2 The Processor forwards any data subject request it receives to the Controller without undue delay and does not respond itself unless instructed.

## 8. Personal data breaches

8.1 The Processor notifies the Controller without undue delay, and in any case within 36 hours, after becoming aware of a personal data breach affecting the Controller's data.

8.2 The notification includes, as far as known, the nature of the breach, categories and approximate numbers of data subjects and records, likely consequences, and measures taken or proposed. The Processor provides further information as it becomes available.

## 9. Deletion and return

At the end of the Services, the Processor makes the Controller's data available for export for 30 days and then deletes it, including backups within a further 90 days, unless EU or Dutch law requires storage. On request, the Processor confirms deletion in writing.

## 10. Audits

10.1 The Processor makes available the information needed to demonstrate compliance with Article 28 GDPR, including a current security summary and, once obtained, certification reports such as ISO 27001.

10.2 The Controller may have an audit performed by an independent auditor bound by confidentiality, at most once a year with 30 days' notice, at its own cost, unless a breach gives reason for an earlier audit.

## 11. Liability and term

11.1 The liability provisions of the General Terms and Conditions apply, without prejudice to Article 82 GDPR.

11.2 This agreement lasts as long as the Processor processes personal data for the Controller.

## Annex 1: Description of processing

| Item | Description |
| --- | --- |
| Purpose | Security reconnaissance, vulnerability testing, triage, reporting and retesting of the Controller's Assets |
| Categories of data subjects | Controller's employees and contractors; users of the Controller's websites whose data may be incidentally exposed on tested Assets |
| Categories of personal data | Names, business email addresses and job titles found in DNS, certificates, web pages or public breach data; IP addresses; credentials or personal data incidentally exposed by a vulnerability (masked, minimal evidence only) |
| Special categories | Not intended. If encountered incidentally, only the location is recorded, not the content |
| Duration | Term of the Services; findings retained for \[24\] months by default, configurable by the Controller |
| Processing operations | Collection through scanning, storage, analysis including by AI models, reporting, deletion |

## Annex 2: Technical and organizational measures

- Hosting in the EEA; encryption in transit (TLS 1.2+) and at rest (AES-256).
- Tenant isolation enforced on every database query by the application's data layer; scanner servers separated from the database and with no direct access to it.
- Two-factor authentication for all staff and admin access; least-privilege roles; access logging.
- Secrets found during testing masked before storage in reports.
- AI model providers used under terms that exclude training on customer data and limit retention; only necessary evidence is sent.
- Daily encrypted backups, tested restores.
- Vulnerability management and dependency scanning of Fortivy's own code; annual external pentest of the Platform.
- Staff confidentiality agreements and security training; screening certificate (VOG) for staff with access to customer data.
- Incident response procedure with 36-hour customer notification.

## Annex 3: Sub-processors

| Sub-processor | Purpose | Location |
| --- | --- | --- |
| \[Server hosting provider\] | Dedicated or virtual servers for the platform, database and scanners | \[EU\] |
| \[Backup storage provider\] | Encrypted off-site backups of the database and files | \[EU\] |
| \[LLM provider, e.g. Anthropic\] | AI triage and report drafting | \[Confirm processing location and transfer mechanism\] |
| Lettermint B.V. | Outbound and inbound transactional email | EU (hosting in the Netherlands, encrypted backups in Germany) |
| Proton AG | Mailboxes for security@, privacy@ and staff email, including incident and data subject correspondence | Switzerland (EU adequacy decision) |
| \[Mollie B.V.\] | Payments (independent controller for payment data) | Netherlands |
| \[Freelance security analyst(s)\] | Review of findings | Netherlands / EU |

---

**Notes for the lawyer**

- Proton stores mail in Switzerland, outside the EEA. Confirm that the Swiss adequacy decision covers it under section 6 and that Proton's DPA is enough.
- Confirm the role split: Fortivy as processor for scan data, and as controller for account and billing data and for aggregated statistics.
- Confirm the transfer basis for the LLM provider and whether a transfer impact assessment is needed.
- Check whether customers under the Cyberbeveiligingswet will demand stricter breach timelines (for example 24 hours).
