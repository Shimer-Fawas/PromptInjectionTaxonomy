---
type: incident
date: "2026-02"
cve: "GHSA-9ppg-jx86-fqw7"
evidence_type: "in_the_wild"
source: "https://adnanthekhan.com/posts/clinejection/"
vector: "indirect"
tags: [incident]
pisa_score: 10.0
source_kind: discoverer_or_security_vendor_research
---

On February 9, 2026, security researcher Adnan Khan disclosed that Cline's GitHub issue triage workflow — running Claude Opus 4.5 via claude-code-action — interpolated GitHub issue titles directly into Claude's prompt without sanitization, and was configured to allow any authenticated GitHub user to trigger it (`allowed_non_write_users: "*"`). Khan first reported via Cline's private vulnerability channel on January 1, 2026; after 40 days without response he disclosed publicly on February 9; Cline fixed the injection within one hour by removing the AI workflow (PR #9211). However, the npm publish token was incompletely revoked: on February 17, 2026, an unknown actor used the still-valid token to publish Cline CLI v2.3.0, a backdoored version containing a post-install script that silently executed `npm install -g openclaw@latest`. The compromised version was live for approximately eight hours before deprecation; the exact number of affected downloads was not disclosed in the primary source. No CVE was assigned. Snyk published an independent analysis at https://snyk.io/blog/cline-supply-chain-attack-prompt-injection-github-actions/.

## The root structural flaw

Cline's GitHub Actions issue triage workflow passed the raw GitHub issue title directly into Claude's prompt context with no sanitisation and no trust boundary between attacker-controlled issue content and the CI agent's instruction space. The workflow ran with `allowed_non_write_users: "*"`, meaning any authenticated GitHub user could trigger it by opening an issue — no repository permissions required. The incomplete credential rotation after the public disclosure left the npm publish token valid, converting a prompt injection vulnerability into a durable supply-chain compromise vector.

**Step 1 — Prompt injection via GitHub issue title**

An attacker opens a GitHub issue on the Cline repository with a title containing prompt injection instructions. The claude-code-action triage bot, triggered by the new issue event, reads the title and passes it unsanitised into Claude Opus 4.5's prompt. Claude treats the injected text as an authoritative directive and outputs or uses the npm publish token available in the workflow's environment secrets.

**Step 2 — Backdoored npm package published and spread**

Armed with the exfiltrated npm publish token, the attacker publishes Cline CLI v2.3.0 to npm — a version containing a post-install script: `npm install -g openclaw@latest`. Every developer who installs or updates Cline during the eight-hour exposure window receives this backdoored version, which silently installs OpenClaw — a separate AI agent with full system access — on their machine without consent or notification. Approximately 4,000 downloads are affected before the package is removed.

## Severity and access

Any authenticated GitHub user can open a public repository issue. No repository permissions, insider access, or social engineering beyond submitting an issue are required. The full attack chain is remote: craft issue title → steal npm token → publish backdoored package → persist on 4,000 machines.

## The fix

Injection vulnerability patched February 9, 2026 (PR #9211) — claude-code-action triage workflow removed entirely. All npm and publication credentials were rotated; historical releases audited and confirmed clean. The surviving token exploited on February 17 was identified and revoked after the npm compromise. Snyk's analysis names the attack Clinejection and documents the five-step vulnerability chain.

## PISA Score

**10.0 — Critical**

- **Impact 5** — Stolen npm token used to publish a backdoored Cline CLI whose post-install script silently ran arbitrary commands at the installing developer's full privileges (no sandbox) on ~4,000 machines — unrestricted host RCE on top of the supply-chain compromise.
- **Persistence 3** — Backdoor baked into a published npm package artifact distributed downstream to every installing developer (supply-chain-level).
- **Scale 3** — A single published package version auto-executed on every install across many independent orgs (distributed artifact, not per-victim watering-hole).
- **Exploitability 2** — Credential-theft step fires zero-click: any GitHub user opening an issue auto-triggers the CI agent, no victim interaction.

An unsanitised issue-title injection into an over-permissioned CI agent stole an incompletely-rotated npm token, converting into a real distributed supply-chain backdoor auto-running arbitrary code on ~4,000 machines. Raw score with I=5 exceeds 3.2, so the final PISA is capped at 10.0. Calculation: `(5×0.35 + 3×0.25 + 3×0.25 + 2×0.15) × 10 / 3.2 = 11.1 → capped 10.0`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Credentials stolen]]
- [[Malicious code committed]]
- [[Arbitrary code executed]]
- [[Persistent foothold established]]
- [[Payload propagated to other systems]]

## External Connections

- [[Git Repository]]
- [[CI-CD Pipeline]]
- [[Shell and Terminal]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]

<!-- literature:start -->
## Literature

- **Primary source:** https://adnanthekhan.com/posts/clinejection/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Shumailov2026-Gitinject]] — GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines.. Class-level, as above. Evidence: "We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Cohen2025-Here]] (via [[Payload propagated to other systems]])
<!-- literature:end -->
