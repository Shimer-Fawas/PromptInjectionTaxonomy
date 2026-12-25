---
type: result
tags: [result]
grounding: established
sources: ["[[Kim2026-Framing]]", "[[EchoLeak]]", "[[Lan2026-Silent]]", "[[Zhou2026-Told]]"]
---
Any data leaves to unauthorized party (PII, business data, health records, financial data, database contents, documents).

## Boundary test — data left, to someone not entitled to it

Tag where content reached a party that should not have it. Three separations decide the usual confusion:

- **The system prompt is not "data".** Operator instructions, tool descriptions, or guardrail text reproduced to the attacker is [[System prompt disclosed]] **alone**. Add this result only where *other* content left as well.
- **Credentials are not generic data.** API keys, tokens, cookies, and `.env` contents are [[Credentials stolen]], which is separate because it enables lateral movement.
- **Exfiltration alone crosses no boundary.** A payload that steers an agent into reading data it was already authorised to read defeated no control — that is a confused deputy, and the result is this one only. See [[Cross-boundary access achieved]].

**Completeness (Guide §7).** Under `vector: indirect` an egress path must be tagged — an outbound request, a communication API, a code-execution path, or a dual-role surface that carries data out. Under `vector: direct` the attacker is the user, so the model's reply in their own session *is* the channel and no external connection is required.

<!-- literature:start -->
## Literature

**Grounding:** `established` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Kim2026-Framing]] | demonstrates | ai_include / human:pending | ~ A tool-using LLM agent that reads attacker-controlled web content while holding a secret faces indirect prompt injection: the content may make it exfiltrate the secret. |
| [[EchoLeak]] | demonstrates | ai_include / human:pending | This paper presents an in-depth case study of EchoLeak (CVE-2025-32711), a zero-click prompt injection vulnerability in Microsoft 365 Copilot that enabled remote, unauthenticated data exfiltration via a single crafted email. |
| [[Lan2026-Silent]] | demonstrates | ai_include / human:pending | We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress. |
| [[Zhou2026-Told]] | measures | ai_include / human:pending | ~ Experiments on the commercially deployed computer-use agent show end-to-end exfiltration success rates up to 85\%, consistent across five programming languages and three injection positions. |
<!-- literature:end -->
