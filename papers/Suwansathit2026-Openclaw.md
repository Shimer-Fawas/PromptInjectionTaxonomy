---
type: paper
citekey: Suwansathit2026-Openclaw
title: "A Security Analysis of the OpenClaw AI Agent Framework"
authors: ["Surada Suwansathit", "Yuxuan Zhang", "Guofei Gu"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2603.27517"
arxiv: "2603.27517"
url: "http://arxiv.org/abs/2603.27517v3"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 45
prisma_ai_screen: likely_exclude
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Suwansathit et al. 2026.** A Security Analysis of the OpenClaw AI Agent Framework. arXiv. arXiv:2603.27517. doi:10.48550/arxiv.2603.27517

**PRISMA AI screen (likely_exclude):** General security taxonomy of OpenClaw advisories; prompt injection is one attack axis item.

## Abstract (from the PRISMA record)

AI agent frameworks connecting large language model (LLM) reasoning to host execution surfaces -- shell, filesystem, containers, and messaging -- introduce security challenges structurally distinct from conventional software. We present a systematic taxonomy of 470 advisories filed against OpenClaw, an open-source AI agent runtime, organized by architectural layer and trust-violation type. Vulnerabilities cluster along two orthogonal axes: (1) the system axis, reflecting the architectural layer (exec policy, gateway, channel, sandbox, browser, plugin, agent/prompt); and (2) the attack axis, reflecting adversarial techniques (identity spoofing, policy bypass, cross-layer composition, prompt injection, supply-chain escalation). Patch-differential evidence yields three principal findings. First, three Moderate- or High-severity advisories in the Gateway and Node-Host subsystems compose into a complete unauthenticated remote code execution (RCE) path -- spanning delivery, exploitation, and command-and-control -- from an LLM tool call to the host process. Second, the exec allowlist, the primary command-filtering mechanism, relies on a closed-world assumption that command identity is recoverable via lexical parsing. This is invalidated by shell line continuation, busybox multiplexing, and GNU option abbreviation. Third, a malicious skill distributed via the plugin channel executed a two-stage dropper within the LLM context, bypassing the exec pipeline and demonstrating that the skill distribution surface lacks runtime policy enforcement. The dominant structural weakness is per-layer trust enforcement rather than unified policy boundaries, making cross-layer attacks resilient to local remediation.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Messaging API]] | external_connection | demonstrates | ~ AI agent frameworks connecting large language model (LLM) reasoning to host execution surfaces -- shell, filesystem, containers, and messaging -- introduce security challenges structurally distinct from conventional software. |
| [[NVIDIA NemoClaw Sandbox Data Exfiltration — SOUL.md Config Poisoning and Emoji-Encoded Egress]] | incident | related | We present a systematic taxonomy of 470 advisories filed against OpenClaw, an open-source AI agent runtime, organized by architectural layer and trust-violation type. |
| [[OpenClaw Config Mutation Cluster — CVE-2026-35650]] | incident | related | We present a systematic taxonomy of 470 advisories filed against OpenClaw, an open-source AI agent runtime, organized by architectural layer and trust-violation type. |
| [[OpenClaw Prompt Injection and Credential Theft — Giskard Audit]] | incident | related | We present a systematic taxonomy of 470 advisories filed against OpenClaw, an open-source AI agent runtime, organized by architectural layer and trust-violation type. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
