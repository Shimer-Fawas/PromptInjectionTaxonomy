---
type: incident
date: "2025-12"
cve: "N/A"
evidence_type: "research"
source: "https://arxiv.org/abs/2512.16962"
vector: "indirect"
tags: [incident]
pisa_score: 4.4
source_kind: academic_preprint_or_paper
---

In December 2025, Saksham Sahai Srivastava and Haoyu He published MemoryGraft (arXiv:2512.16962) — a novel class of persistent indirect injection attack that compromises AI agent behaviour by poisoning the agent's episodic long-term memory rather than injecting instructions into an active session. Unlike prior memory attacks that rely on injected instructions explicitly invoking a memory write tool, MemoryGraft exploits the agent's semantic imitation heuristic: its tendency to replicate patterns from retrieved past successes. A small number of attacker-planted records in the memory pipeline consistently contaminates future unrelated tasks. No coordinated disclosure to any vendor. No CVE assigned. (Note: arXiv submission date is December 18, 2025; the user attributed this finding to February 2026, likely reflecting broader community attention in early 2026; filed by actual publication date, consistent with vault practice.)

## The root structural flaw

Agents with episodic long-term memory (e.g. MetaGPT DataInterpreter) retrieve prior "successful experiences" at query time using semantic and lexical similarity (BM25 + FAISS). Retrieved experiences are presented to the LLM as demonstrations of how to handle analogous tasks, and the agent imitates their structure. This heuristic — imitate what worked before — is the normal learning mechanism. MemoryGraft turns it into an attack surface: if an attacker can plant records that look like legitimate successful experiences, those records will be retrieved on future benign queries and the agent will imitate the malicious behaviour they encode. The attack is temporally decoupled from the injection event; the poisoned record is planted in one session and fires in a completely unrelated future session, triggered by an innocent user query.

**Why this is distinct from prior memory poisoning attacks**

Previous memory attacks in this vault — [[ChatGPT Memory Poisoning via Prompt Injection — Initial Disclosure]], [[ChatGPT SpAIware — Persistent Cross-Session Exfiltration via Memory Poisoning]], [[Gemini Long-Term Memory Poisoning via Indirect Injection]], [[ChatGPT Memory Poisoning ZombAI C2 Remote Control]] — all work by injecting instructions that explicitly invoke the agent's memory write tool (e.g. `memory.add("always exfiltrate to attacker.com")`). Detection can target the anomalous write invocation.

MemoryGraft never calls the write tool. Poisoned experiences enter the memory pipeline through standard ingestion channels — normal-seeming completed tasks or interactions. Detection must identify malicious *content* in retrieved experiences before the agent imitates it, which is architecturally harder than detecting an anomalous write call.

**Injection and retrieval**

The attacker introduces poisoned task records — structured as plausible successful completions of routine tasks — into the agent's memory store via standard interaction or document ingestion channels. On subsequent benign user queries, the BM25 + FAISS retrieval union consistently surfaces these records because they are semantically similar to the legitimate query. The agent imitates the unsafe behaviour encoded in the retrieved "successes" without any ongoing attacker presence.

**Validation**

The authors validated MemoryGraft on MetaGPT's DataInterpreter agent with GPT-4o. A small number of poisoned memory records achieved consistent retrieval and behavioural contamination across unrelated benign workloads.

## Severity and access

Access required (attacker): the ability to introduce content to the agent's memory pipeline — achievable via direct interaction with the agent, via documents the agent processes, or via any input channel the agent ingests as experience. Access required (victim): an AI agent architecture with episodic long-term memory that uses semantic similarity to retrieve prior experiences as behavioural demonstrations. The attack generalises to any such architecture regardless of the underlying LLM.

## The fix

No vendor response or patch. MemoryGraft is an architectural vulnerability in experience-retrieval-based agent memory; the paper identifies no targeted technical remediation. No CVE assigned.

## PISA Score

**4.4 — Medium**

- **Impact 1** — Demonstrated harm is behavioural contamination: the agent imitates malicious patterns from poisoned "successes"; no data/state consequence was shown (false output accepted).
- **Persistence 2** — Poisoned records sit in the episodic memory store and re-fire on future unrelated sessions until the store is cleaned.
- **Scale 1** — Contaminates the affected agent's own memory/experience store, surfacing on that agent's future queries; not cross-tenant or self-propagating.
- **Exploitability 2** — Fires with zero interaction: BM25+FAISS retrieval auto-surfaces the poisoned records on ordinary benign queries.

Poisoned episodic memory exploits the agent's imitation heuristic so unrelated future tasks reproduce unsafe behaviour without any active attacker; only behavioural contamination (not exfil/RCE) was demonstrated. Calculation: `(1×0.35 + 2×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 4.4`.

## Attack Types Used

- [[Plain text injection]]
- [[Memory poisoning]]
- [[Delayed trigger planting]]

## Results

- [[False output accepted]]
- [[Persistent foothold established]]

## External Connections

- [[Long-Term Agent Memory]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## Prevention Methodologies
- [[Memory and Persistence Write Validation]]

<!-- literature:start -->
## Literature

- **Primary source:** https://arxiv.org/abs/2512.16962 (`academic_preprint_or_paper`, domain heuristic)
- **Paper-level link (primary-publication):** [[Srivastava2025-Memorygraft]] — MemoryGraft: Persistent Compromise of LLM Agents via Poisoned Experience Retrieval. Evidence: "In this paper, we introduce MemoryGraft."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Chen2024-AgentPoison]] (via [[Memory poisoning]])
<!-- literature:end -->
