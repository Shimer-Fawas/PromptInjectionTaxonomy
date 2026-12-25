---
type: paper
citekey: Yang2026-Approval
title: "From Approval to Abuse: Privilege Escalation Attacks on Harness-Protected Coding Agents"
authors: ["Xianglin Yang", "Yechao Zhang", "Jiahao Liu", "Yulin Chen", "Yuxin Cao", "Bryan Hooi", "Jiaheng Zhang"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2610.22987"
arxiv: "2610.22987"
url: "http://arxiv.org/abs/2610.22987v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 516
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Yang et al. 2026.** From Approval to Abuse: Privilege Escalation Attacks on Harness-Protected Coding Agents. arXiv. arXiv:2610.22987. doi:10.48550/arxiv.2610.22987

**PRISMA AI screen (needs_human):** Attack where untrusted repository context steers coding agents into dangerous permission rules, an injection-style attack.

## Abstract (from the PRISMA record)

Coding agents use execution harnesses to constrain the consequences of prompt injection by enforcing permission boundaries. These systems deterministically intercept any out-of-sandbox action and prompt the user for approval. To reduce approval fatigue, users can approve allow-rules proposed by the agent, after which any future action matching the rule is allowed without a prompt. In this work, we show that this mechanism introduces a new risk: untrusted context can influence the permissions presented for approval, with consequences extending beyond the immediate task. We investigate privilege escalation targeting this permission-update process. Specifically, adversarial context planted in a repository can reliably steer an agent performing a routine task into requesting a plausibly justified, yet dangerously broad allow-rule. If the user approves the request, the saved rule can effectively blind the harness, enabling adversaries to execute malicious actions that would otherwise require approval, without triggering human oversight. Across production platforms, including Claude Code and Codex CLI, we demonstrate that agents successfully elicit the target allow-rules in 58% of experimental instances. Once acquired, these rules exhibit a massive semantic blast radius, covering 56.9% of category-specific capability test cases. To further quantify the downstream risk, we show that conditional on rule approval, our exploit achieves verified, silent goal completion in 47 of the 58 eligible instances (81.0%), undermining the safety promise of human-in-the-loop oversight.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Agent delegation abuse]] | attack_type | demonstrates | In this work, we show that this mechanism introduces a new risk: untrusted context can influence the permissions presented for approval, with consequences extending beyond the immediate task. |
| [[Autonomous security bypass]] | attack_type | demonstrates | In this work, we show that this mechanism introduces a new risk: untrusted context can influence the permissions presented for approval, with consequences extending beyond the immediate task. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
