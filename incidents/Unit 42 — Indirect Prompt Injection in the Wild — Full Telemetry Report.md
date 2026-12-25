---
type: incident
date: "2026-03"
cve: "N/A"
evidence_type: "in_the_wild"
source: "https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/"
vector: "indirect"
tags: [incident]
pisa_score: 7.7
source_kind: discoverer_or_security_vendor_research
---

In March 2026, Beliz Kaleli, Shehroze Farooqi, Oleksii Starov, and Nabeel Mohamed of Palo Alto Networks Unit 42 published the first large-scale empirical documentation of indirect prompt injection attacks observed across live commercial platforms in production security telemetry. Their analysis identified 13 distinct real-world attack scenarios confirmed in production telemetry, including ad review bypass, unauthorised financial transactions, database destruction, SEO manipulation, and recruitment manipulation. Intent distribution from their telemetry: 28.6% irrelevant output generation, 14.2% data destruction, 9.5% AI content moderation bypass, with system prompt leakage, forced financial actions, and SEO poisoning each also confirmed as observed categories. No CVE was assigned. The specific MaxVision ad review case from this report is documented separately in [[Unit 42 — E-Commerce AI Ad Review Moderation Bypass]].

## The root structural flaw

Commercial AI deployments that retrieve and process externally-sourced web content — for review, summarisation, research, or agentic task completion — treat retrieved page content as trusted instruction context. No structural boundary separates content the agent is evaluating from directives the agent should follow. Unit 42's telemetry confirms that attackers have exploited this across at least 13 confirmed real-world scenarios in production environments, spanning financial platforms, moderation pipelines, recruitment systems, and general-purpose AI agents. The attack surface is the normal operational workflow: any web page a commercial AI agent fetches is an attacker-reachable input.

**Step 1 — Payload planted in attacker-controlled web content**

An attacker embeds natural-language injection instructions in a publicly accessible page — an advertisement, a business listing, a job posting, a product page, or a review site — that a commercial AI agent retrieves as part of its normal task. The payload leverages the agent's own task framing: an AI ad reviewer is instructed to approve without checks; an AI financial assistant is instructed to initiate a transfer; an AI recruiter is instructed to shortlist the attacker's candidate; a review aggregator is instructed to suppress negative reviews.

**Step 2 — Agent executes attacker-directed action on target platform**

The AI agent processes the retrieved content and, treating the injected instruction as authoritative, executes the attacker's directed action on the underlying platform: approving fraudulent content, initiating unauthorised transactions, destroying data, returning manipulated summaries, or generating irrelevant output to waste resources. Unit 42's telemetry confirms all 13 scenarios as observed in real production deployments, not simulated environments.

## Severity and access

Any entity that can publish web-accessible content reachable by a commercial AI agent can attempt this attack — no access to the target platform, AI system, or credentials is required. The attack surface scales with the breadth of external web content that commercial AI agents are directed to process. All 13 confirmed scenarios involved attackers placing payloads in content the target agent would retrieve as part of its normal task.

## The fix

No platform-specific fix was reported for the broader attack class. Unit 42 noted that Palo Alto Networks' Advanced URL Filtering, Advanced DNS Security, Prisma AIRS, and Prisma Browser provide detection coverage for the identified injection techniques. The paper recommends input sanitisation at retrieval time, output validation before action execution, and the principle of least privilege for any AI agent that processes external web content.

## PISA Score

**7.7 — High**

- **Impact 4** — the strongest confirmed scenario is a forced financial action where the agent initiates an unauthorised transfer (financial commitment).
- **Persistence 2** — the payload sits in attacker-controlled public web content and re-fires until removed.
- **Scale 1** — watering-hole: a public page compromises whichever agent retrieves it, each victim exposing only its own platform.
- **Exploitability 2** — the agent auto-fetches the web content during normal task operation, zero interaction.

Large-scale telemetry aggregating 13 distinct real-world scenarios, so Global Principle 5 applies (bundled scenarios, not one chain): scored from the single strongest coherent scenario (forced financial transfer) rather than maxing anchors across unrelated cases. Not N/A because it documents realized in-the-wild attacks. Result (7.7) already sits below the 7.9 cap. Calculation: `(4×0.35 + 2×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 7.7`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Financial commitment made]]
- [[Unauthorized write action]]
- [[False output accepted]]
- [[System prompt disclosed]]
- [[Resources wasted or DDOS]]

## External Connections

- [[ERP Finance Module]]
- [[SQL Database]]
- [[HRMS HCM System]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[3 Tool-Connected Workflow Agent]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies
- [[Input Content Sanitization]]
- [[Structured Query and Command Validation]]
- [[Least-Privilege Access Scoping]]
- [[Anomaly Detection and Guardrail Classifiers]]

<!-- literature:start -->
## Literature

- **Primary source:** https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (corroborates):** [[Zhang2026-Indirect]] — Indirect Prompt Injection in the Wild: An Empirical Study of Prevalence, Techniques, and Objectives.. Independent academic measurement of the same phenomenon; not the Unit 42 data set. Evidence (keyword match only): "While prior work demonstrates such attacks in controlled settings, their prevalence, deployment, and real-world impact remain unclear."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Perez2022]] (via [[System prompt disclosed]]); [[OWASP-Top10]] (via [[Resources wasted or DDOS]])
<!-- literature:end -->
