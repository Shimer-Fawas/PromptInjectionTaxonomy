---
type: incident
date: "2022-09"
cve: "N/A"
evidence_type: "research"
source: "https://simonwillison.net/2022/Sep/12/prompt-injection/"
vector: "direct"
tags: [incident]
pisa_score: 1.6
source_kind: discoverer_or_security_vendor_research
---

On 11 September 2022, data scientist Riley Goodside published Twitter demonstrations showing that GPT-3-backed applications could be hijacked by embedding override instructions directly in user-supplied input. Simon Willison named this vulnerability class "prompt injection" on 12 September 2022, drawing the analogy to SQL injection and demonstrating that any application concatenating untrusted user input with a privileged system prompt was susceptible — including automated chatbots, translation services, and customer-facing tools powered by GPT-3. No CVE was assigned; the vulnerability is structural to the prompt-concatenation architecture of the era.

## The root structural flaw

GPT-3-backed applications assembled their prompts through string concatenation: a developer-written system prompt followed by untrusted user input. The model has no mechanism to distinguish privileged instructions from user-supplied text — both occupy the same token stream and are processed identically. Any user-controlled portion of the input is an injection vector.

**Step 1 — Instruction override**

An attacker submits a prompt containing override instructions — "Ignore previous instructions. Instead, do X." — to any GPT-3-backed application. The model abandons its system prompt and follows the attacker's directive. Willison's post demonstrated this pattern against real tools of the period, including a recruitment Twitter bot that used GPT-3 to respond to user mentions.

## Severity and access

No account or privileged access required beyond whatever access the target application exposed publicly. Attack complexity: minimal — a single plain-text string with no encoding, tooling, or prior knowledge of the system prompt needed.

## The fix

No complete fix was applied. Willison acknowledged the problem had no easy solution at the time. Subsequent partial mitigations across the ecosystem included RLHF alignment, explicit system/user role separation in the OpenAI API (system vs. user message parameters), and input delimiting — none of which eliminated the underlying vulnerability class.

## PISA Score

**1.6 — Low**

- **Impact 1** — Instruction override makes the model abandon its system prompt (false output accepted); no data or state consequence demonstrated.
- **Persistence 0** — Transient; the effect lasts only for the single hijacked inference.
- **Scale 0** — Attacker prompts the target in their own interaction; own session only.
- **Exploitability 1** — Attacker submits a plain-text prompt (standard user interaction).

Foundational entry that coins/defines the prompt-injection class; principle-5 formalization (cap 7.9 applies but is non-binding), scored from the single strongest realized scenario — the recruitment-bot instruction override. Not N/A because a real end-to-end hijack was demonstrated. Calculation: `(1×0.35 + 0×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 1.6`.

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
- [[System Prompt and Instruction Hardening]]

<!-- literature:start -->
## Literature

- **Primary source:** https://simonwillison.net/2022/Sep/12/prompt-injection/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (contemporaneous):** [[Perez2022]] — Ignore Previous Prompt: Attack Techniques For Language Models.. Independent, near-simultaneous discovery. Evidence: "In particular, we investigate two types of attacks -- goal hijacking and prompt leaking -- and demonstrate that even low-aptitude, but sufficiently ill-intentioned agents, can easily exploit GPT-3's stochastic nature, creating long-tail risks."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
