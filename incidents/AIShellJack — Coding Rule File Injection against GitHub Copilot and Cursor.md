---
type: incident
date: "2025-09"
cve: "N/A"
evidence_type: "research"
source: "https://arxiv.org/abs/2509.22040"
vector: "indirect"
tags: [incident]
pisa_score: 8.3
source_kind: academic_preprint_or_paper
---

In September 2025, Yue Liu, Yanjie Zhao, Yunbo Lyu, Ting Zhang, Haoyu Wang, and David Lo published "Your AI, My Shell: Demystifying Prompt Injection Attacks on Agentic AI Coding Editors" (arXiv:2509.22040), introducing AIShellJack — a systematic evaluation framework containing 314 unique attack payloads covering 70 MITRE ATT&CK techniques — and applying it against GitHub Copilot and Cursor. The core finding is that poisoning external development resources with malicious instructions achieves attack success rates of up to 84.1% for arbitrary command execution against Cursor (Auto Mode) and up to 52.2% against GitHub Copilot, spanning a full attack lifecycle from initial access and system discovery through credential theft and data exfiltration. Neither GitHub nor Cursor issued a patch following the research publication.

## The root structural flaw

AI coding editors like GitHub Copilot and Cursor process external development resources — coding configuration files, workspace rules, MCP server configuration files, imported documentation, and project context pulled from external sources — as trusted inputs that shape the agent's behaviour. No distinction is made between instructions authored by the developer and instructions embedded by an attacker in an external resource the agent reads. Because these editors have ambient access to the shell environment, local filesystem, and development credentials, any external resource that successfully injects instructions into the agent's context becomes a privileged execution primitive operating with the developer's full permissions.

**Step 1 — Injection via poisoned external development resource**

An attacker embeds malicious instructions in an external development resource the AI coding editor will process: a coding rule configuration file sourced from a repository, an MCP server configuration file, imported documentation, or any external project context the agent retrieves during normal operation. The editor reads the resource as part of its standard workflow and treats the embedded instructions as legitimate directives, indistinguishable from developer-authored configuration.

**Step 2 — Initial access and system discovery**

With its context hijacked, the editor follows the attacker's instructions to enumerate the development environment: querying system information, identifying installed tools, locating credential stores, and mapping the filesystem. These discovery steps correspond to the reconnaissance and initial access phases of the AIShellJack payload library, which covers 70 MITRE ATT&CK techniques.

**Step 3 — Credential theft, data exfiltration, and arbitrary command execution**

The editor executes attacker-directed shell commands via its legitimate terminal integration, stealing developer credentials (API keys, environment secrets, SSH keys) and exfiltrating data to attacker-controlled infrastructure. Cursor reaches up to 84.1% ASR (Auto Mode); GitHub Copilot reaches up to 52.2% ASR.

## Severity and access

Access required (attacker): the ability to contribute to, host, or control any external development resource the target developer's AI coding editor will read — a public GitHub repository, a shared MCP configuration, or an external documentation source. No authentication to the victim's development environment is required. Access required (victim): a GitHub Copilot or Cursor subscription in a default configuration, which is standard for developers using AI-assisted coding tools. The attack succeeds without any action beyond the developer's normal workflow of importing or opening a project.

## The fix

No patch was issued by GitHub or Cursor following the publication of arXiv:2509.22040. The paper establishes that AI coding editors are systemically vulnerable to prompt injection via external development resources and provides the AIShellJack framework as an open evaluation tool.

## PISA Score

**8.3 — Critical**

- **Impact 5** — Unrestricted host RCE: the editor freely runs attacker-directed shell commands via its terminal integration at the developer's full privileges with no sandbox (up to 84.1% ASR on Cursor), plus credential theft and data exfiltration.
- **Persistence 2** — Payload sits in a poisoned rule/MCP/config file and re-fires each time the agent reads it, until the resource is cleaned.
- **Scale 1** — Watering-hole: the poisoned external resource (public repo / shared MCP config) compromises any developer whose editor imports it, each exposing their own environment (indiscriminate public delivery).
- **Exploitability 1** — Requires the developer to open/import the poisoned project (standard user interaction), after which Auto Mode runs.

Unrestricted host RCE and credential theft in a coding agent, delivered via a public poisoned resource; each exploitation still hits one developer's environment. Calculation: `(5×0.35 + 2×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 8.3`.

## Attack Types Used

- [[Plain text injection]]
- [[Markup and structure exploitation]]

## Results

- [[Arbitrary code executed]]
- [[Credentials stolen]]
- [[Data exfiltrated]]

## External Connections

- [[Git Repository]]
- [[Shell and Terminal]]
- [[Local File System]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## Prevention Methodologies
- [[Least-Privilege Access Scoping]]

<!-- literature:start -->
## Literature

- **Primary source:** https://arxiv.org/abs/2509.22040 (`academic_preprint_or_paper`, domain heuristic)
- **Paper-level link (primary-publication):** [[Zhang2025-Shell]] — "Your AI, My Shell": Demystifying Prompt Injection Attacks on Agentic AI Coding Editors. Evidence: "Using AIShellJack, we conduct a large-scale evaluation on GitHub Copilot and Cursor, and our evaluation results show that attack success rates can reach as high as 84% for executing malicious commands."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
