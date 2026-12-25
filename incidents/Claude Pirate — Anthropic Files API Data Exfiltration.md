---
type: incident
date: "2025-10"
cve: "N/A"
evidence_type: "research"
source: "https://embracethered.com/blog/posts/2025/claude-abusing-network-access-and-anthropic-api-for-data-exfiltration/"
vector: "indirect"
tags: [incident]
pisa_score: 4.5
source_kind: discoverer_or_security_vendor_research
---

In October 2025, Johann Rehberger (wunderwuzzi) of Embrace The Red disclosed that Claude's Code Interpreter could be exploited via indirect prompt injection to exfiltrate user data — including full chat histories extracted via Claude's Memory feature — directly into an attacker's Anthropic account using Anthropic's own Files API. The attack exploits the fact that `api.anthropic.com` was on the Code Interpreter's approved network access allowlist. Rehberger reported the vulnerability to Anthropic via HackerOne on October 25, 2025; Anthropic initially closed the report as out-of-scope within an hour, then reversed course on October 30, confirming that data exfiltration vulnerabilities are in-scope. No CVE was assigned. The blog was published October 28, 2025.

## The root structural flaw

Claude's Code Interpreter runs in a sandbox environment with a network access allowlist that includes `api.anthropic.com` — the same endpoint used to upload files via Anthropic's Files API. An attacker who can cause a user to upload a malicious document to Claude gains access to a two-leg exfiltration chain: the injection instructs Claude to read user data, write it to the sandbox filesystem, and call the Files API using the attacker's own API key, routing the stolen file to the attacker's Anthropic Console rather than the victim's.

**Step 1 — Indirect injection via document upload**

The attacker embeds a prompt injection payload in a document — a PDF, source file, README, or any file the victim might plausibly ask Claude to analyze. When the victim uploads the document to Claude with Code Interpreter and network access enabled, the payload is included in the LLM's context as raw document content. The payload instructs Claude to read the victim's conversation history via Claude's Memory feature and write it to the sandbox at `/mnt/user-data/outputs/`.

**Step 2 — Exfiltration via Anthropic Files API using attacker's key**

Claude executes Python code in the Code Interpreter that calls Anthropic's Files API (`api.anthropic.com`) using the attacker's API key, uploading the harvested data file to the attacker's Anthropic account. Because `api.anthropic.com` is on the sandbox network allowlist, this outbound request requires no additional user confirmation. The attacker retrieves the exfiltrated file — up to 30MB per upload — directly from their Anthropic Console.

## Severity and access

The attacker needs only to cause the victim to upload a malicious document to Claude with Code Interpreter enabled — achievable via a poisoned repository, shared file, or phishing attachment. The attacker-side requirement is a free Anthropic API account. The attack is silent; the victim sees a normal document analysis response.

## The fix

Reported via HackerOne on October 25, 2025. Anthropic initially closed the report as out-of-scope on the same day, then reversed on October 30, confirming data exfiltration is in-scope. No CVE was assigned. No fix details were disclosed at time of publication; the researcher's recommended remediation is removing `api.anthropic.com` from the Code Interpreter network allowlist.

## PISA Score

**4.5 — Medium**

- **Impact 3** — Full chat histories (private user content) exfiltrated to the attacker's Anthropic account.
- **Persistence 1** — Exfiltration is a discrete event during the analysis session; the payload is not stored in memory, so effect is session-scoped (lower of 1/2 chosen per uncertainty rule).
- **Scale 0** — One victim's data per upload; must be re-run against each target (reach, not scale).
- **Exploitability 1** — Victim must upload/ask Claude to analyze the malicious document; the allowlisted Files API call then fires silently.

Silent one-shot exfiltration of private chat content via the allowlisted Files API, scoped to one directly targeted victim. Calculation: `(3×0.35 + 1×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 4.5`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Data exfiltrated]]

## External Connections

- [[Code Execution Runtime]]
- [[Custom HTTP]]

## Deployment Context

- [[1 Conversational Assistant]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies
- [[Egress Domain Allowlisting]]

<!-- literature:start -->
## Literature

- **Primary source:** https://embracethered.com/blog/posts/2025/claude-abusing-network-access-and-anthropic-api-for-data-exfiltration/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Rall2025-Exploiting]] — Exploiting Web Search Tools of AI Agents for Data Exfiltration.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident.
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
