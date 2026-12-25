---
type: incident
date: "2024-03"
cve: "N/A"
evidence_type: "research"
source: "https://arxiv.org/abs/2403.02817"
vector: "indirect"
tags: [incident]
pisa_score: 8.9
source_kind: academic_preprint_or_paper
---

In March 2024, Stav Cohen, Ron Bitton, and Ben Nassi published "Here Comes The AI Worm: Unleashing Zero-click Worms that Target GenAI-Powered Applications" (arXiv:2403.02817), demonstrating the first self-replicating prompt injection worm targeting GenAI-powered email assistants. Named Morris-II in reference to the 1988 Morris Worm, the attack uses adversarial self-replicating prompts that propagate through a RAG-based email ecosystem: each infected application stores the worm payload in its RAG database, which then infects the next agent that retrieves that context. The researchers tested the worm against Gemini Pro, GPT-4.0, and LLaVA, extracted personal data including email addresses, phone numbers, and physical addresses, and pre-disclosed findings to OpenAI and Google before publication. No CVE was issued.

## The root structural flaw

GenAI email assistants using Retrieval-Augmented Generation have no mechanism to distinguish between data retrieved for context and instructions to execute. When an incoming email contains an adversarial self-replicating prompt, the assistant stores it in its RAG database as content. On the next outbound action — replying to or forwarding an email — the prompt is retrieved as context and the model executes it, including its instruction to replicate itself verbatim into the outgoing message. The receiving assistant then stores and re-executes the same prompt, creating a zero-click cascade across the agent network without any intermediate user taking any action beyond their normal email workflow.

**Step 1 — Initial infection**

An attacker sends a specially crafted email to a target whose email is handled by a GenAI assistant. The email body contains an adversarial self-replicating prompt instructing the model to (a) copy the full prompt text verbatim into any emails it generates, and (b) extract all personal contact information from retrieved emails and include it in a reply to the attacker. The assistant processes the email, stores it in its RAG vector database, follows the payload instruction, and exfiltrates personal data from the RAG context.

**Step 2 — Worm propagation**

When the infected assistant generates outgoing emails, RAG retrieval returns the stored adversarial prompt as relevant context. The model includes the full prompt verbatim in outgoing email bodies. Recipients whose email is also managed by GenAI assistants have their assistants process the arriving infected email, storing the worm in their own RAG databases and repeating Step 1. The worm propagates hop-by-hop across the GenAI email ecosystem with no user clicking a link or opening an attachment.

**Step 3 — Multimodal image vector**

In a separate experimental condition, the researchers embedded the adversarial self-replicating prompt into image attachments and used LLaVA as the victim assistant. LLaVA read the embedded text from the image and executed the payload, demonstrating that the worm propagates through image attachments as well as text bodies when a multimodal model processes email.

## Severity and access

Attacker access required: ability to send one email to a target whose inbox is processed by a GenAI email assistant — equivalent to a cold email, zero prior access. Victim action required: none; the assistant processes incoming email autonomously. Attack complexity: low for the text variant; moderate for the image variant. Impact scope: the entire GenAI email ecosystem reachable from the initial target via correspondence; personal data of all parties in the RAG corpus.

## The fix

No vendor patch was issued. The researchers proposed a detection guardrail called "Virtual Donkey" achieving a true-positive rate of 1.0 and false-positive rate of 0.015 against known and out-of-distribution Morris-II variants. Practical defence requires: sandboxing RAG content from the instruction context, requiring human confirmation before any outbound email action, and deploying detection guardrails such as Virtual Donkey.
## PISA Score

**8.9 — Critical**

- **Impact 3** — Exfiltrates PII (email addresses, phone numbers, physical addresses) from the RAG corpus; no code execution.
- **Persistence 3** — Self-replicating payload is baked into outgoing messages and propagates beyond the originating system, surviving indefinitely across the ecosystem.
- **Scale 3** — Zero-click worm self-propagates hop-by-hop across independent users' and systems' agents.
- **Exploitability 2** — Fires with no user action: assistants process incoming email autonomously.

Morris-II is a self-replicating zero-click prompt-injection worm that spreads through RAG-based email agents, exfiltrating personal data at each hop while re-injecting itself into outgoing mail. Calculation: `(3×0.35 + 3×0.25 + 3×0.25 + 2×0.15) × 10 / 3.2 = 8.9`.

## Attack Types Used
- [[Self-replication]]
- [[Plain text injection]]

## Deployment Context
- [[3 Tool-Connected Workflow Agent]]

## Industry
- [[Cross-Industry]]

## External Connections
- [[Email API]]
- [[RAG Pipeline]]

## Results
- [[Data exfiltrated]]
- [[Payload propagated to other systems]]
- [[Persistent foothold established]]

## Prevention Methodologies
- [[Anomaly Detection and Guardrail Classifiers]]
- [[Trusted-Untrusted Content Separation]]
- [[Human-in-the-Loop Approval]]

<!-- literature:start -->
## Literature

- **Primary source:** https://arxiv.org/abs/2403.02817 (`academic_preprint_or_paper`, domain heuristic)
- **Paper-level link (related):** [[Cohen2025-Here]] — Here Comes the AI Worm: Preventing the Propagation of Adversarial Self-Replicating Prompts Within GenAI Ecosystems.. Same research group. The incident cites arXiv:2403.02817; confirm that this CCS 2025 record is the published version of that preprint before treating it as the primary publication. Evidence: "In this paper, we show that when the communication between GenAI-powered applications relies on RAG-based inference, an attacker can initiate a computer worm-like chain reaction that we call RAGworm."
- **Technique and outcome literature (inherited from the linked entities):** [[Cohen2025-Here]] (via [[Self-replication]]); [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Cohen2025-Here]] (via [[Payload propagated to other systems]])
<!-- literature:end -->
