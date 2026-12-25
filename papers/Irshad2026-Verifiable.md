---
type: paper
citekey: Irshad2026-Verifiable
title: "The Verifiable Action Card: Trustworthy Human-in-the-Loop Control for Secure Autonomous Agents"
authors: ["Hasnain Irshad", "Anam Mughees", "Neelam Mughees", "Abdullah Mughees", "Imtiaz Ali Soomro"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2609.18411"
arxiv: "2609.18411"
url: "http://arxiv.org/abs/2609.18411v2"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1161
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Irshad et al. 2026.** The Verifiable Action Card: Trustworthy Human-in-the-Loop Control for Secure Autonomous Agents. arXiv. arXiv:2609.18411. doi:10.48550/arxiv.2609.18411

**PRISMA AI screen (needs_human):** Architectural defense against indirect prompt injection and deceptive confirmation in agentic browsers.

## Abstract (from the PRISMA record)

Agentic browsers can execute security-sensitive actions under a user's authenticated session, making indirect prompt injection and deceptive confirmation interfaces a direct threat to action integrity. Existing human-in-the-loop (HITL) safeguards are insufficient when the approval prompt itself can be influenced by untrusted page content or model-generated text. We present the \emph{Verifiable Action Card} (VAC), an architectural defence that reconstructs approval information from the ground-truth pending browser action and trusted intent provenance, renders it out-of-band in the trusted browser chrome, and binds approval to the exact action re-verified at dispatch. VAC combines provenance fencing, a ground-truth action descriptor, default-deny confirmation, provenance-aware risk gating, and execution binding. We implement VAC in a complete agentic browser and evaluate it on a 24-scenario benchmark covering confused-deputy attacks, Lies-in-the-Loop dialog forging, indirect prompt injection, adaptive action substitution, provenance evasion, and legitimate tasks. Across the evaluated LLMs, attack success without VAC ranges from $68\%$ to $100\%$, whereas VAC reduces attack success to $0\%$ on every model, with $78\%$ legitimate-task completion and a $0\%$ false-block rate. These results show that grounding approval in the action that will actually execute provides architectural protection against security failures that prompt-level defences and conventional HITL confirmation cannot reliably prevent.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Human-in-the-Loop Approval]] | prevention_methodology | proposes-defence | ~ Existing human-in-the-loop (HITL) safeguards are insufficient when the approval prompt itself can be influenced by untrusted page content or model-generated text. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
