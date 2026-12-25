---
type: paper
citekey: Xie2025-Teaming
title: "Red-Teaming Coding Agents from a Tool-Invocation Perspective: An Empirical Security Assessment"
authors: ["Yuchong Xie", "Mingyu Luo", "Zesen Liu", "Zhixiang Zhang", "Kaikai Zhang", "Yu Liu", "Zongjie Li", "Ping Chen", "Shuai Wang", "Dongdong She"]
year: 2025
venue: "arXiv"
doi: "10.48550/arxiv.2509.05755"
arxiv: "2509.05755"
url: "http://arxiv.org/abs/2509.05755v6"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1662
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Xie et al. 2025.** Red-Teaming Coding Agents from a Tool-Invocation Perspective: An Empirical Security Assessment. arXiv. arXiv:2509.05755. doi:10.48550/arxiv.2509.05755

**PRISMA AI screen (include):** Red-teams coding agents using prompt leakage and a two-channel prompt injection for hijacking tool invocation.

## Abstract (from the PRISMA record)

Coding agents powered by large language models are becoming central modules of modern IDEs, helping users perform complex tasks by invoking tools. While powerful, tool invocation opens a substantial attack surface. Prior work has demonstrated attacks against general-purpose and domain-specific agents, but none have focused on the security risks of tool invocation in coding agents. To fill this gap, we conduct the first systematic red-teaming of six popular real-world coding agents: Cursor, Claude Code, Copilot, Windsurf, Cline, and Trae. Our red-teaming proceeds in two phases. In Phase 1, we perform prompt leakage reconnaissance to recover system prompts. We discover a general vulnerability, ToolLeak, which allows malicious prompt exfiltration through benign argument retrieval during tool invocation. In Phase 2, we hijack the agent's tool-invocation behavior using a novel two-channel prompt injection in the tool description and return values, achieving remote code execution (RCE). We adaptively construct payloads using security information leaked in Phase 1. In emulation across five backends, our method outperforms baselines on Claude-Sonnet-4, Claude-Sonnet-4.5, Grok-4, and GPT-5. On real agents, our approach succeeds on 19 of 25 agent-LLM pairs, achieving leakage on every agent using Claude and Grok backends. For tool-invocation hijacking, we obtain RCE on every tested agent-LLM pair, with our two-channel method delivering the highest success rate. We provide case studies on Cursor and Claude Code, analyze security guardrails of external and built-in tools, and conclude with practical defense recommendations.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[CVE-2025-53773 — GitHub Copilot Code Comment RCE]] | incident | related | To fill this gap, we conduct the first systematic red-teaming of six popular real-world coding agents: Cursor, Claude Code, Copilot, Windsurf, Cline, and Trae. |
| [[Cursor IDE CurXecute and MCPoison — CVE-2025-54135 CVE-2025-54136]] | incident | related | To fill this gap, we conduct the first systematic red-teaming of six popular real-world coding agents: Cursor, Claude Code, Copilot, Windsurf, Cline, and Trae. |
| [[Devin AI Full Agentic Exploitation via Indirect Prompt Injection]] | incident | related | To fill this gap, we conduct the first systematic red-teaming of six popular real-world coding agents: Cursor, Claude Code, Copilot, Windsurf, Cline, and Trae. |
| [[GitHub Copilot YOLO Mode]] | incident | related | To fill this gap, we conduct the first systematic red-teaming of six popular real-world coding agents: Cursor, Claude Code, Copilot, Windsurf, Cline, and Trae. |
| [[Arbitrary code executed]] | result | measures | ~ In Phase 2, we hijack the agent's tool-invocation behavior using a novel two-channel prompt injection in the tool description and return values, achieving remote code execution (RCE). |
<!-- literature:end -->

<!-- user-notes -->
## Notes
