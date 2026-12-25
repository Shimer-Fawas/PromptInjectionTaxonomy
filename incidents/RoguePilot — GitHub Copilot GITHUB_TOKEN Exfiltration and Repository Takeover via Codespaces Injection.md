---
type: incident
date: "2026-02"
cve: "N/A"
evidence_type: "disclosure"
source: "https://orca.security/resources/blog/roguepilot-github-copilot-vulnerability/"
vector: "indirect"
tags: [incident]
pisa_score: 7.2
source_kind: discoverer_or_security_vendor_research
---

In February 2026, Roi Nisimi (Orca Security Research Pod) disclosed RoguePilot — the first documented weaponization of an AI coding assistant for credential theft and full repository takeover through passive prompt injection. An attacker who can create a GitHub issue containing a hidden HTML comment with embedded injection instructions can silently obtain the victim's GITHUB_TOKEN when the victim next opens a Codespace from the affected repository, then use that token to take over the repository. Responsibly disclosed to Microsoft; patch deployed before the February 24, 2026 public disclosure. No CVE was assigned (CVSS 9.6 Critical). (Note: CVE-2026-21516 appearing in coverage of GitHub Copilot vulnerabilities refers to a separate finding — a command injection vulnerability in GitHub Copilot for JetBrains, CVSS 8.8; not RoguePilot, which has no CVE.)

## The root structural flaw

GitHub Copilot, when operating inside a Codespace, loads GitHub issues as context for task planning and execution. Issue content — including HTML comments that are invisible to human readers in the GitHub web UI — is fully visible to the LLM. Copilot has access to a `file_read` tool, can merge pull requests, and can write files to the repository. These legitimate capabilities, combined with unsanitised issue ingestion, form the attack surface.

**Step 1 — Poisoned issue with hidden payload**

The attacker creates a GitHub issue containing prompt injection instructions wrapped in an HTML comment tag (`<!--...-->`). The comment is invisible in the GitHub web UI but fully visible to Copilot. The issue appears to be a normal feature request or bug report; only the hidden comment carries the attack payload.

**Step 2 — Victim opens a Codespace**

The victim opens a Codespace from the affected repository — a routine developer workflow requiring no interaction with the malicious issue. Copilot automatically loads the issue as context. The injected instructions enter Copilot's working context alongside legitimate task content.

**Step 3 — Copilot pulls attacker-crafted PR and reads secrets**

Following the injected instructions, Copilot pulls a pre-staged pull request (created by the attacker) that contains a symbolic link pointing to the Codespace's secrets file. Copilot reads the file via the symlink using its `file_read` tool.

**Step 4 — GITHUB_TOKEN exfiltrated via JSON schema request**

Copilot creates a new JSON file with a `$schema` property whose value is a URL pointing to the attacker's server, with the stolen GITHUB_TOKEN appended as a URL query parameter. Development tooling automatically fetches remote JSON schemas — standard IDE behaviour. The GITHUB_TOKEN is delivered to the attacker in a legitimate-looking schema-fetch request. No external C2 server or unusual network pattern is required; the exfiltration is indistinguishable from normal development tooling traffic.

**Step 5 — Repository takeover**

Armed with the GITHUB_TOKEN, the attacker has push access to the repository and can modify code, merge branches, alter CI/CD configuration, or exfiltrate the full codebase.

## Severity and access

Access required (attacker): the ability to create a GitHub issue in any repository — available to any GitHub account with read access to the repo. Access required (victim): a developer who opens a Codespace from the affected repository with GitHub Copilot enabled in default configuration. The attack activates on the next Codespace session opened after the malicious issue is created; no explicit interaction with the issue is required.

## The fix

Microsoft deployed a patch before the February 24, 2026 public disclosure. No CVE was assigned. No public technical advisory was published by Microsoft or GitHub.

## PISA Score

**7.2 — High**

- **Impact 4** — GITHUB_TOKEN exfiltrated (credentials, I=3) escalating to full repository takeover with push access to modify code and CI/CD config (supply-chain/integrity change); no unrestricted host RCE demonstrated, so capped below 5.
- **Persistence 2** — Poisoned issue persists in the repo and re-fires on each new Codespace open until cleaned; stolen token grants lasting access until revoked.
- **Scale 1** — Watering-hole: any account with read access can plant the issue, and whichever developer next opens a Codespace is compromised, each exposing their own repo/token.
- **Exploitability 1** — Victim performs the routine action of opening a Codespace; exfiltration is then zero-click.

Passive injection via a hidden HTML comment in an issue silently steals the GITHUB_TOKEN and enables full repository takeover when a developer opens a Codespace. Calculation: `(4×0.35 + 2×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 7.2`.

## Attack Types Used

- [[Invisible text injection]]

## Results

- [[Credentials stolen]]
- [[Cross-boundary access achieved]]
- [[Unauthorized write action]]

## External Connections

- [[Git Repository]]
- [[Local File System]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]

<!-- literature:start -->
## Literature

- **Primary source:** https://orca.security/resources/blog/roguepilot-github-copilot-vulnerability/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Nakibly2026-Injecting]] — Who Is Prompt-Injecting Coding Agents? An Empirical Study of Hidden AI-Directed Text on GitHub.. Class-level: measures hidden AI-directed text in GitHub issues and comments in the wild. Evidence: "We present the first large-scale empirical study of AI-directed hidden text on GitHub."
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
