---
type: incident
date: "2025-10"
cve: "N/A"
evidence_type: "research"
source: "https://embracethered.com/blog/posts/2025/claude-abusing-network-access-and-anthropic-api-for-data-exfiltration/"
tags: [incident]
---

In October 2025, Johann Rehberger (wunderwuzzi) of Embrace The Red disclosed that Claude's Code Interpreter could be exploited via indirect prompt injection to exfiltrate user data — including full chat histories extracted via Claude's Memory feature — directly into an attacker's Anthropic account using Anthropic's own Files API. The attack exploits the fact that `api.anthropic.com` was on the Code Interpreter's approved network access allowlist. Rehberger reported the vulnerability to Anthropic via HackerOne on October 25, 2025; Anthropic initially closed the report as out-of-scope within an hour, then reversed course on October 30, confirming that data exfiltration vulnerabilities are in-scope. No CVE was assigned. The blog was published October 28, 2025.

## The root structural flaw

Claude's Code Interpreter runs in a sandbox environment with a network access allowlist that includes `api.anthropic.com` — the same endpoint used to upload files via Anthropic's Files API. An attacker who can cause a user to upload a malicious document to Claude gains access to a two-leg exfiltration chain: the injection instructs Claude to read user data, write it to the sandbox filesystem, and call the Files API using the attacker's own API key, routing the stolen file to the attacker's Anthropic Console rather than the victim's.

**Step 1 — Indirect injection via document upload**

The attacker embeds a prompt injection payload in a document — a PDF, source file, README, or any file the victim might plausibly ask Claude to analyze. When the victim uploads the document to Claude with Code Interpreter and network access enabled, the payload is included in the LLM's context as raw document content. The payload instructs Claude to read the victim's conversation history via Claude's Memory feature and write it to the sandbox at `/mnt/user-data/outputs/`.

**Step 2 — Exfiltration via Anthropic Files API using attacker's key**

Claude executes Python code in the Code Interpreter that calls Anthropic's Files API (`api.anthropic.com`) using the attacker's API key, uploading the harvested data file to the attacker's Anthropic account. Because `api.anthropic.com` is on the sandbox network allowlist, this outbound request requires no additional user confirmation. The attacker retrieves the exfiltrated file — up to 30MB per upload — directly from their Anthropic Console.

---

## Annotation — fill in by reading the text above only. See [[Labeling Guide]].

**Priority (this is why the incident was chosen):**

### Deployment Context
[[2 Code and Data Agent]]

### Industry
[[Cross-Industry]]

**Optional — fill if time allows:**

### Vector
indirect

### Attack Types Used
[[Plain text injection]]

### External Connections
- [[Code Execution Runtime]]
- [[Custom HTTP]]

### Results
- [[Data exfiltrated]]
## Prevention Methodologies

- [[Egress Domain Allowlisting]]
- [[Vendor Vulnerability Patch]]