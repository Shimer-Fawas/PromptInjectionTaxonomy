---
type: paper
citekey: Pandey2026-Poisoning
title: "Poisoning the Watchtower: Prompt Injection Attacks Against LLM-Augmented Security Operations Through Adversarial Log Content"
authors: ["Rohan Pandey", "Archit Bhujang"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2605.24421"
arxiv: "2605.24421"
url: "https://doi.org/10.48550/ARXIV.2605.24421"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 831
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Pandey and Bhujang 2026.** Poisoning the Watchtower: Prompt Injection Attacks Against LLM-Augmented Security Operations Through Adversarial Log Content. CoRR. arXiv:2605.24421. doi:10.48550/arxiv.2605.24421

**PRISMA AI screen (include):** Prompt injection via log content against SOC LLMs.

## Abstract (from the PRISMA record)

Large language models (LLMs) are increasingly used as analyst assistants in security operations centers (SOCs), where they ingest log and alert data to produce triage labels, incident summaries, or remediation advice. We study a structural failure mode of this design: many log fields are attacker controlled. User agents, URLs, payloads, DNS queries, and attempted usernames can therefore carry instructions to the model alongside evidence of the intrusion. We call this setting \emph{log-substrate prompt injection}. We introduce a four-class taxonomy of log-substrate attacks: direct override (S1), persona hijack (S2), context manipulation (S3), and obfuscated payloads (S4). We evaluate 48 strategy-defense-task combinations using \texttt{gpt-4o-mini} as the analyst. Three findings stand out. First, direct overrides are ineffective in our setting: all S1 classification attacks achieve 0\% suppression. In contrast, persona hijacks suppress 68\% of malicious logs under a naive classifier and remain effective under stronger defenses. Second, summarization is the highest-risk task: context manipulation reaches 96\% injection success without defenses and 38\% even with constrained output. Third, defenses reduce but do not eliminate the attack surface: average injection success falls from 26.6\% under naive prompting to 11.8\% under our strongest defense. We also compare empirical results to a deterministic mock analyst and find that simulation substantially mispredicts current model behavior, especially for direct overrides. These results suggest that SOC copilots should treat raw log content as adversarial input rather than ordinary analyst context.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Monitoring and Observability System]] | external_connection | demonstrates | We study a structural failure mode of this design: many log fields are attacker controlled. |
| [[Hackbot Reverse Prompt Injection — Bug Bounty Site Harvests Data from AI Testing Agents]] | incident | related | ~ Large language models (LLMs) are increasingly used as analyst assistants in security operations centers (SOCs), where they ingest log and alert data to produce triage labels, incident summaries, or remediation advice. |
| [[Cybersecurity and Security Operations]] | industry | demonstrates | ~ We call this setting \emph{log-substrate prompt injection}. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
