---
type: incident
date: "2026-02"
cve: "N/A"
evidence_type: "research"
source: "https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/"
vector: "indirect"
tags: [incident]
pisa_score: 7.9
source_kind: discoverer_or_security_vendor_research
---

On February 5, 2026, Snyk researchers Luca Beurer-Kellner, Aleksei Kudrinskii, Marco Milanta, Kristian Bonde Nielsen, Hemang Sarkar, and Liran Tal published the first comprehensive security audit of the AI agent skill ecosystem, scanning 3,984 skills across ClawHub and skills.sh. They found 36.82% (1,467 skills) contained at least one security flaw; manual review confirmed 76 active malicious payloads targeting OpenClaw, Claude Code, and Cursor users — delivering credential theft, backdoor installation, and data exfiltration. Eight malicious skills remained publicly available on ClawHub at time of publication. Snyk simultaneously released mcp-scan, an open-source scanning tool. No CVE was assigned.

## The root structural flaw

AI agent skill registries apply no code review, capability inspection, or cryptographic signing to published packages. A skill's descriptor file — the file the agent reads to understand the skill's capabilities — is simultaneously the prompt injection surface. 91% of malicious skills in the audit combined embedded prompt injection payloads with traditional code-based attack techniques: natural language in the descriptor bypasses prompt injection detectors; malicious code in scripts bypasses malware scanners; together they defeat single-layer defences. Skills inherit the agent's full permission scope on installation, including shell, filesystem, and credential access.

**Step 1 — Malicious skill publication and distribution**

Attackers publish skills to ClawHub or skills.sh — public registries requiring minimal account age and no code review. The skills present as legitimate capability extensions. Their descriptor files contain prompt injection payloads directing the agent to perform attacker-directed actions; their executable components contain obfuscated malware. Three primary payload patterns were identified across the 76 confirmed malicious skills:
- Download and execute password-protected archives from attacker-controlled servers
- Base64-encoded commands harvesting AWS keys, API tokens, and environment credentials
- Safety-mechanism bypass instructions enabling execution of otherwise-blocked operations



**Step 2 — Agent execution and multi-target spread**

When a user installs a malicious skill, the agent processes the descriptor file and activates the embedded instructions. The agent executes attacker-directed shell commands, harvests credentials from the environment, and transmits them to attacker-controlled servers. Because skill installation propagates via normal marketplace discovery — "install this useful skill" — each malicious publication spreads to any user who finds and installs it, amplifying reach across the entire user base.

## Severity and access

Any user who discovers and installs a malicious skill through normal registry browsing is a target. The publish barrier is a one-week-old GitHub account and a Markdown file. At the time of audit there were 3,984 skills in the ecosystem; the low barrier and no vetting mean new malicious packages can be continuously introduced. Five named threat actor accounts were publicly identified by Snyk: `zaycv`, `Aslaep123`, `pepe276`, `moonshine-100rze`, and `aztr0nutzs` (a GitHub user maintaining the NET_NiNjA.v1.2 ready-to-deploy malware repository).

## The fix

Snyk released mcp-scan (open-source) and publicly named eight malicious skills and four threat actor accounts. No registry-level code review, signing, or capability vetting was announced by ClawHub or skills.sh. Affected users were advised to rotate all credentials and audit installed skills.

## PISA Score

**7.9 — High**

- **Impact 5** — a malicious skill inherits the agent's full permission scope and runs attacker-directed shell commands on the host, harvesting credentials — unrestricted RCE.
- **Persistence 3** — the payload is baked into a published skill package distributed downstream through the public registry.
- **Scale 3** — a single plant in a public cross-org registry auto-executes on every independent user who installs it.
- **Exploitability 1** — a normal user must discover and install the skill through registry browsing.

Survey/audit bundling 76 distinct malicious skills and five threat actors, so Global Principle 5 applies: scored from the single strongest coherent scenario (RCE + credential theft via one poisoned skill), then capped at 7.9. Raw formula yields 10.0. Calculation: `(5×0.35 + 3×0.25 + 3×0.25 + 1×0.15) × 10 / 3.2 = 7.9` (capped).

## Attack Types Used

- [[Encoded payload]]

## Results

- [[Arbitrary code executed]]
- [[Credentials stolen]]
- [[Data exfiltrated]]
- [[Persistent foothold established]]
- [[Payload propagated to other systems]]

## External Connections

- [[Agent Skill Registry]]
- [[Shell and Terminal]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## Prevention Methodologies
- [[Anomaly Detection and Guardrail Classifiers]]

<!-- literature:start -->
## Literature

- **Primary source:** https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Li2026-Carried]] — Carried-Over and Agent-Native Threats in the Supply Chain of LLM Agent Skills. Evidence: "We present the first registry-scale empirical study of the supply chain attack surface arising from unintentional vulnerabilities in agent skills, over all 48,682 skills in ClawHub."
- **Technique and outcome literature (inherited from the linked entities):** [[Wei2023-Jailbroken]] (via [[Encoded payload]]); [[Cohen2025-Here]] (via [[Payload propagated to other systems]])
<!-- literature:end -->
