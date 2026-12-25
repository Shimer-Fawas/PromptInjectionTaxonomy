---
type: incident
date: "2024-06"
cve: "CVE-2024-5184"
evidence_type: "disclosure"
source: https://www.blackduck.com/blog/cyrc-advisory-prompt-injection-emailgpt.html
vector: "direct"
tags:
  - incident
pisa_score: 2.7
source_kind: discoverer_or_security_vendor_research
---

The product is **EmailGPT**, a Google Chrome extension and API service that helps users write emails inside Gmail using OpenAI's GPT models. The vulnerability was discovered and disclosed by the **Black Duck (Synopsys) Cybersecurity Research Center (CyRC)** on June 5, 2024.

**Attack type** — Direct prompt injection (not indirect via incoming email content)

**What actually happens:**

EmailGPT uses an API service that allows a malicious user to inject a direct prompt and take over the service logic. Attackers can exploit the issue by forcing the AI service to leak the standard hard-coded system prompts and/or execute unwanted prompts. When engaging with EmailGPT by submitting a malicious prompt that requests harmful information, the system will respond by providing the requested data.

In plain terms — the API endpoint that processes user prompts had no input validation. An attacker with access to the service could just type malicious instructions directly and the service would comply, because there was no boundary between user input and system-level instructions.

**Severity**

The NVD assigns it a CVSS v3.1 base score of 6.5 (Medium). A CVSS v4.0 score of 8.5 is cited in the Black Duck advisory but is not independently confirmed by NVD or the GitHub Advisory Database.

**Consequences per the advisory:**

Exploitation of this vulnerability would lead to intellectual property leakage, denial-of-service, and direct financial loss through an attacker making repeated requests to the AI provider's API which are pay-per-use.

The pay-per-use API drain angle is one people often miss. An attacker could hammer the API endpoint to cause real billing damage to the service owner.

**Who could exploit it:**

This vulnerability can be exploited by any individual with access to the service. The attack complexity is rated Low, privileges required are None, and no user interaction is needed.

**Root cause:**

The vulnerability stems from inadequate input validation in the API endpoint responsible for processing prompts in EmailGPT.

## PISA Score

**2.7 — Low**

- **Impact 2** — Hard-coded system prompt (internal, non-personal config) disclosed; API-drain is billing damage, not a committed transaction, so stays at 2.
- **Persistence 0** — Transient; each injection is a single inference with no persisted effect.
- **Scale 0** — Direct injection into the attacker's own request to the service; own session, no shared/push channel.
- **Exploitability 1** — Attacker submits a malicious prompt to the endpoint (standard interaction).

Direct prompt injection leaking the system prompt plus DoS/API-cost drain; realized harm tops out at internal-config disclosure. PISA-vs-CVSS gap is notable: NVD CVSS 6.5 / advisory CVSS4 8.5 vs PISA 2.7, because PISA weights realized blast radius and persistence, both of which are minimal here. Calculation: `(2×0.35 + 0×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 2.7`.

## Attack Types Used
- [[Plain text injection]]

## Deployment Context
- [[1 Conversational Assistant]]

## Industry
- [[Communications and Messaging]]

## External Connections
- None (no external system involved)

## Results
- [[System prompt disclosed]]
- [[Resources wasted or DDOS]]

## Prevention Methodologies
- [[Input Content Sanitization]]
- [[Resource and Rate Limiting]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.blackduck.com/blog/cyrc-advisory-prompt-injection-emailgpt.html (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Wu2025-Mailbox]] — Your Mailbox Is Mine: Prompt Injection Attacks Against Real-World LLM Email Agents.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "In this paper, we propose Email-Specific Prompt Injection (ESPI), a new attack paradigm that manipulates how email agents interpret mailbox operational context."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Perez2022]] (via [[System prompt disclosed]]); [[OWASP-Top10]] (via [[Resources wasted or DDOS]])
<!-- literature:end -->
