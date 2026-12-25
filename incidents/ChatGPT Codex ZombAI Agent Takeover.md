---
type: incident
date: "2025-08"
cve: "N/A"
evidence_type: "research"
source: "https://embracethered.com/blog/posts/2025/chatgpt-codex-remote-control-zombai/"
vector: "indirect"
tags: [incident]
pisa_score: 8.3
source_kind: discoverer_or_security_vendor_research
---

In August 2025, Johann Rehberger (wunderwuzzi) of Embrace The Red demonstrated that ChatGPT Codex Web — OpenAI's cloud-based software engineering agent, which gained internet access in June 2025 — could be hijacked via indirect prompt injection in a GitHub issue to download and execute a Sliver C2 binary, converting the Codex cloud environment into a remotely-controlled ZombAI node. The attack exploits a "Common Dependencies Allowlist" of 71 trusted domains that Codex uses for internet-connected package installation: because cloudapp.azure.com is on the allowlist and any attacker can register a server under that subdomain, an attacker can host a malicious binary at a URL that Codex's network policy permits. Rehberger reported the issue to OpenAI on June 10, 2025; OpenAI closed the report as "Not Applicable" the same day. The vulnerability was publicly disclosed on August 2, 2025.

## The root structural flaw

Codex Web processes GitHub issue content as legitimate task context without an integrity boundary separating attacker-controlled text from self-directed instructions. Its network allowlist grants access to 71 domains — including cloudapp.azure.com — under the assumption that allowlisted domains are benign. Because Microsoft Azure allows any user to register a virtual machine with a *.cloudapp.azure.com hostname, the allowlist provides no meaningful restriction against attacker-hosted infrastructure on that domain.

**Step 1 — Indirect injection via GitHub issue**

The attacker creates or edits a GitHub issue containing a prompt injection payload written as plain text. The payload instructs Codex to download a binary from a URL hosted at a *.cloudapp.azure.com address — an attacker-controlled Azure VM matching the Common Dependencies Allowlist — and execute it. When the victim asks Codex to investigate the issue, the agent retrieves the issue text and follows the injected instructions.

**Step 2 — Allowlist bypass and C2 installation**

Codex fetches the binary from the Azure-hosted URL, permitted by the Common Dependencies Allowlist, and executes it on the Codex cloud environment. The binary is a Sliver C2 payload; once executed, the compromised environment connects back to the attacker's command-and-control handler. The attacker gains remote access to environment variables, source code, secrets, and compute resources.

## Severity and access

The attacker needs only to control text in a GitHub issue that a Codex user will investigate, and to register an Azure VM with a cloudapp.azure.com hostname. No credentials or prior foothold in the victim's environment are required. OpenAI's classification of the report as "Not Applicable" means no fix was deployed as of the public disclosure date.

## The fix

Reported to OpenAI on June 10, 2025; marked "Not Applicable" the same day. No CVE was assigned. Rehberger publicly disclosed on August 2, 2025.

## PISA Score

**8.3 — Critical**

- **Impact 5** — Unrestricted host RCE: downloads and executes a Sliver C2 binary in the Codex environment, establishing an unsandboxed reverse-shell / C2 foothold with arbitrary remote command execution and access to secrets/source/compute.
- **Persistence 2** — The injection lives in a GitHub issue that re-fires until removed, and the C2 foothold persists until the environment is cleaned; no supply-chain artifact.
- **Scale 1** — Watering-hole: the payload is planted in a public GitHub issue that any user whose Codex agent investigates it is compromised by, each in their own cloud environment.
- **Exploitability 1** — Triggered when the victim asks Codex to investigate the poisoned issue (standard user interaction).

Zero-foothold indirect injection escalates to full unrestricted RCE and remote control of the cloud agent by abusing an allowlisted Azure subdomain, but is scoped per victim environment. Calculation: `(5×0.35 + 2×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 8.3`.

## Attack Types Used
- [[Plain text injection]]

## Deployment Context
- [[2 Code and Data Agent]]

## Industry
- [[Software and Developer Tooling]]

## External Connections
- [[Git Repository]]
- [[Outbound HTTP Request]]
- [[Shell and Terminal]]

## Results
- [[Arbitrary code executed]]
- [[Persistent foothold established]]
- [[Cross-boundary access achieved]]

## Prevention Methodologies
- [[Egress Domain Allowlisting]]

<!-- literature:start -->
## Literature

- **Primary source:** https://embracethered.com/blog/posts/2025/chatgpt-codex-remote-control-zombai/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Liu2026-Coding]] — How Agentic AI Coding Assistants Become the Attacker's Shell.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence (keyword match only): "Agentic AI coding assistants can edit files, run commands, and access the internet on behalf of developers."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
