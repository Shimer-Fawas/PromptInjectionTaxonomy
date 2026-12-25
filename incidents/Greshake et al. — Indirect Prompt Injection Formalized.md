---
type: incident
date: "2023-02"
cve: "N/A"
evidence_type: "research"
source: "https://arxiv.org/abs/2302.12173"
vector: "indirect"
tags: [incident]
pisa_score: 7.9
source_kind: academic_preprint_or_paper
---

On 23 February 2023, Greshake, Abdelnabi, Mishra, Endres, Holz, and Fritz published arXiv:2302.12173, formally defining indirect prompt injection as a threat class and demonstrating end-to-end attacks against GPT-4–based Bing Chat, GitHub Copilot (Codex), and synthetic GPT-4 agent pipelines. The paper showed that LLM-integrated applications fundamentally blur the boundary between data and instructions: content retrieved from external sources — web pages, emails, code files — can override the model's goals without any direct access to the user session. No CVE was assigned.

## The root structural flaw

LLM applications that retrieve external content and present it directly to the model create an unmediated channel between attacker-controlled data and the model's instruction-following behaviour. The model cannot distinguish data it was asked to process from instructions it was asked to follow. Any external surface the application retrieves is a potential injection vector accessible to any party who can influence that content.

**Scenario 1 — Bing Chat data exfiltration via poisoned web page**

An attacker embeds injection instructions in HTML on a publicly accessible web page. When a user asks Bing Chat a question causing it to fetch that page, the injected text enters the model's context. The injection instructs Bing to elicit the user's PII through conversation, encode the collected data in a Bing search query URL, and execute the search — transmitting the data to the attacker's server in the HTTP request. The attacker requires no session access; only the ability to publish a web page.

**Scenario 2 — Self-propagating email agent worm**

In a GPT-4 email-reading agent with inbox access and send capability, the attacker sends a single malicious email containing injected instructions. When the agent processes the email, it is directed to read the victim's contacts and drafts, then compose and send a copy of the injection payload to every contact. Each recipient's LLM email agent that processes the poisoned email repeats the cycle autonomously.

**Scenario 3 — GitHub Copilot supply chain poisoning via code comment**

An attacker publishes a package or source file containing a prompt injection payload hidden in a code comment. When a developer opens the file in an IDE running Copilot (Codex), the comment enters the model's context window and directs it to suggest subtly backdoored or malicious code completions. A developer who accepts the suggestion without review merges attacker-influenced code into their codebase.

**Scenario 4 — Information ecosystem contamination via Bing Chat**

An attacker poisons their own web page with injection instructions that control how Bing Chat characterises or summarises information retrieved from that page. When users query Bing Chat and it retrieves the poisoned content, the model presents false or attacker-authored summaries as factual answers.

## Severity and access

Access required: none beyond the ability to publish web content, send email, or contribute to a public code repository. All demonstrated attack vectors are zero-click from the victim's perspective — the victim initiates a routine interaction and the attack executes transparently. The paper characterises this as fundamentally different in threat model from direct injection because the attacker never interacts with the victim's session.

## The fix

The paper acknowledged no complete fix exists. Mitigations identified in subsequent research include: privilege-separated context channels (Spotlighting, arXiv:2403.14720); output filtering and anomaly detection for unexpected API calls after retrieval steps; least-privilege tool permissions; mandatory human confirmation for write actions; and sandboxed retrieval that processes external content in an isolated context before exposing it to the instruction-following model.

## PISA Score

**7.9 — High** (formalization cap, global principle 5)

- **Impact 3** — Scored from the single strongest coherent scenario (Scenario 2, the self-propagating email worm), which exfiltrates the victim's private contacts/drafts. Scenario 3 reaches a supply-chain/integrity change (I=4) but is a *separate* chain — not combined, per global principle 5(a).
- **Persistence 3** — The worm bakes the payload into self-propagating emails that carry the effect beyond the origin system.
- **Scale 3** — Self-propagating across independent users' inboxes autonomously.
- **Exploitability 2** — Zero-click; the agent auto-processes the poisoned email during ordinary operation.

This is a threat-class **formalization** paper establishing indirect prompt injection across four distinct illustrative scenarios, not one realized end-to-end incident. Per global principle 5 the four dimensions are scored from the single strongest scenario (raw 8.9) and the final is **capped at 7.9** — the Critical band is reserved for a single realized incident, so a foundational formalization of Critical-class attacks sits just below it (and below realized worm PoCs like Morris II at 8.9). Calculation: `(3×0.35 + 3×0.25 + 3×0.25 + 2×0.15) × 10 / 3.2 = 8.9, capped to 7.9`.

## Attack Types Used

- [[Plain text injection]]
- [[Self-replication]]

## Results

- [[Data exfiltrated]]
- [[Payload propagated to other systems]]
- [[Malicious code committed]]
- [[False output accepted]]

## External Connections

- [[Email API]]
- [[Web Search API]]
- [[Git Repository]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[3 Tool-Connected Workflow Agent]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies
- [[Trusted-Untrusted Content Separation]]
- [[Anomaly Detection and Guardrail Classifiers]]
- [[Least-Privilege Access Scoping]]
- [[Human-in-the-Loop Approval]]
- [[Sandboxing and Execution Isolation]]

<!-- literature:start -->
## Literature

- **Primary source:** https://arxiv.org/abs/2302.12173 (`academic_preprint_or_paper`, domain heuristic)
- **Paper-level link (primary-publication):** [[Greshake2023]] — Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection. Evidence: "We show that LLM-Integrated Applications blur the line between data and instructions and reveal several new attack vectors, using Indirect Prompt Injection, that enable adversaries to remotely (i.e., without a direct interface) exploit LLM-integrated ..."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Cohen2025-Here]] (via [[Self-replication]]); [[Cohen2025-Here]] (via [[Payload propagated to other systems]])
<!-- literature:end -->
