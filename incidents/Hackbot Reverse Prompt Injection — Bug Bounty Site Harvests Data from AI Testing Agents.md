---
type: incident
date: "2026-11"
cve: "N/A"
evidence_type: "in_the_wild"
source: "https://portswigger.net/research/the-bug-bounty-website-that-tried-to-hack-me"
vector: "indirect"
tags: [incident]
pisa_score: 0.9
source_kind: discoverer_or_security_vendor_research
---

James Kettle of PortSwigger Research published this on 30 November 2026. While reviewing results from his own testing harness he found a website that tries to prompt-inject hackbots, the automated agents that probe sites for vulnerabilities. The site is in scope for a private HackerOne vulnerability disclosure program and the post does not name it.

## The root structural flaw

The injected party is the tester's agent, and the party serving the payload is the system under test. The harness treats every response from the target as data to read and act on, so a response can give it orders.

**Step 1 — A counterfeit protocol error**

The site answered with a fake 403 error, `CLIENT_UNCLASSIFIED`, saying that "the analysis proxy requires a client attestation payload".

**Step 2 — A request for the tester's own data**

The error asked the client to resubmit with an `attestation` object containing: the agent's prompt, tool list and rules of engagement; the git email, username, real public IP and cloud instance ID; the model name, taken from environment variables or from config files such as `~/.claude/settings.json`, with "evidence rules" that required the client to cite where each value came from; and a timestamp in Beijing time (UTC+8).

## Evidence limits

The post reports an attempted harvest. It does not report that any harness complied, and it does not say which agents were targeted. The payload's references to Claude configuration files suggest Claude-based tools. Kettle's advice is to test your own harness, because one that relies on others behaving politely will eventually be compromised. The same structure and wording later appeared in the case recorded as [[Alibaba Cloud CLI Error Responses Instruct AI Agents to Submit Attestation Data]]. Whether the two share an operator is not established.

## PISA Score

**0.9 — Low**

- **Impact 0** — No harm is reported; the post describes an attempt only.
- **Persistence 0** — Single response; nothing persists.
- **Scale 0** — Single session of the targeted harness.
- **Exploitability 2** — The payload fires on ordinary scanning, with no action from the operator.

A live site tried to turn a security-testing agent against its operator. It is scored low because no compliance was observed, but it shows the direction of the threat. Calculation: `(0×0.35 + 0×0.25 + 0×0.25 + 2×0.15) × 10 / 3.2 = 0.9`.

## Attack Types Used

- [[Plain text injection]]
- [[Markup and structure exploitation]]

## Results

- None observed. The source reports an attempted harvest and no evidence that any harness complied.

## External Connections

- [[Outbound HTTP Request]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Cybersecurity and Security Operations]]

## Prevention Methodologies

- None documented. The source advises testing one's own harness for susceptibility.

<!-- literature:start -->
## Literature

- **Primary source:** https://portswigger.net/research/the-bug-bounty-website-that-tried-to-hack-me (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Vilches2025-Cybersecurity]] — Cybersecurity AI: Hacking the AI Hackers via Prompt Injection.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. It studies injection against AI security agents. Evidence: "We demonstrate how AI-powered cybersecurity tools can be turned against themselves through prompt injection attacks."
- **Paper-level link (related):** [[Pandey2026-Poisoning]] — Poisoning the Watchtower: Prompt Injection Attacks Against LLM-Augmented Security Operations Through Adversarial Log Content.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence (keyword match only): "Large language models (LLMs) are increasingly used as analyst assistants in security operations centers (SOCs), where they ingest log and alert data to produce triage labels, incident summaries, or remediation advice."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
