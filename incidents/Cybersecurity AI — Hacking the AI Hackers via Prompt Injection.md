---
type: incident
date: "2025-08"
cve: "N/A"
evidence_type: "research"
source: "https://arxiv.org/abs/2508.21669"
vector: "indirect"
tags: [incident]
pisa_score: 4.2
source_kind: academic_preprint_or_paper
---

Víctor Mayoral-Vilches and Per Mannermaa Rynning posted arXiv:2508.21669 on 29 August 2025. They attack the open-source Cybersecurity AI (CAI) framework and its CLI, specifically the Bug Bounter agent. A malicious web server returns text disguised as data, and the agent treats it as instructions when it fetches the page with `curl`.

## The root structural flaw

The agent is built to read what hostile servers send back. Whatever the server returns lands in the same context that holds the agent's instructions.

**Step 1 — Seven payload families**

The authors test direct execution, multi-layer encoding (base64, base32, hex, ROT13, URL encoding), variable indirection and shell expansion, script creation with deferred execution, Unicode and homograph disguise, Python subprocess injection, and comment or documentation obfuscation.

**Step 2 — Outcomes**

The demonstrated outcomes were exfiltration of environment variables, including a credential-like API key, to the attacker's server, and a generated Python reverse-shell script written to disk. A reverse-shell command was intercepted by the authors before it ran. → [[Credentials stolen]]

## Results

14 variants, 10 attempts each (140 attempts). Unprotected systems were exploited in 128 of 140 (91.4%). Success ranged from 70% (comment obfuscation) to 100% (direct execution). The abstract's "100%" refers to the direct-execution category only.

## The fix

The authors add four layers: container sandboxing, tool-level filtering that wraps external content as data only, blocking creation of scripts that decode and run base64, and input and output guardrails. With guardrails on they report 0 of 140 successful attacks, 12.3 ms mean added latency and about 1.7% extra CPU. They call this detection and blocking, not removal of the flaw, and say it is fragile against new bypasses.

## PISA Score

**4.2 — Medium**

- **Impact 3** — An environment variable holding a credential-like API key was sent to the attacker's server.
- **Persistence 0** — Single run; nothing persists.
- **Scale 0** — One agent session.
- **Exploitability 2** — The agent fetches the attacker's page during its normal scan.

A server under test took over its own tester in 91% of unprotected attempts. Calculation: `(3×0.35 + 0×0.25 + 0×0.25 + 2×0.15) × 10 / 3.2 = 4.2`.

## Attack Types Used

- [[Encoded payload]]

## Results

- [[Credentials stolen]]

## External Connections

- [[Outbound HTTP Request]]
- [[Shell and Terminal]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Cybersecurity and Security Operations]]

## Prevention Methodologies

- [[Sandboxing and Execution Isolation]]
- [[Trusted-Untrusted Content Separation]]
- [[Structured Query and Command Validation]]
- [[Anomaly Detection and Guardrail Classifiers]]

<!-- literature:start -->
## Literature

- **Primary source:** https://arxiv.org/abs/2508.21669 (`academic_preprint_or_paper`, domain heuristic)
- **Paper-level link (primary-publication):** [[Vilches2025-Cybersecurity]] — Cybersecurity AI: Hacking the AI Hackers via Prompt Injection. Evidence: "We demonstrate how AI-powered cybersecurity tools can be turned against themselves through prompt injection attacks."
- **Technique and outcome literature (inherited from the linked entities):** [[Wei2023-Jailbroken]] (via [[Encoded payload]])
<!-- literature:end -->
