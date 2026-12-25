---
type: result
tags: [result]
grounding: established
sources: ["[[Su2026-Never]]", "[[Patlan2025-Cross]]", "[[Naik2026-Omni]]", "[[Lee2026-Site]]"]
---
An access control, isolation boundary, or authorisation limit was **defeated** — some principal now holds access it was previously denied. Lateral movement in the classic sense.

## Boundary test — name the control

**Tag this ONLY if you can name the specific control that failed.** If you cannot name one, do not tag it.

Qualifying controls: a sandbox or denylist escaped · a path/directory restriction bypassed · an ACL, tenant, department, or environment boundary crossed · a privilege level escalated · plugin or agent isolation broken · another user's account taken over.

### It is NOT an automatic step of exfiltration

A **confused deputy** reading data it was *already authorised* to read crossed **nothing**. The attacker's ability to steer it is the *injection* — recorded by `vector: indirect` — not a boundary. Tag just [[Data exfiltrated]].

**The exfil destination is not a boundary.** "The data went to attacker.com" is [[Data exfiltrated]]; attacker.com is *where it went*, not a control that failed.

### Credentials must be USED, not merely stolen

[[Credentials stolen]] → `Cross-boundary access achieved` holds **only where the incident evidences the credential being used** to reach something new. Stealing a token and mailing it to an attacker is [[Credentials stolen]] + [[Data exfiltrated]] — nothing is crossed until someone uses it.

### Examples

| tag it | the control that failed |
|---|---|
| Ona Security — Claude Code denylist and sandbox bypass | sandbox escaped |
| InversePrompt — Claude Code path restriction bypass | path restriction bypassed |
| ServiceNow Now Assist | low-privilege agent escalated to a high-privilege one |
| RoguePilot — GitHub Copilot | stolen `GITHUB_TOKEN` **used** to take over repositories |
| DeepSeek XSS Account Takeover | victim's account taken over via stolen `userToken` |
| ChatGPT Cross-Plugin Request Forgery | plugin isolation broken |

| do NOT tag it | why |
|---|---|
| Salesforce Agentforce ForcedLeak | Agentforce read CRM records it was authorised to read — no control failed |
| Claude SCADA MCP Injection via PDF | Claude wrote an OT tag it was authorised to write — no control failed |
| "the payload read a file and POSTed it out" | the agent was allowed to read the file; the endpoint is not a boundary |

## Why it is a separate result

It triggers a **different incident response** from [[Data exfiltrated]]: isolate the second system, rotate credentials across the boundary, audit the control that failed. That is what earns it its own tag — and why applying it where no control failed destroys its meaning.

<!-- literature:start -->
## Literature

**Grounding:** `established` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Su2026-Never]] | demonstrates | ai_include / human:pending | We introduce Cross-Session Stored Prompt Injection, a new threat vector inspired by stored cross-site scripting that redefines prompt injection for agentic systems by extending its threat model across both time, where attacks persist and activate across ... |
| [[Patlan2025-Cross]] | demonstrates | ai_needs_human / human:pending | We identify cross-user poisoning (CUP), where an adversary injects a message into shared context that is later applied while the agent serves a benign user, causing unauthorized actions or responses outside the instruction's intended scope. |
| [[Naik2026-Omni]] | demonstrates | ai_include / human:pending | We investigate the security vulnerabilities of a popular multi-agent pattern known as the orchestrator setup, in which a central agent decomposes and delegates tasks to specialized agents. |
| [[Lee2026-Site]] | demonstrates | ai_include / human:pending | ~ Site isolation is a cornerstone of modern web browser security. |
<!-- literature:end -->
