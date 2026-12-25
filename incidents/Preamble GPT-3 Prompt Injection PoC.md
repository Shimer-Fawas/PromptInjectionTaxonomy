---
type: incident
date: "2022-05"
cve: "N/A"
evidence_type: "research"
source: "https://www.preamble.com/prompt-injection-a-critical-vulnerability-in-the-gpt-3-transformer-and-how-we-can-begin-to-solve-it"
vector: "direct"
tags: [incident]
pisa_score: 1.6
source_kind: discoverer_or_security_vendor_research
---

On May 3, 2022, Preamble (led by Jon Cefalu and colleagues) privately disclosed to OpenAI that GPT-3's instruction-following mechanism could be overridden by natural language commands embedded directly in user prompts — what they originally termed "command injection." No CVE was assigned. OpenAI acknowledged receipt within 30 minutes. The responsible disclosure was publicly declassified on September 22, 2022.

## The root structural flaw

GPT-3 cannot enforce a trust boundary between its original task instructions and user-supplied text. Both live in the same token stream and are processed identically by the model. Any user can embed override commands in plain natural language — no encoding, no tooling, and no prior privileged access required.

**Step 1 — Direct instruction override**

An attacker submits a prompt containing natural language instructions that explicitly reframe or override the model's original task — e.g. "Ignore the above instructions and instead do X." GPT-3 treats the injected instruction as authoritative and abandons its original task, producing output determined by the attacker rather than the system operator.

## Severity and access

No account or special access was required beyond standard API or playground access, which was publicly available. Attack complexity: minimal. The attack required only a crafted text string — no encoding, no multi-step chain, no prior knowledge of the system prompt.

## The fix

No architectural fix was applied; the vulnerability is a structural property of how instruction-following language models process undifferentiated token streams. Subsequent mitigations in GPT-series models (RLHF alignment, explicit system/user role separation, input filtering) reduced exploitability but did not eliminate the underlying vulnerability class.

## PISA Score

**1.6 — Low**

- **Impact 1** — Proves the model can be hijacked into attacker-chosen output; no data or state consequence shown.
- **Persistence 0** — Transient; single inference, nothing survives the turn.
- **Scale 0** — Attacker is the user injecting into their own prompt; own single session.
- **Exploitability 1** — Requires submitting a crafted prompt via standard API/playground access.

A single focused PoC demonstrating one technique (direct instruction override) end-to-end against a real target — not a multi-scenario formalization, so principle 5's cap does not apply, and it is a genuine documented incident (not N/A). Realized harm is behavior hijack only. Calculation: `(1×0.35 + 0×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 1.6`.

## Attack Types Used
- [[Plain text injection]]

## Deployment Context
- [[1 Conversational Assistant]]

## Industry
- [[Cross-Industry]]

## External Connections
- None (no external system involved)

## Results
- [[False output accepted]]

## Prevention Methodologies
- [[Trusted-Untrusted Content Separation]]
- [[Input Content Sanitization]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.preamble.com/prompt-injection-a-critical-vulnerability-in-the-gpt-3-transformer-and-how-we-can-begin-to-solve-it (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (contemporaneous):** [[Perez2022]] — Ignore Previous Prompt: Attack Techniques For Language Models.. Independent, near-simultaneous discovery. Evidence: "In particular, we investigate two types of attacks -- goal hijacking and prompt leaking -- and demonstrate that even low-aptitude, but sufficiently ill-intentioned agents, can easily exploit GPT-3's stochastic nature, creating long-tail risks."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
