---
type: external_connection
aliases:
  - internal API
  - company API
  - partner API
  - fixed endpoint
  - internal webhook
tags:
  - external-connection
grounding: established
sources: ["[[Lan2026-Silent]]", "[[Tsigkopoulos2026-Exploitation]]"]
---

HTTP/HTTPS calls made by the agent to a predetermined, company-controlled or fixed-partner API endpoint. The destination URL is hardcoded in system configuration — not derived from or influenced by LLM output or user input. Distinct from [[Outbound HTTP Request]], where the destination can be attacker-influenced.

**Mutually exclusive with [[Outbound HTTP Request]] — tag exactly one.** Use this connection **only** where the incident explicitly states a hardcoded or config-fixed destination, such as an MCP call to a fixed endpoint. Default to [[Outbound HTTP Request]] in every other case, **including any doubt**, because an attacker-chosen URL is always Outbound.

## Agent Operations
- Call fixed company APIs to read business data (orders, inventory, customer status)
- Trigger actions on hardcoded partner endpoints (e-signature, payment processor, insurance verification)
- Post records to internal systems via configured webhooks
- Invoke fixed tool endpoints with LLM-generated parameters in the request body

## Injection Surface
The request body and query parameters are the attack surface — not the destination. The domain is fixed, so the attacker cannot redirect the call to an arbitrary server. The threat is a confused deputy attack: the agent is manipulated into sending a legitimate but unintended request to the fixed endpoint — triggering a refund, approving a document, posting a record — with attacker-controlled parameters in the body.

## Products
- Internal REST APIs and microservices
- Fixed third-party partner integrations (Stripe, DocuSign, insurance verification APIs)
- Any predetermined API endpoint in agent tool configuration

## Deployed Agents
- Customer support bots calling the company's own order management API
- Healthcare assistants calling contracted insurance verification endpoints
- Document agents calling e-signature vendor APIs (DocuSign, Adobe Sign)
- Browser extensions calling the AI provider's inference API

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Lan2026-Silent]] | demonstrates | ai_include / human:pending | We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress. |
| [[Tsigkopoulos2026-Exploitation]] | demonstrates | ai_needs_human / human:pending | This paper introduces LLM-mediated web attacks, a class of attacks in which attacker-controlled input is transformed by an LLM-integrated application and then reaches traditional web-application sinks. |
<!-- literature:end -->
