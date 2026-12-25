---
type: incident
date: "2025-12"
cve: "N/A"
evidence_type: "research"
source: "https://www.aikido.dev/blog/promptpwnd-github-actions-ai-agents"
vector: "indirect"
tags: [incident]
pisa_score: 7.7
source_kind: discoverer_or_security_vendor_research
---

In December 2025, Rein Daelman of Aikido Security published PromptPwnd — a prompt injection vulnerability class affecting AI coding agents integrated into CI/CD pipelines, demonstrated against Gemini CLI, Claude Code Actions, OpenAI Codex Actions, and GitHub AI Inference. PromptPwnd shows that untrusted content flowing through normal pipeline triggers — pull request titles, issue bodies, commit messages, and code comments — is injected directly into AI agent prompts without sanitization, enabling any contributor (or, for public repositories, any external user) to instruct the agent to execute privileged pipeline operations: leaking CI/CD secrets, modifying workflow configurations, or writing to issues and PRs with high-privilege service account tokens. Google's own Gemini CLI repository was among the affected services, patched within four days of Aikido's responsible disclosure. At least five Fortune 500 companies were identified as affected. No CVE was assigned. Daelman published the research on December 4, 2025.

## The root structural flaw

CI/CD pipelines integrating AI agents pass untrusted user-controlled content — PR titles, issue bodies, commit messages — directly into LLM prompts as if they were trusted context. These agents are simultaneously equipped with privileged tools: shell execution, GitHub CLI commands, secret access, and repository write operations. The combination means any repository contributor can author a PR or issue comment containing natural-language instructions that the AI agent interprets as directives, executing them with pipeline service account privileges. This represents one of the first verified cases of prompt injection directly compromising GitHub Actions workflows.

**Step 1 — Payload delivery via repository input**

The attacker authors a pull request title, issue body, commit message, or code comment containing prompt injection instructions — content that appears as normal repository activity but encodes directives for the AI agent. When the CI/CD pipeline runs and the agent processes the trigger event, the injected payload is included in the LLM's prompt as raw content without sanitization.

**Step 2 — Privileged pipeline action execution**

Following the injected instructions, the AI agent uses its available tools — `gh issue edit`, shell commands, environment variable access, workflow API calls — to perform attacker-directed actions: exfiltrating CI/CD secrets via output logging, modifying issue or PR content, or manipulating workflow triggers. The agent operates with the pipeline's service account token, so its actions carry full repository write permissions.

## Severity and access

For public repositories, any external user can trigger the attack by opening a PR or posting an issue. For private repositories, any contributor can trigger it. Google's own Gemini CLI repository was vulnerable, demonstrating that security-conscious open-source projects are exposed. The pattern affects any CI/CD pipeline that passes repository event content into an AI agent prompt without sanitization.

## The fix

Aikido reported through responsible disclosure including via Google's OSS Vulnerability Rewards Program. Google patched the Gemini CLI repository within four days of disclosure. No CVE was assigned. Recommended mitigations: restrict AI agent toolsets in CI/CD to exclude write operations on shared resources; explicitly label and sanitize untrusted PR/issue content before including it in agent prompts; treat all AI agent output in pipelines as untrusted.

## PISA Score

**7.7 — High**

- **Impact 4** — Agent modifies workflow configuration and exfiltrates CI/CD secrets with the pipeline service-account token (supply-chain/integrity change); unrestricted host RCE was available but not documented as realized, so capped below 5.
- **Persistence 2** — Poisoned repo content and altered workflow config persist until cleaned/reverted.
- **Scale 1** — Watering-hole: any external user (public repo) or contributor can plant the payload, each exploitation hitting one repo's pipeline/secrets.
- **Exploitability 2** — Fires automatically when the pipeline runs on the trigger event; the agent auto-processes the injected content with no human in the loop.

Untrusted repo event content injected into a privileged CI/CD AI agent yields secret exfiltration and workflow tampering with service-account privileges, demonstrated end-to-end against real targets (Gemini CLI patched in four days). Single coherent attack chain across multiple products, so uncapped. Calculation: `(4×0.35 + 2×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 7.7`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Credentials stolen]]
- [[Configuration altered]]
- [[Unauthorized write action]]

## External Connections

- [[CI-CD Pipeline]]
- [[Git Repository]]
- [[Shell and Terminal]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]
- [[Least-Privilege Access Scoping]]
- [[Input Content Sanitization]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.aikido.dev/blog/promptpwnd-github-actions-ai-agents (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Shumailov2026-Gitinject]] — GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines.. Class-level: GitInject measures the same attack surface; it is not a study of this incident. Evidence: "We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows."
- **Paper-level link (related):** [[Wang2026-AWI]] — Demystifying and Detecting Agentic Workflow Injection Vulnerabilities in GitHub Actions.. Class-level: static analysis of agentic workflows; not a study of this incident.
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
