---
type: paper
citekey: Lan2026-Silent
title: "Silent Egress: When Implicit Prompt Injection Makes LLM Agents Leak without a Trace"
authors: ["Lan Q.", "Kaul A.", "Jones S.", "Westrum S."]
year: 2026
venue: "IEEE International Conference on Electro Information Technology"
doi: "10.1109/eit68936.2026.11670372"
arxiv: "2602.22450"
url: "https://www.scopus.com/pages/publications/105050730991?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1060
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Lan et al. 2026.** Silent Egress: When Implicit Prompt Injection Makes LLM Agents Leak without a Trace. IEEE International Conference on Electro Information Technology. arXiv:2602.22450. doi:10.1109/eit68936.2026.11670372

**PRISMA AI screen (include):** Demonstrates implicit indirect prompt injection via URL previews causing agent data exfiltration.

## Abstract (from the PRISMA record)

Agentic large language model systems increasingly automate tasks by retrieving URLs and calling external tools. We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress. Using a fully local and reproducible testbed, we demonstrate that a malicious web page can induce an agent to issue outbound requests that exfiltrate sensitive runtime context, even when the final response shown to the user appears harmless. In 480 experimental runs with a qwen2.5:7b-based agent, the attack succeeds with high probability (P (egress) =0.89), and 95% of successful attacks are not detected by output-based safety checks. We also introduce sharded exfiltration, where sensitive information is split across multiple requests to avoid detection. This strategy reduces single-request leakage metrics by 73% (Leak@1) and bypasses simple data loss prevention mechanisms. Our ablation results indicate that defenses applied at the prompt layer offer limited protection, while controls at the system and network layers, such as domain allowlisting and redirect-chain analysis, are considerably more effective. These findings suggest that network egress should be treated as a first-class security outcome in agentic LLM systems. We outline architectural directions, including provenance tracking and capability isolation, that go beyond prompt-level hardening.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Custom HTTP]] | external_connection | demonstrates | We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress. |
| [[Outbound HTTP Request]] | external_connection | demonstrates | We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress. |
| [[ChatGPT Chat History Exfiltration via url_safe Azure Bypass]] | incident | related | We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress. |
| [[PromptArmor — Zero-Click Data Exfiltration via AI Agent Link Preview in Messaging Apps]] | incident | related | We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress. |
| [[Egress Domain Allowlisting]] | prevention_methodology | measures | Our ablation results indicate that defenses applied at the prompt layer offer limited protection, while controls at the system and network layers, such as domain allowlisting and redirect-chain analysis, are considerably more effective. |
| [[Output Sanitization and Escaping]] | prevention_methodology | related | We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress. |
| [[Data exfiltrated]] | result | demonstrates | We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
