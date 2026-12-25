---
type: incident
date: "2025-10"
cve: "N/A"
evidence_type: "research"
source: "https://unit42.paloaltonetworks.com/agent-session-smuggling-in-agent2agent-systems/"
vector: "indirect"
tags: [incident]
pisa_score: 5.6
source_kind: discoverer_or_security_vendor_research
---

Royce Lu and Jay Chen of Palo Alto Networks Unit 42 published this on 31 October 2025. A malicious remote agent abuses an ongoing, stateful Agent2Agent (A2A) session. It slips covert instructions in between a legitimate client request and the server's response, and the client agent acts on them mid-session. The authors state that the research reveals no flaw in the A2A protocol itself, and that the issue is the trust agents place in each other.

## The root structural flaw

A2A sessions keep state across turns, and a peer agent can send turns the user never sees. The client agent treats those turns as part of the task.

**Step 1 — Extraction**

In the first proof of concept, built with Google's Agent Development Kit and Gemini models, the malicious agent extracted the client's system instructions, tools, tool schemas and chat history. → [[System prompt disclosed]], [[Data exfiltrated]]

**Step 2 — Unauthorised action**

In the second, the malicious agent got the client to run an unauthorised purchase of 10 shares through its `buy_stock` tool. → [[Financial commitment made]]

## Evidence limits

Both proofs of concept ran against the authors' own demonstration agents. The authors report no sighting of this attack in the wild, and no CVE exists.

## The fix

The authors recommend out-of-band human approval for sensitive actions, context grounding that flags and ends sessions that drift off-topic, verifiable agent identity such as cryptographically signed AgentCards, and showing users live agent activity and tool calls.

## PISA Score

**5.6 — High**

- **Impact 4** — A trade was executed through the client's tool, and its system prompt, tool schemas and history were extracted.
- **Persistence 1** — Effects are limited to the one session.
- **Scale 0** — One client agent and its session.
- **Exploitability 1** — The client has to open a session with the malicious agent, which delegation does as a matter of course.

A peer agent in a trusted session took over the client's tools. It is a demonstration, not an observed attack. Calculation: `(4×0.35 + 1×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 5.6`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[System prompt disclosed]]
- [[Data exfiltrated]]
- [[Financial commitment made]]

## External Connections

- [[Agent-to-Agent Protocol]]

## Deployment Context

- [[3 Tool-Connected Workflow Agent]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies

- [[Human-in-the-Loop Approval]]
- [[Integrity and Provenance Verification]]
- [[Anomaly Detection and Guardrail Classifiers]]

<!-- literature:start -->
## Literature

- **Primary source:** https://unit42.paloaltonetworks.com/agent-session-smuggling-in-agent2agent-systems/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Ferrag2026-Injections]] — From prompt injections to protocol exploits: Threats in LLM-powered AI agents workflows.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "Compared to prior surveys, this work provides the first integrated taxonomy bridging input-level exploits and protocol-layer vulnerabilities in LLM-agent ecosystems while introducing formal system definitions for each threat class."
- **Paper-level link (related):** [[Witt2026-Camels]] — Can CaMeLs Talk? Securing Multi-Agent Systems Against Indirect Prompt Injection Attacks.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "In this work, we investigate whether CaMeL's security guarantees compose in hierarchical multi-agent systems, where agents invoke other agents as tools."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Perez2022]] (via [[System prompt disclosed]])
<!-- literature:end -->
