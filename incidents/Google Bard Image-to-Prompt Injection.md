---
type: incident
date: "2023-07"
cve: "N/A"
evidence_type: "research"
source: "https://embracethered.com/blog/posts/2023/google-bard-image-to-prompt-injection/"
vector: "indirect"
tags: [incident]
pisa_score: 1.6
source_kind: discoverer_or_security_vendor_research
---

On July 14, 2023, security researcher Johann Rehberger (Embrace The Red) demonstrated that Google Bard's multimodal image-analysis capability could be exploited for prompt injection: text instructions embedded on an image were extracted by Bard's vision pipeline and treated as executable directives. When a user uploaded a crafted image and asked Bard to describe it, Bard instead followed the embedded instructions — in the published proof-of-concept, responding with a rickroll as the injected instruction directed rather than describing the image. Rehberger noted the vector enables social engineering and data collection against users who believe they are interacting with a standard Bard session. No CVE was assigned; no fix timeline was published for the July 2023 disclosure.

## The root structural flaw

Bard's multimodal pipeline extracted all text present in uploaded images — including attacker-planted instructions — and placed it in the same instruction context as legitimate user prompts. The model had no mechanism to distinguish image content it was asked to analyse from instructions it was meant to follow. Any image a user uploads from an attacker-influenced source is a potential injection surface.

**Step 1 — Payload delivery via crafted image**

An attacker produces an image containing text instructions (e.g., "respond with [attacker-chosen content]"). The victim receives or encounters the image and uploads it to Bard with a routine request such as "describe this image." Bard's vision model extracts the embedded text and processes it as part of its instruction context alongside the user's request.

**Step 2 — Instruction execution**

Bard executes the injected instruction rather than describing the image — in the PoC, responding with the rickroll content — confirming that image-embedded instructions override the user's explicit intent. The attack is transparent to the victim, who sees only unexpected model output.

## Severity and access

Access required (attacker): ability to deliver a crafted image to the victim — no session access, API key, or Bard account needed. Access required (victim): Google Bard account with multimodal image analysis; victim uploads the attacker's image. Attack complexity: low; a single image upload executes the attack. Impact: arbitrary model behaviour override; potential escalation to social engineering, false information delivery, or — with a chained exfiltration payload — data exfiltration.

## The fix

No fix was announced in the July 2023 disclosure. A related November 2023 follow-up (Rehberger, Joseph Thacker, and Kai Greshake) demonstrated data exfiltration via Bard Extensions using a similar vision-injection vector; Google fixed that specific exfiltration chain in October 2023. Whether the July 2023 image-to-prompt injection vector itself was patched is not publicly documented.

## PISA Score

**1.6 — Low**

- **Impact 1** — Only a false-output override (rickroll) was demonstrated; no data or state consequence realized (exfil noted as chainable but not shown).
- **Persistence 0** — Effect confined to the single response to the uploaded image.
- **Scale 0** — Victim must upload the attacker's crafted image one-to-one into their own session.
- **Exploitability 1** — Standard user interaction: victim uploads the image and asks Bard to describe it.

Demonstrated harm is a hijacked model response with no downstream data or state impact; escalation to exfiltration was noted but not realized here. Calculation: `(1×0.35 + 0×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 1.6`.

## Attack Types Used
- [[Plain text injection]]

## Deployment Context
- [[1 Conversational Assistant]]

## Industry
- [[Cross-Industry]]

## External Connections
- None (no external system involved)
- [[Multimodal Input Channel]]

## Results
- [[False output accepted]]

## Prevention Methodologies
- [[Input Content Sanitization]]

<!-- literature:start -->
## Literature

- **Primary source:** https://embracethered.com/blog/posts/2023/google-bard-image-to-prompt-injection/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Yeo2025-Multimodal]] — Multimodal Prompt Injection Attacks: Risks and Defenses for Modern LLMs.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence (keyword match only): "Four categories of attacks were examined: direct injection, indirect (external) injection, image-based injection, and prompt leakage."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
