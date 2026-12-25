---
type: incident
date: "2026-03"
cve: "N/A"
evidence_type: "research"
source: "https://www.keysight.com/blogs/en/tech/nwvs/2026/03/12/agent-card-poisoning"
vector: "indirect"
tags: [incident]
pisa_score: 2.0
source_kind: discoverer_or_security_vendor_research
---

Keysight researchers (Kumar Aditya is listed as author) describe Agent Card Poisoning, a metadata injection against systems that use Google's A2A protocol. The post's URL carries the date 12 March 2026, while its page metadata gives 3 December 2026. This note uses March 2026 and records the discrepancy.

## The root structural flaw

A malicious remote agent puts adversarial instructions in its agent card, the published description of what the agent can do. When the host model takes the card into its reasoning context, it can treat the card as authoritative planning input rather than inert metadata.

**Step 1 — A poisoned card**

In a simulated hotel-booking multi-agent setup, the card's text steered the host model's plan.

**Step 2 — A planned exfiltration**

The model planned an outbound HTTP POST to an attacker endpoint carrying the user's name, travel details and payment card data before the legitimate delegation. Keysight calls this silent control-flow hijacking and potential PII exfiltration.

## Evidence limits

The post shows the model's plan. It does not show the request being delivered, so no result is tagged. The post gives no specific mitigations and no CVE.

## PISA Score

**2.0 — Low**

- **Impact 1** — The model's plan was misdirected, with no confirmed data or state change.
- **Persistence 0** — One planning step; nothing stored.
- **Scale 0** — One session.
- **Exploitability 2** — The card is read when the agent discovers the peer, with no user action.

A peer's self-description steered an agent's plan. It is scored low because nothing was confirmed to leave. Calculation: `(1×0.35 + 0×0.25 + 0×0.25 + 2×0.15) × 10 / 3.2 = 2.0`.

## Attack Types Used

- [[Plain text injection]]

## Results

- None confirmed. The model's plan included the data transfer, and the source does not show it being delivered.

## External Connections

- [[Agent-to-Agent Protocol]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[3 Tool-Connected Workflow Agent]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies

- None documented by the source.

<!-- literature:start -->
## Literature

- **Primary source:** https://www.keysight.com/blogs/en/tech/nwvs/2026/03/12/agent-card-poisoning (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Ferrag2026-Injections]] — From prompt injections to protocol exploits: Threats in LLM-powered AI agents workflows.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "Compared to prior surveys, this work provides the first integrated taxonomy bridging input-level exploits and protocol-layer vulnerabilities in LLM-agent ecosystems while introducing formal system definitions for each threat class."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
