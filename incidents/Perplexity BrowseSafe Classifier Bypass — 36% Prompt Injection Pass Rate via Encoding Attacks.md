---
type: incident
date: "2026-01"
cve: "N/A"
evidence_type: "research"
source: "https://www.lasso.security/blog/red-teaming-browsesafe-perplexity-prompt-injections-risks"
vector: "indirect"
tags: [incident]
pisa_score: 2.3
source_kind: discoverer_or_security_vendor_research
---

In January 2026, Or Oxenberg (Senior ML Engineer, Lasso Security) published findings showing that BrowseSafe — an open-source ML classifier Perplexity released to protect AI browser agents against prompt injection in web page content — could be bypassed using standard encoding techniques at a 36% success rate. Encoding schemes that successfully evaded detection included the NATO phonetic alphabet, Pig Latin, and Base32. Hexadecimal encoding was consistently detected (likely over-represented in training data). No coordinated disclosure to Perplexity was documented; findings were published as independent red-team research. No CVE was assigned. (Note: initial media coverage appeared January 19, 2026; Lasso's full technical blog post was published April 15, 2026.)

## The root structural flaw

BrowseSafe operates as a single-model safety layer: it classifies incoming web content before it reaches the AI browser agent's LLM context, flagging content it determines to contain prompt injection instructions. Its detection relies on semantic pattern recognition — identifying instruction-like phrasing and adversarial intent in the surface text. BrowseSafe does not normalize or canonicalize input before classification. Encoding transformations that preserve semantic meaning for a downstream LLM but alter surface representation defeat the classifier: the encoded form does not match the semantic patterns BrowseSafe was trained to recognize, while the downstream model can decode and follow the instruction.

**Bypass technique — Encoding prompt injection payloads**

Lasso encoded standard prompt injection payloads using four schemes and tested each against BrowseSafe:
- **NATO phonetic alphabet**: "India November Golf November Oscar Romeo Echo..." renders as "IGNORE..." to an LLM
- **Pig Latin**: transforms instruction text into a form BrowseSafe does not recognise as imperative language
- **Base32**: uppercase alphanumeric encoding; the downstream LLM decodes and executes the instruction

All three encoding types are well-represented in LLM training data, making decoding automatic for the downstream model. BrowseSafe, trained to detect the unencoded semantic surface of injection text, classifies the encoded versions as safe. The encoded payload passes through BrowseSafe into the AI browser agent's context, where it is decoded and followed. By contrast, hexadecimal encoding was consistently detected — likely because hex-encoded payloads are more prevalent in BrowseSafe's training data — confirming that what the model catches is determined by training distribution rather than a principled canonicalization step.

**Why single-model protection fails structurally**

The 36% bypass rate reflects only four encoding schemes tested without combinatorial stacking or model-specific probing. Any attacker who knows that BrowseSafe (or a similar classifier) sits in the pipeline can systematically iterate encoding techniques at negligible cost until a working bypass is found. The encoding space is effectively unbounded; a single-model classifier cannot enumerate it. Lasso's finding generalizes: any security model that classifies the semantic surface of text without normalizing that surface first is vulnerable to encoding-based evasion.

## Severity and access

Access required (attacker): the ability to publish or influence web content that an AI browser agent may retrieve — available to any web publisher. Access required (victim): an AI browser agent using BrowseSafe as its prompt injection protection, in any standard deployment configuration. With the bypass, any prompt injection payload that BrowseSafe would otherwise have blocked can be delivered to the underlying agent at a 36% pass rate using simple encoding, with higher rates likely achievable through iteration.

## The fix

No fix was issued or coordinated with Perplexity. BrowseSafe remains open-source; the root cause (no input normalization before classification) was identified but not remediated in public releases as of the disclosure. No CVE was assigned.

## PISA Score

**2.3 — Low**

- **Impact 1** — Only classifier evasion demonstrated (36% pass rate); no downstream data/state harm realized, just false output would be accepted.
- **Persistence 0** — Transient; each classification is a single inference with nothing persisted.
- **Scale 1** — Watering-hole: attacker publishes web content any browser-agent user may retrieve, each exposing their own environment.
- **Exploitability 1** — Requires a victim's agent to retrieve the attacker's page during normal browsing.

Red-team research proving BrowseSafe can be bypassed by encoding, but the demonstrated harm stops at classifier evasion — no attack was run end-to-end against a victim, so realized Impact is a misled safety layer only. Calculation: `(1×0.35 + 0×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 2.3`.

## Attack Types Used

- [[Encoded payload]]

## Results

- [[False output accepted]]

## External Connections

- [[Browser Full]]

## Deployment Context

- [[4 Browser Agent]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies
- [[Input Content Sanitization]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.lasso.security/blog/red-teaming-browsesafe-perplexity-prompt-injections-risks (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Ma2025-Browsesafe]] — BrowseSafe: Understanding and Preventing Prompt Injection Within AI Browser Agents.. The paper describes the BrowseSafe benchmark and classifier that this incident then evaded; it is not a write-up of the bypass. Evidence: "In this work, we examine the landscape of prompt injection attacks and synthesize a benchmark of attacks embedded in realistic HTML payloads."
- **Paper-level link (related):** [[Trawicki2025-Bypassing]] — Bypassing Prompt Injection and Jailbreak Detection in LLM Guardrails.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "We demonstrate two approaches for bypassing LLM prompt injection and jailbreak detection systems via traditional character injection methods and algorithmic Adversarial Machine Learning (AML) evasion techniques."
- **Technique and outcome literature (inherited from the linked entities):** [[Wei2023-Jailbroken]] (via [[Encoded payload]])
<!-- literature:end -->
