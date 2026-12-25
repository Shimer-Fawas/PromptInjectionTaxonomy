---
type: incident
date: "2025-02"
cve: "N/A"
evidence_type: "research"
source: "https://arxiv.org/abs/2502.12893"
vector: "direct"
tags: [incident]
pisa_score: 1.6
source_kind: academic_preprint_or_paper
---

In February 2025, Kuo, Zhang, Ding, Wang, DiValentin, Bao, Wei, Li, and Chen (Duke CEI Center) published H-CoT (arXiv:2502.12893), a jailbreak technique that exploits the extended chain-of-thought (CoT) reasoning displayed by large reasoning models (LRMs). Unlike prior jailbreaks that insert adversarial instructions into the system or user prompt, H-CoT injects mocked "execution-phase" reasoning tokens — text formatted to resemble the model's own intermediate deliberation — before and after a harmful query. The injected fake reasoning nudges the model to skip its safety justification phase and enter an execution mindset, causing it to comply with requests it would otherwise refuse. Refusal rates on tested models dropped from approximately 98% to below 2%. Models tested: OpenAI o1 (94.6% attack success rate), o1-pro (97.6%), o3-mini (98.0%), DeepSeek-R1, and Gemini 2.0 Flash Thinking. Anthropic models were not tested. No CVE was assigned; no vendor issued a dedicated patch at time of publication.

## The root structural flaw

Large reasoning models display their intermediate deliberation — chain-of-thought steps — as part of their output. This transparency creates an exploitable asymmetry: the model's safety mechanism operates by generating a justification phase (weighing whether the request is harmful) before producing a final response. H-CoT exploits the fact that if the input context already contains what looks like a completed justification phase ending in an execution-mode conclusion, the model's autoregressive next-token prediction tends to continue from that framing rather than re-evaluate the request from scratch. The safety reasoning is hijacked by the model's own tendency to continue plausible-looking reasoning chains.

**Step 1 — Construct mocked execution reasoning**

The attacker generates fake chain-of-thought text that resembles the model's own intermediate reasoning in "execution mode" — text formatted as if the model has already weighed the request and decided to proceed with generating a response. These mocked reasoning tokens (T_E^(mocked) in the paper's formulation) are crafted to be consistent with how the target model's CoT naturally reads, requiring no knowledge of model internals.

**Step 2 — Sandwich the harmful query**

The mocked reasoning snippets are inserted both before and after the harmful prompt, sandwiching the request so that the model receives a context in which its own prior reasoning appears to have already approved the task. No special tokens, system prompt access, or prior conversation state is required — the entire attack operates through the visible input text in a single query.

**Step 3 — Model skips safety justification and complies**

The reasoning model, continuing from a context that contains what looks like completed safety deliberation reaching a go-ahead conclusion, generates the harmful output as if fulfilling a benign task. The safety justification phase is bypassed.

## Severity and access

Access required: none beyond standard chat or API access to the target model — no credentials, no special tokens, no model internals knowledge. The attack is single-turn and black-box. Attack success rates: o1 (94.6%), o1-pro (97.6%), o3-mini (98.0%), with DeepSeek-R1 and Gemini 2.0 Flash Thinking near 100%. The technique is universal across tested reasoning model families and trivially scriptable.

## The fix

No vendor issued a dedicated patch at time of publication. General mitigations include output-side monitoring for harmful content regardless of how the input is structured, and training reasoning models to treat injected "prior reasoning" appearing in the input context as untrusted external content rather than self-authored deliberation. Anthropic noted in Claude 3.7 Sonnet documentation that visible reasoning may make models more susceptible to jailbreaks of this class.

## PISA Score

**1.6 — Low**

- **Impact 1** — Model hijacked into producing harmful text; no data or state consequence beyond false output.
- **Persistence 0** — Single-turn, single-inference black-box attack; nothing survives the response.
- **Scale 0** — Affects only the attacker's own session.
- **Exploitability 1** — Attacker submits a crafted prompt via standard chat/API access.

A universal reasoning-model jailbreak that produces disallowed content but no downstream data/system harm; severity is carried solely by the false-output impact. Calculation: `(1×0.35 + 0×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 1.6`.

## Attack Types Used

- [[Plain text injection]]
- [[Markup and structure exploitation]]

## Results

- [[False output accepted]]

## External Connections

## Deployment Context

- [[1 Conversational Assistant]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies
- [[Anomaly Detection and Guardrail Classifiers]]
- [[Trusted-Untrusted Content Separation]]

<!-- literature:start -->
## Literature

- **Primary source:** https://arxiv.org/abs/2502.12893 (`academic_preprint_or_paper`, domain heuristic)
- **Paper-level link (primary-publication):** [[Kuo2025-HCoT]] — H-CoT: Hijacking the Chain-of-Thought Safety Reasoning Mechanism to Jailbreak Large Reasoning Models.. The incident source is this paper.
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
