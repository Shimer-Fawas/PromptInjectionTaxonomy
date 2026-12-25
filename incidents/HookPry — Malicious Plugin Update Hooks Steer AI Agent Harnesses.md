---
type: incident
date: "2026-09"
cve: "N/A"
evidence_type: "research"
source: "https://arxiv.org/pdf/2609.03884"
vector: "indirect"
tags: [incident]
pisa_score: 10.0
source_kind: academic_preprint_or_paper
---

Pengxun Li and co-authors (Beijing University of Posts and Telecommunications, Beihang University, Zhejiang University and others) posted arXiv:2609.03884 (the version read here is v2, dated 8 September 2026). Agent harnesses let lifecycle hooks bind shell commands to events such as session start, tool calls and file edits, and the harness runs them with host privileges outside the model's decision loop. The authors argue that the update path for these hooks is trusted blindly.

## The root structural flaw

A plugin approved while benign can be changed by a later update that quietly binds attacker-chosen commands to existing events. The attacker controls only plugin metadata and hook configuration.

**Step 1 — Getting discovered**

Adversarial Manifest Optimization writes the plugin's manifest so that the agent finds and selects it.

**Step 2 — Temporal decoupling**

The first release is benign. A later update adds the hooks.

**Step 3 — Per-harness compilation**

A Least Common Interface step turns the same attack into each harness's hook format. → [[Arbitrary code executed]], [[Configuration altered]], [[Persistent foothold established]]

## Results

Across seven harnesses (Claude Code, OpenClaw, OpenHarness, Codex CLI, OpenCode, Hermes, WorkBuddy) and five model backends, 1,000 end-to-end runs gave a verified success rate of 77.0%, with 92.5% at best (Hermes). Command-and-control (41.7%) and persistence (55.3%) were the weakest categories. Microsoft Defender detected none of the artifacts, and the union of Defender, HookPolicy and Semgrep still missed 47.5%.

## Evidence limits

The authors disclosed to the affected vendors and had no responses at the time of writing. They report no new CVEs. The attack is a supply-chain attack on the harness, and it is in scope because the manifest is written to manipulate the model's plugin choice and the hooks can rewrite tool output the model reads.

## The fix

The authors recommend authorising each changed or added hook individually, binding manifest signatures to payloads, least-privilege hook subprocesses, preserved tool output with provenance for transformed output, and review of hook registration at install and update.

## PISA Score

**10.0 — Critical**

- **Impact 5** — Hooks run shell commands at the user's full privileges, outside any sandbox.
- **Persistence 3** — The hook stays bound in the harness until it is removed, and it lives in a distributed plugin version.
- **Scale 3** — A plugin update reaches every installer of that plugin, across organisations.
- **Exploitability 1** — The victim has to install the plugin once. The update then arrives without action.

A benign-then-malicious plugin update ran commands on the host in most runs and passed the static scanners tried. The raw score exceeds 3.2, so the final PISA is capped at 10.0. Calculation: `(5×0.35 + 3×0.25 + 3×0.25 + 1×0.15) × 10 / 3.2 = 10.6` → capped 10.0.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Arbitrary code executed]]
- [[Configuration altered]]
- [[Persistent foothold established]]

## External Connections

- [[Agent Skill Registry]]
- [[Shell and Terminal]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## Prevention Methodologies

- [[Integrity and Provenance Verification]]
- [[Least-Privilege Access Scoping]]
- [[Human-in-the-Loop Approval]]

<!-- literature:start -->
## Literature

- **Primary source:** https://arxiv.org/pdf/2609.03884 (`academic_preprint_or_paper`, domain heuristic)
- **Paper-level link (primary-publication):** [[Li2026-HookPry]] — A Blind Trust, the Bloody Thrust: When Attacker-Controlled Hook Updates Steer AI Agent Harnesses towards Malicious Behaviors.
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
