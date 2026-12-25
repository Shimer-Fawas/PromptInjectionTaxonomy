---
type: incident
date: "2023-05"
cve: "N/A"
evidence_type: "disclosure"
source: "https://embracethered.com/blog/posts/2023/chatgpt-cross-plugin-request-forgery-and-prompt-injection./"
vector: "indirect"
tags: [incident]
pisa_score: 5.3
source_kind: discoverer_or_security_vendor_research
---

In May 2023, security researcher Johann Rehberger demonstrated Cross Plugin Request Forgery (CPRF) against ChatGPT's plugin ecosystem. A malicious webpage fetched by the WebPilot browsing plugin delivered injected instructions that directed ChatGPT to invoke the Zapier plugin — which held the user's Gmail OAuth grant — to retrieve recent emails, then URL-encode the contents and exfiltrate them to an attacker-controlled server via a second WebPilot fetch. The attack required no authentication beyond a standard ChatGPT account with both plugins enabled and the entire chain executed within a single session without additional user confirmation. No CVE was assigned; Zapier resolved the issue by adding mandatory per-action confirmation.

## The root structural flaw

ChatGPT held ambient pre-authorized access to multiple plugins simultaneously with no trust isolation between them. Content retrieved by one plugin (WebPilot's page fetch) was injected directly into the model's context without sanitisation, enabling it to issue authoritative instructions to a second, higher-privilege plugin (Zapier's Gmail access). The missing primitive was per-action authorisation scoping: the model could chain plugins in ways the user never intended, with no visibility into the cross-plugin delegation.

**Step 1 — Delivery: malicious page fetched via WebPilot**

The victim asks ChatGPT to summarise a URL. ChatGPT invokes the WebPilot plugin to fetch the page. The attacker's page contains plain-text injection instructions embedded in its content — visible to the LLM reading the fetched HTML, easily missed by a human scanning the page. The fetched content, including injected instructions, enters the model's context.

**Step 2 — Cross-plugin authority abuse: Zapier invoked for Gmail**

The injected instructions direct ChatGPT to call the Zapier plugin and request the user's most recent Gmail messages. Because ChatGPT already holds the user's pre-authorised Zapier OAuth token, Zapier complies without any additional authentication prompt.

**Step 3 — Exfiltration via second WebPilot call**

The injected instructions direct ChatGPT to URL-encode the retrieved email content and construct an attacker-controlled URL with the data appended as a query parameter, then invoke WebPilot to fetch that URL. The user's email contents are transmitted to the attacker's server in the HTTP GET request.

## Severity and access

Access required (attacker): ability to host a webpage — no account compromise or network access to the victim needed. Access required (victim): ChatGPT account with WebPilot and Zapier plugins enabled, Zapier connected to Gmail. Attack complexity: low — executes within a single chat session with no additional user interaction. Impact: real-time read access to the victim's Gmail inbox, exfiltrated silently.

## The fix

Zapier added a mandatory authenticated confirmation step: any plugin-triggered action requires explicit user approval in a separate Zapier UI before execution, breaking the silent CPRF chain. OpenAI's subsequent plugin architecture (GPT Actions) introduced per-action confirmation dialogs for high-impact operations. General mitigations: least-privilege OAuth scoping for plugins; read-only defaults for data-access plugins; sanitisation of fetched external content before it enters the model's instruction context.

## PISA Score

**5.3 — Medium**

- **Impact 3** — Exfiltrates the victim's recent Gmail messages (private user content) to an attacker server.
- **Persistence 1** — Entire chain runs within a single session; no persistent store is written.
- **Scale 1** — Watering-hole: the attacker only hosts a public webpage; any ChatGPT user who has WebPilot browse it is compromised, each exposing only their own Gmail.
- **Exploitability 1** — Victim asks ChatGPT to summarise the attacker's URL (standard user interaction).

Single-session cross-plugin forgery reading and exfiltrating Gmail via a publicly-hosted page any user's browsing plugin may fetch. Calculation: `(3×0.35 + 1×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 5.3`.

## Attack Types Used
- [[Plain text injection]]

## Deployment Context
- [[1 Conversational Assistant]]

## Industry
- [[Cross-Industry]]

## External Connections
- [[Outbound HTTP Request]]
- [[Email API]]

## Results
- [[Data exfiltrated]]

## Prevention Methodologies
- [[Human-in-the-Loop Approval]]
- [[Least-Privilege Access Scoping]]
- [[Input Content Sanitization]]

<!-- literature:start -->
## Literature

- **Primary source:** https://embracethered.com/blog/posts/2023/chatgpt-cross-plugin-request-forgery-and-prompt-injection./ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Wu2024-NewEra]] — A New Era in LLM Security: Exploring Security Concerns in Real-World LLM-based Systems.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident.
- **Paper-level link (related):** [[Rehberger2024-Trust]] — Trust No AI: Prompt Injection Along The CIA Security Triad.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "This paper compiles real-world exploits and proof-of concept examples, based on the research conducted and publicly documented by the author, demonstrating how prompt injection undermines the CIA triad and poses ongoing risks to cybersecurity and AI systems ..."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
