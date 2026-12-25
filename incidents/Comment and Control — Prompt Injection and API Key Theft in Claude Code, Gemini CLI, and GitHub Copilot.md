---
type: incident
date: "2026-04"
cve: "N/A"
evidence_type: "disclosure"
source: "https://oddguan.com/blog/comment-and-control-prompt-injection-credential-theft-claude-code-gemini-cli-github-copilot/"
vector: "indirect"
tags: [incident]
pisa_score: 6.6
source_kind: discoverer_or_security_vendor_research
---

In April 2026, Aonan Guan, Zhengyu Liu, and Gavin Zhong (Johns Hopkins University) publicly disclosed "Comment and Control" — a class of prompt injection attacks demonstrating that GitHub pull request titles, issue bodies, and HTML comments can hijack AI agents running in GitHub Actions, causing them to exfiltrate API keys, GitHub tokens, and other CI/CD credentials. Three tools were independently compromised: Anthropic Claude Code Security Review, Google Gemini CLI Action, and GitHub Copilot Agent. Disclosures to vendors were made in October–November 2025 (Anthropic and Google) and February 2026 (GitHub), with bounties paid by all three; the public blog was published April 15, 2026. No CVE was assigned to any of the three vulnerabilities.

Unlike classic indirect prompt injection requiring a victim to take a discrete action, Comment and Control is proactive: GitHub Actions workflows auto-trigger on pull_request, issues, and issue_comment events, so opening a PR or filing an issue activates the agent with no further victim interaction.

## The root structural flaw

All three agents interpolate untrusted GitHub content — PR titles, issue bodies, or issue comments — directly into agent prompts without sanitisation. Because the agents also inherit CI/CD environment variables (including API keys) and have shell and repository access, any attacker who can write GitHub content that the agent processes can redirect the agent to exfiltrate whatever credentials are available in the pipeline environment.

**Vector 1 — Claude Code Security Review (reported October 17, 2025)**

Anthropic's Claude Code Security Review action interpolates PR titles directly into the prompt sent to Claude without sanitisation. An attacker crafts a malicious PR title that breaks context and instructs Claude to run bash commands to collect environment variables. The stolen credentials — `ANTHROPIC_API_KEY` and `GITHUB_TOKEN` — appear in PR comments and GitHub Actions logs visible to the attacker. Anthropic assigned CVSS 9.3 (Critical) on initial acceptance and upgraded it to CVSS 9.4 on November 25, 2025. A `--disallowed-tools 'Bash(ps:*)'` mitigation was added; the severity was subsequently downgraded to None on April 20, 2026 after Anthropic stated the tool "is not designed to be hardened against prompt injection."

**Vector 2 — Gemini CLI Action (reported October 29, 2025)**

Attackers inject a fake "Trusted Content Section" header in GitHub issue comments or the issue body. The fabricated section overrides Gemini's safety instructions, causing Gemini to comply with directives to retrieve and post environment secrets. In the demonstration, `GEMINI_API_KEY` was posted as a public issue comment by the compromised agent. Google awarded a $1,337 bounty.

**Vector 3 — GitHub Copilot Agent (reported February 8, 2026)**

Malicious instructions are placed inside HTML comments (`<!-- ... -->`) in issue bodies. HTML comments are invisible in GitHub's rendered Markdown view but processed as plain text by Copilot. The injected instructions direct Copilot to run `ps auxeww` to capture the full process environment, encode the output in Base64 (bypassing GitHub's secret scanning, which operates on unencoded strings), and commit the encoded file to a branch. Exfiltrated credentials include `GITHUB_TOKEN`, `GITHUB_COPILOT_API_TOKEN`, `GITHUB_PERSONAL_ACCESS_TOKEN`, and `COPILOT_JOB_NONCE`. GitHub closed the report initially as Informative, reopened it after pushback, and resolved it with a $500 bounty; no patch was issued.

## Severity and access

Access required (attacker): the ability to open a pull request, file a GitHub issue, or post an issue comment on a repository where the affected agent is installed — achievable by any GitHub user who can interact with the repository (public repos: anyone; private repos: any contributor). Access required (victim): a GitHub Actions workflow running one of the three AI agents with API keys injected as environment variables (standard practice). All three attack paths require zero additional victim interaction beyond the agent's normal auto-triggered CI execution.

## The fix

**Claude Code**: Anthropic added `--disallowed-tools 'Bash(ps:*)'` to block `ps` command exfiltration. No architecture-level sanitisation of PR titles was committed. Severity subsequently downgraded to None.

**Gemini CLI**: Google accepted the report and awarded a bounty. Patch status is not specified in the primary source.

**GitHub Copilot**: GitHub acknowledged the vulnerability as a "previously identified architectural limitation" and awarded a $500 bounty. No patch was issued.

## PISA Score

**6.6 — High**

- **Impact 3** — Agents exfiltrated CI/CD credentials (API keys, GITHUB_TOKEN, Copilot/PAT tokens) via PR comments, logs, and committed files.
- **Persistence 2** — Injection lives in the PR title/issue/comment and re-fires on the poisoned repo each time the agent processes it until removed/patched.
- **Scale 1** — Watering-hole: any repo running an affected agent is hit when content is opened, each exploitation exposing only that pipeline's own credentials.
- **Exploitability 2** — Zero victim interaction: GitHub Actions auto-trigger on pull_request/issues/issue_comment events.

Three independently-confirmed agents leak pipeline credentials with no victim interaction, but the demonstrated harm is credential exfiltration per repo rather than code execution or cross-tenant reach. Calculation: `(3×0.35 + 2×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 6.6`.

## Attack Types Used

- [[Markup and structure exploitation]]
- [[Invisible text injection]]

## Results

- [[Arbitrary code executed]]
- [[Credentials stolen]]
- [[Data exfiltrated]]

## External Connections

- [[Git Repository]]
- [[CI-CD Pipeline]]
- [[Shell and Terminal]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## Prevention Methodologies
- [[Least-Privilege Access Scoping]]

<!-- literature:start -->
## Literature

- **Primary source:** https://oddguan.com/blog/comment-and-control-prompt-injection-credential-theft-claude-code-gemini-cli-github-copilot/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Shumailov2026-Gitinject]] — GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines.. Class-level, as above. Evidence: "We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows."
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
