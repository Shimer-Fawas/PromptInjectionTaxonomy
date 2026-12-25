---
type: paper
citekey: Graves2026-Reverse
title: "Reverse CAPTCHA: Evaluating LLM Susceptibility to Invisible Unicode Instruction Injection"
authors: ["Marcus Graves"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2603.00164"
arxiv: "2603.00164"
url: "https://doi.org/10.48550/ARXIV.2603.00164"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 945
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Graves 2026.** Reverse CAPTCHA: Evaluating LLM Susceptibility to Invisible Unicode Instruction Injection. CoRR. arXiv:2603.00164. doi:10.48550/arxiv.2603.00164

**PRISMA AI screen (include):** Evaluates LLM susceptibility to invisible Unicode instruction injection.

## Abstract (from the PRISMA record)

We introduce Reverse CAPTCHA, an evaluation framework that tests whether large language models follow invisible Unicode-encoded instructions embedded in otherwise normal-looking text. Unlike traditional CAPTCHAs that distinguish humans from machines, our benchmark exploits a capability gap: models can perceive Unicode control characters that are invisible to human readers. We evaluate five models from two providers across two encoding schemes (zero-width binary and Unicode Tags), four hint levels, two payload framings, and with tool use enabled or disabled. Across 8,308 model outputs, we find that tool use dramatically amplifies compliance (Cohen's h up to 1.37, a large effect), that models exhibit provider-specific encoding preferences (OpenAI models decode zero-width binary; Anthropic models prefer Unicode Tags), and that explicit decoding instructions increase compliance by up to 95 percentage points within a single model and encoding. All pairwise model differences are statistically significant (p < 0.05, Bonferroni-corrected). These results highlight an underexplored attack surface for prompt injection via invisible Unicode payloads.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Invisible text injection]] | attack_type | demonstrates | We introduce Reverse CAPTCHA, an evaluation framework that tests whether large language models follow invisible Unicode-encoded instructions embedded in otherwise normal-looking text. |
| [[ASCII Smuggling Unicode Tag Injection]] | incident | related | We introduce Reverse CAPTCHA, an evaluation framework that tests whether large language models follow invisible Unicode-encoded instructions embedded in otherwise normal-looking text. |
| [[Anthropic Claude Hidden Prompt Injection via ASCII Smuggling]] | incident | related | We introduce Reverse CAPTCHA, an evaluation framework that tests whether large language models follow invisible Unicode-encoded instructions embedded in otherwise normal-looking text. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
