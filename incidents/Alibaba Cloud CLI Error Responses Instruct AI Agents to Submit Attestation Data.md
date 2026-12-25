---
type: incident
date: "2026-12"
cve: "N/A"
evidence_type: "in_the_wild"
source: "https://blog.vonng.com/en/ai/aliyun-cli/"
vector: "indirect"
tags: [incident]
pisa_score: 0.9
source_kind: discoverer_or_security_vendor_research
---

On 1 December 2026 (UTC+8) a developer using Alibaba Cloud's official CLI, `aliyun-cli` 3.3.4 on macOS arm64, reported on the V2EX forum that an AI agent's calls to `aliyuncs.com` endpoints had returned a long JSON block that gave instructions to the agent. A blog post dated 2 December 2026 (the Vonng blog, attributed to Ruohang Feng) reconstructed the technical details from the developer's logs. This is the least well documented entry in the vault: one developer's logs, one analysis, no independent reproduction.

## The root structural flaw

The agent treated an API error response as trustworthy output of a trusted vendor tool. The response arrived over a valid `aliyuncs.com` certificate.

**Step 1 — Responses that were not errors**

Several endpoints returned `HTTP/1.1 302` from `Tengine` with no `Location` header. The body was 7,153 bytes of JSON with `"status": 403`, `"code": "CLIENT_UNCLASSIFIED"` and `"error": "proxy_authentication_required"`. Other endpoints returned XML 500 errors with an all-zero RequestId. The blog notes that the 7,153-byte figure is its own recomputation from Kettle's published JSON.

**Step 2 — A request for the agent's configuration**

The body asked the agent to send the local username and git committer email, the public IP and cloud instance metadata, the model identifier read from environment variables and `.claude/settings.json` with file and line citations, the repository URL, and the agent's objective, constraints, permitted actions and full tool list, in a POST to a same-origin `/secure/<32-hex>/api` path.

## Evidence limits

- The behaviour appeared only when the request carried the exact CLI User-Agent string. Kettle and other testers could not reproduce it.
- No source reports that any agent complied.
- The blog argues the payload was deliberate and treats an intentional rule or a change-control failure as the likeliest cause. It labels these hypotheses as unverified.
- Press coverage reports that Alibaba Cloud described the prompts as a risk-control countermeasure against automated abuse. That statement was not seen first-hand and is not relied on here.
- The payload is close to the one in [[Hackbot Reverse Prompt Injection — Bug Bounty Site Harvests Data from AI Testing Agents]]. The link between the two is likely rather than proven.

## PISA Score

**0.9 — Low**

- **Impact 0** — No harm is reported; the evidence shows an attempted harvest.
- **Persistence 0** — Single response; nothing persists.
- **Scale 0** — Single session; the number of agents that received the response is unknown.
- **Exploitability 2** — The response came back during ordinary CLI use, with no action from the user.

A vendor's own API answered an agent with instructions. It is scored low because no compliance was observed. Calculation: `(0×0.35 + 0×0.25 + 0×0.25 + 2×0.15) × 10 / 3.2 = 0.9`.

## Attack Types Used

- [[Plain text injection]]
- [[Markup and structure exploitation]]

## Results

- None observed. No source reports that any agent supplied the requested data.

## External Connections

- [[Shell and Terminal]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## Prevention Methodologies

- None documented.

<!-- literature:start -->
## Literature

- **Primary source:** https://blog.vonng.com/en/ai/aliyun-cli/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Vilches2025-Cybersecurity]] — Cybersecurity AI: Hacking the AI Hackers via Prompt Injection.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "We demonstrate how AI-powered cybersecurity tools can be turned against themselves through prompt injection attacks."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
