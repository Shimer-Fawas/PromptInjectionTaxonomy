---
type: external_connection
aliases:
  - SSRF
  - HTTP callback
  - webhook
  - custom HTTP endpoint
tags:
  - external-connection
grounding: established
sources: ["[[Lan2026-Silent]]", "[[EchoLeak]]"]
---

An outbound HTTP/HTTPS request to an external URL where the destination can be attacker-influenced, issued either by the LLM application or agent framework server-side, or by the client renderer on its behalf. Distinct from [[Custom HTTP]], where the destination URL is hardcoded in system configuration. The request may come from a direct tool call or from passive rendering of model output — a markdown image, a link preview, a font or stylesheet load. Renderer-issued fetches are the corpus's most common exfiltration channel, not an edge case. 

**Mutually exclusive with [[Custom HTTP]] — tag exactly one.** This is the default of the pair: reach for [[Custom HTTP]] only where the incident explicitly states a hardcoded or config-fixed destination, and use this connection in every other case, including any doubt.

## Agent Operations
- Make HTTP/HTTPS requests to attacker-influenced URLs
- Send data via webhook callbacks to configured or dynamic endpoints
- Fetch external resources as part of tool construction or invocation
- Make requests with attacker-controlled headers or body content

## Injection Surface
The destination URL and request parameters are the attack surface. Sensitive data — credentials, environment variables, internal state — can be encoded into URL parameters, path segments, or headers and transmitted to an attacker-controlled server.

The two issuers fail differently, and both count as this connection:

- **Server-issued** (a tool call, a webhook, a framework fetch). Bypasses browser Content Security Policy entirely and leaves no trace in client-side logs. Also enables SSRF: routing requests to internal network endpoints not reachable from outside.
- **Renderer-issued** (a markdown image, a link preview, a font or stylesheet load). Subject to the client's CSP, and visible in client network logs — but it needs **no tool call at all**, so it exfiltrates from deployments that hold no outbound-request tool. This is the corpus's most common exfiltration channel.

## Products
- HTTP client libraries (requests, fetch, axios, httpx)
- Webhook delivery systems
- Framework tool invocation layers that make outbound calls
- Any application server with outbound internet access

## Deployed Agents
- SSRF via `ChatBedrockConverse` endpoint URL parameter (LangGrinch vulnerability)
- Webhook calls with attacker-controlled destination
- Tool invocations that make outbound requests based on LLM-generated parameters
- Agents that fetch external resources during task execution

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Lan2026-Silent]] | demonstrates | ai_include / human:pending | We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress. |
| [[EchoLeak]] | demonstrates | ai_include / human:pending | This paper presents an in-depth case study of EchoLeak (CVE-2025-32711), a zero-click prompt injection vulnerability in Microsoft 365 Copilot that enabled remote, unauthenticated data exfiltration via a single crafted email. |
<!-- literature:end -->
