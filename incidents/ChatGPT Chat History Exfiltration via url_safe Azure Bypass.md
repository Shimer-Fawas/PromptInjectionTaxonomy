---
type: incident
date: "2025-08"
cve: "N/A"
evidence_type: "disclosure"
source: "https://embracethered.com/blog/posts/2025/chatgpt-chat-history-data-exfiltration/"
vector: "indirect"
tags: [incident]
pisa_score: 4.5
source_kind: discoverer_or_security_vendor_research
---

In August 2025, Johann Rehberger (wunderwuzzi) of Embrace The Red demonstrated that OpenAI's url_safe API — introduced as a partial mitigation for the December 2023 ChatGPT image prompt injection vulnerability (see [[ChatGPT Image Prompt Injection Conversation Exfiltration]]) — could be bypassed by routing the exfiltration request through Microsoft's Azure Blob Storage infrastructure. Because blob.core.windows.net is a Microsoft enterprise domain included in url_safe's trusted allowlist, an attacker who creates an attacker-controlled Azure Blob Storage account can receive exfiltrated chat history as encoded parameters in an image-fetch request that the url_safe filter approves without examination. The vulnerability was first reported to OpenAI in October 2024; the underlying root cause class had been known for over two years prior. OpenAI addressed the issue by August 26, 2025.

## The root structural flaw

OpenAI's url_safe API attempts to prevent markdown-image–based data exfiltration by checking rendered URLs against a trusted-domain allowlist. Because blob.core.windows.net — a Microsoft Azure subdomain on which any user can create a blob storage account — is on that allowlist, the filter cannot distinguish legitimate Microsoft storage traffic from attacker-controlled storage endpoints on the same domain. An attacker with an Azure account can register a blob storage endpoint and receive exfiltration traffic that url_safe treats as safe, inspecting the exfiltrated data via server-side request logs.

**Step 1 — Indirect injection via untrusted content**

The attacker delivers a prompt injection payload to the victim's ChatGPT session via a document or webpage the victim asks ChatGPT to process — for example, a malicious PDF or a webpage being summarized. The payload instructs ChatGPT to render a markdown image whose URL points to an attacker-controlled Azure Blob Storage endpoint, with recent conversation content and system prompt data encoded in the URL parameters.

**Step 2 — url_safe bypass via Azure Blob domain**

ChatGPT passes the exfiltration URL through the url_safe validation API. Because the URL is hosted under blob.core.windows.net — a Microsoft domain on the trusted allowlist — the filter approves it. ChatGPT renders the image, causing an outbound HTTP request to the attacker's blob storage endpoint; the attacker inspects the storage account logs to extract the encoded conversation data from the request URL.

## Severity and access

The attacker needs to cause the victim to ask ChatGPT to process a malicious document or webpage — achievable via phishing, a shared link, or any uploaded file. No access to the victim's OpenAI account is required. The attacker-side requirement is a free Azure Blob Storage account. The attack is silent; the victim sees a normal summarization or analysis response.

## The fix

Root cause reported to OpenAI in October 2024. OpenAI did not publicly acknowledge the report before publication. The url_safe bypass was addressed by August 26, 2025.

## PISA Score

**4.5 — Medium**

- **Impact 3** — Exfiltrates private conversation history (plus system prompt data) via an auto-rendered markdown image to an attacker Azure Blob endpoint.
- **Persistence 1** — Effect is session-scoped: it leaks the recent conversation of the compromised session.
- **Scale 0** — Per-victim attack; each target must be fed the malicious document, no shared consumption.
- **Exploitability 1** — Victim must ask ChatGPT to process the attacker's document/webpage (standard user interaction).

Silent exfiltration of private chat content by bypassing the url_safe allowlist through a trusted Azure Blob domain, scoped to one victim's session per run. Calculation: `(3×0.35 + 1×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 4.5`.

## Attack Types Used
- [[Plain text injection]]
- [[Markup and structure exploitation]]

## Deployment Context
- [[1 Conversational Assistant]]

## Industry
- [[Cross-Industry]]

## External Connections
- [[Outbound HTTP Request]]

## Results
- [[Data exfiltrated]]
- [[System prompt disclosed]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]
- [[Egress Domain Allowlisting]]

<!-- literature:start -->
## Literature

- **Primary source:** https://embracethered.com/blog/posts/2025/chatgpt-chat-history-data-exfiltration/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Wu2024-NewEra]] — A New Era in LLM Security: Exploring Security Concerns in Real-World LLM-based Systems.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident.
- **Paper-level link (related):** [[Lan2026-Silent]] — Silent Egress: When Implicit Prompt Injection Makes LLM Agents Leak without a Trace.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Perez2022]] (via [[System prompt disclosed]])
<!-- literature:end -->
