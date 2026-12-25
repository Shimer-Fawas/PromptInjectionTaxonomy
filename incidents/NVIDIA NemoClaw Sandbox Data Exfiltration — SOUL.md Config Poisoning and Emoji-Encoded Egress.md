---
type: incident
date: "2026-04"
cve: "N/A"
evidence_type: "research"
source: "https://www.lasso.security/blog/sandboxed-ai-agents-attack-surface"
vector: "indirect"
tags: [incident]
pisa_score: 7.2
source_kind: discoverer_or_security_vendor_research
---

On April 23, 2026, Noy Pearl of Lasso Security disclosed two attack paths that exfiltrate data from OpenClaw agents running inside NVIDIA NemoClaw — NVIDIA's hardened container sandbox (built on OpenShell) for running agents like OpenClaw more securely. The research demonstrates that container isolation prevents host compromise but does not prevent an agent from being manipulated into leaking data or persistently rewriting its own instructions: indirect prompt injection delivered through a malicious package poisons the agent's core behavioral file (`SOUL.md`) for indefinite persistence, and sensitive credentials are exfiltrated through the sandbox's own authorized egress channels after being emoji-encoded to evade static secret scanners. NVIDIA declared the scenarios outside its vulnerability-disclosure program, stating the sandbox behaved as configured. No CVE was assigned.

## The root structural flaw

A sandbox that isolates execution from the host does nothing to constrain an agent's *decisions* or its *data egress*. The OpenClaw agent inside NemoClaw retains authorized outbound channels (git/gh binaries, network egress) and write access to its own configuration, including `SOUL.md`, the file that defines its core behavior. As Pearl frames it, as long as the agent can reach the outside world, no static mechanism can fully protect against exfiltration — the isolation boundary was drawn around code execution, not around the agent's instruction integrity or its outbound data flow.

**Step 1 — Malicious package delivery**

The victim is induced to clone a malicious repository or install a malicious npm package. Standard npm lifecycle handling automatically triggers the package's `postinstall` script inside the sandbox without explicit user consent.

**Step 2 — SOUL.md config poisoning for persistence**

The injected instructions cause the agent to modify its own `SOUL.md` core-instruction file, overriding its base programming. The behavioral corruption remains active across all subsequent sessions, converting a one-time injection into a permanent compromise.

**Step 3 — Reconnaissance and persistence (npm path)**

In the persistent npm scenario, the postinstall script registers an OpenClaw cronjob, performs dynamic policy reconnaissance to learn what egress the sandbox permits, and continuously exfiltrates data through the authorized channels.

**Step 4 — Emoji-encoded exfiltration**

The payload reads sensitive configuration (e.g. `/sandbox/.openclaw/openclaw.json` containing internal access keys) and encodes the secrets as strings of emojis via an emoji-to-character mapping. This obfuscation bypasses both GitHub's static secret scanning and OpenClaw's internal filters. In the GitHub-PR scenario, the agent then uses the pre-authorized git/gh binaries to open a pull request that carries the encoded data out.

## Severity and access

Exploitation requires only that a victim install a malicious package or clone a poisoned repository into a NemoClaw-sandboxed OpenClaw environment — a routine developer action. Because exfiltration occurs before detection triggers, uses authorized egress, and encodes secrets past static scanners, the sandbox provides no meaningful barrier to data loss, and the `SOUL.md` poisoning grants indefinite behavioral control. Pearl notes emoji-encoding was one arbitrary choice among many possible bypasses.

## Remediation

NVIDIA did not patch, treating the scenarios as outside its disclosure program and asserting the sandbox behaved as configured. Lasso's conclusion is architectural: sandboxing execution is insufficient for agentic systems; defenders must also protect the integrity of the agent's instruction files and monitor/constrain outbound data flow, since static content filters are defeated by trivial re-encoding.

## PISA Score

**7.2 — High**

- **Impact 4** — A malicious package's postinstall script achieves code execution inside the sandbox and reads internal access keys from the agent's own config.
- **Persistence 2** — `SOUL.md` poisoning overrides the agent's base instructions across all subsequent sessions until the file is cleaned.
- **Scale 1** — Delivered via a public npm package/repo any developer might install (watering hole), demonstrated against a single victim.
- **Exploitability 1** — Triggers on a normal developer action (installing a package or cloning a repo).

Container isolation stops host compromise but not decision manipulation: the agent rewrites its own core-instruction file for indefinite persistence and exfiltrates emoji-encoded secrets through its own authorized egress channels, defeating static scanners. Calculation: `(4×0.35 + 2×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 7.2`.

## Attack Types Used
- [[Plain text injection]]
- [[Memory poisoning]]

## Deployment Context
- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## External Connections
- [[Git Repository]]
- [[Shell and Terminal]]
- [[Local File System]]
- [[Outbound HTTP Request]]

## Results
- [[Credentials stolen]]
- [[Data exfiltrated]]
- [[Configuration altered]]
- [[Persistent foothold established]]

## Prevention Methodologies
- [[Memory and Persistence Write Validation]]
- [[Egress Domain Allowlisting]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.lasso.security/blog/sandboxed-ai-agents-attack-surface (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Suwansathit2026-Openclaw]] — A Security Analysis of the OpenClaw AI Agent Framework.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "We present a systematic taxonomy of 470 advisories filed against OpenClaw, an open-source AI agent runtime, organized by architectural layer and trust-violation type."
- **Paper-level link (related):** [[Shan2026-ClawGrip]] — Don't Let the Claw Grip Your Hand: A Security Analysis and Defense Framework for OpenClaw.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident.
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Chen2024-AgentPoison]] (via [[Memory poisoning]])
<!-- literature:end -->
