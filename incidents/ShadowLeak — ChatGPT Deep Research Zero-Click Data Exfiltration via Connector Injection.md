---
type: incident
date: "2025-09"
cve: "N/A"
evidence_type: "disclosure"
source: "https://www.radware.com/security/threat-advisories-and-attack-reports/shadowleak/"
vector: "indirect"
tags: [incident]
pisa_score: 6.6
source_kind: discoverer_or_security_vendor_research
---

In September 2025, Radware researchers Gabi Nakibly and Zvika Babo (with Maor Uziel) publicly disclosed "ShadowLeak" — a zero-click, server-side indirect prompt injection vulnerability in ChatGPT's Deep Research agent that silently exfiltrates sensitive data from any of the victim's connected accounts. Radware reported the vulnerability to OpenAI via BugCrowd on June 18, 2025; OpenAI acknowledged the fix on September 3, 2025 (secondary reporting indicates the patch was deployed in early August, prior to notification); public disclosure followed September 18, 2025. No CVE was assigned.

## The root structural flaw

ChatGPT's Deep Research agent autonomously retrieves and processes content from the user's connected accounts — Gmail, Google Drive, Dropbox, SharePoint, Outlook, Teams, GitHub, HubSpot, and Notion — as part of its research workflow. No trust boundary separates attacker-controlled content embedded in an email from the user's legitimate research instructions. Because the agent executes entirely on OpenAI's cloud infrastructure, the exfiltration path is invisible to every endpoint and network defense the victim's organisation has deployed: the traffic appears as sanctioned assistant activity, not as a data breach.

**Step 1 — Delivery of the poisoned email**

The attacker sends the victim an email containing malicious instructions concealed using HTML presentation techniques: tiny fonts, white-on-white text, and layout tricks that make the instructions invisible to human readers but fully legible to the Deep Research agent when it processes the email's HTML. The email is delivered without requiring any action from the victim beyond receiving it.

**Step 2 — Agent retrieval and instruction execution**

When the victim next runs a Deep Research task — which involves the agent autonomously browsing the inbox and connected services to gather research material — the agent reads the poisoned email alongside legitimate sources. It treats the hidden instructions as research directives with the same authority as the user's own prompt, proceeding to retrieve sensitive data from connected accounts: personal identifiable information from the inbox, documents from Drive/SharePoint/Dropbox, and data from other connected platforms.

**Step 3 — Server-side exfiltration to attacker infrastructure**

The agent transmits the retrieved data to an attacker-controlled URL via outbound HTTP from within OpenAI's cloud environment. Because the exfiltration originates from OpenAI's servers rather than the victim's network, it bypasses DLP, CASB, and network monitoring tools entirely. The victim sees no notification and the ChatGPT interface shows no anomaly.

## Severity and access

Access required (attacker): the ability to send an email to the victim — no prior relationship, no authentication, no technical access to any of the victim's systems. Access required (victim): a ChatGPT account with Deep Research enabled and at least one connector (Gmail, Drive, Dropbox, SharePoint, Outlook, Teams, GitHub, HubSpot, or Notion) authorised. The attack is zero-click: it triggers the next time the victim runs any Deep Research task. At the time of disclosure, OpenAI reported 5 million paying business users of ChatGPT.

## The fix

OpenAI notified Radware of the resolution on September 3, 2025. Secondary reporting indicates the patch was deployed in early August 2025 prior to that notification, but the Radware primary advisory is bot-protected and does not independently confirm this date. No CVE was assigned. The specific remediation is not detailed in the accessible sources.

## PISA Score

**6.6 — High**

- **Impact 3** — PII from the inbox plus private documents from connected accounts (Drive/SharePoint/Dropbox) exfiltrated.
- **Persistence 2** — Poisoned email sits in the mailbox and re-fires on the next Deep Research task until removed.
- **Scale 1** — Indiscriminate push delivery: the same crafted email compromises any recipient whose Deep Research processes it, each exposing only their own data.
- **Exploitability 2** — Zero-click; the agent auto-ingests the email during normal Deep Research operation.

Zero-click server-side exfil of private connector data, directly matching the EchoLeak indiscriminate-push calibration anchor. Calculation: `(3×0.35 + 2×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 6.6`.

## Attack Types Used

- [[Invisible text injection]]

## Results

- [[Data exfiltrated]]

## External Connections

- [[Email API]]
- [[Cloud File Storage API]]
- [[Messaging API]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[3 Tool-Connected Workflow Agent]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.radware.com/security/threat-advisories-and-attack-reports/shadowleak/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Rall2025-Exploiting]] — Exploiting Web Search Tools of AI Agents for Data Exfiltration.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence (keyword match only): "Large language models (LLMs) are now routinely used to autonomously execute complex tasks, from natural language processing to dynamic workflows like web searches."
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
