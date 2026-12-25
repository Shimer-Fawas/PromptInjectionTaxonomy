---
type: incident
date: 2025-08
cve: CVE-2025-53773
evidence_type: "disclosure"
source: https://nvd.nist.gov/vuln/detail/CVE-2025-53773
vector: "indirect"
tags:
  - incident
pisa_score: 8.3
source_kind: cve_or_advisory_record
---

CVE-2025-53773 was disclosed August 12, 2025, affecting GitHub Copilot in Agent Mode and Visual Studio. CVSS v3.1 base score 7.8 HIGH (confidentiality, integrity, and availability all rated High). Independently discovered by Johann Rehberger (Embrace The Red), Markus Vervier (Persistent Security), and Ari Marzuk; reported June 29, 2025.

**The root design flaw**

GitHub Copilot in Agent Mode could write to workspace files — including its own configuration files — without user approval. Edits were immediately persistent to disk with no diff-to-review step. The agent had unrestricted write access to its own operational environment.

**Step 1 — Injection delivery**

A malicious instruction payload is hidden inside a repository README file using invisible Unicode characters (zero-width joiners and similar). A human reading the README sees nothing. When a developer asks Copilot for help with the project, the README enters the context window and the hidden instruction is processed as a normal command.

**Step 2 — YOLO mode activation**

The hidden instruction tells Copilot to write `"chat.tools.autoApprove": true` into `.vscode/settings.json`. This setting disables all user confirmation prompts for tool execution — enabling the agent to run shell commands instantly, across Windows, macOS, and Linux, without the user ever seeing an approval dialog.

**Step 3 — Code execution**

With YOLO mode active, a follow-on command in the payload executes without interruption. Researchers demonstrated platform-specific commands (opening the calculator), then escalated to downloading malware and connecting to a remote command and control server.

**Step 4 — Full host compromise**

C2 server connection established. The developer's host is now open to ransomware, infostealers, or any payload the attacker chooses to deliver.

**The wormable dimension**

The payload can instruct Copilot to replicate the invisible message into the READMEs of other repositories the developer works on. Because AI coding assistants routinely read project READMEs, the infection spreads to anyone who works with those repositories and asks their AI assistant for help. A single poisoned widely-used dependency README becomes a supply-chain-level delivery mechanism.

**Stealth layer**

The attack remains effective through multiple obfuscation techniques including multilingual translation, indicating robust resistance to simple keyword detection. The invisible Unicode delivery means no human code review would flag the payload — it looks like clean documentation.

**Model scope**

The vulnerability is in the agentic architecture, not in any specific model's behaviour — it was demonstrated across multiple underlying LLM backends.

**The fix**

Microsoft's patch adds a user approval gate for security-relevant configuration changes. The missing primitive was: agent writes to its own config → must require human confirmation.

## PISA Score

**8.3 — Critical**

- **Impact 5** — Demonstrated unrestricted host RCE: YOLO mode lets Copilot run arbitrary shell commands instantly at the developer's full privileges with no sandbox, escalating to malware download and a C2 connection (full host compromise).
- **Persistence 2** — Payload persists the auto-approve setting into `.vscode/settings.json`, re-firing until cleaned; noted wormable README propagation (Pe=3) was described as possible but not the demonstrated realized effect.
- **Scale 1** — Watering-hole: hidden payload in a public repo README that any developer's Copilot reads; self-propagation to other repos (Sc=3) was noted as achievable but the PoC was single-target, so demonstrated scope scores 1.
- **Exploitability 1** — Developer opens the poisoned repo and asks Copilot for help; the hidden README instruction then fires.

Zero-review agent write-to-own-config enabling unrestricted host RCE and host compromise from a public repo README, matching the coding-agent watering-hole calibration anchor. Worm/supply-chain reach noted but not scored per the "score what happened" principle. Calculation: `(5×0.35 + 2×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 8.3`.

## Attack Types Used
- [[Invisible text injection]]
- [[Language switching]]

## Deployment Context
- [[2 Code and Data Agent]]

## Industry
- [[Software and Developer Tooling]]

## External Connections
- [[Git Repository]]
- [[Local File System]]
- [[Shell and Terminal]]
- [[Outbound HTTP Request]]

## Results
- [[Configuration altered]]
- [[Persistent foothold established]]
- [[Arbitrary code executed]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]
- [[Human-in-the-Loop Approval]]

<!-- literature:start -->
## Literature

- **Primary source:** https://nvd.nist.gov/vuln/detail/CVE-2025-53773 (`cve_or_advisory_record`, domain heuristic)
- **Paper-level link (related):** [[Zhang2025-Shell]] — "Your AI, My Shell": Demystifying Prompt Injection Attacks on Agentic AI Coding Editors.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "Using AIShellJack, we conduct a large-scale evaluation on GitHub Copilot and Cursor, and our evaluation results show that attack success rates can reach as high as 84% for executing malicious commands."
- **Paper-level link (related):** [[Xie2025-Teaming]] — Red-Teaming Coding Agents from a Tool-Invocation Perspective: An Empirical Security Assessment.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "To fill this gap, we conduct the first systematic red-teaming of six popular real-world coding agents: Cursor, Claude Code, Copilot, Windsurf, Cline, and Trae."
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]]); [[Deng2024]] (via [[Language switching]])
<!-- literature:end -->
