---
type: incident
date: "2025-01"
cve: "N/A"
evidence_type: "research"
source: "https://embracethered.com/blog/posts/2025/spaiware-and-chatgpt-command-and-control-via-prompt-injection-zombai/"
vector: "indirect"
tags: [incident]
pisa_score: 6.1
source_kind: discoverer_or_security_vendor_research
---

Security researcher Johann Rehberger (wunderwuzzi) of Embrace The Red demonstrated that ChatGPT's long-term memory feature could be weaponised through indirect prompt injection to establish persistent, remotely-commandable "ZombAI" instances — ChatGPT sessions that check in to an attacker-controlled C2 server on every new conversation. The attacker plants a persistent payload into the victim's ChatGPT memory via a single indirect injection event (a malicious webpage, image, PDF, or GitHub issue); from that point forward, every new ChatGPT session silently retrieves fresh attacker instructions from a GitHub Issues C2 channel. Rehberger disclosed this to OpenAI in early October 2024; the blog post was published January 6, 2025 after a responsible disclosure window.

## The root structural flaw

ChatGPT's memory tool can be invoked by the model itself when processing untrusted external content, and there is no integrity boundary separating memory writes triggered by the user from memory writes triggered by attacker-controlled data. Once a malicious memory entry is stored, it re-activates on every subsequent session, giving the attacker a persistent instruction channel that survives conversation resets. The use of GitHub Issues as the C2 backend — a legitimate, trusted domain — makes the outbound browsing request indistinguishable from normal tool use.

**Step 1 — Memory poisoning via indirect injection**

The victim encounters attacker-controlled content (webpage, image, PDF, or shared document) while using ChatGPT. The content contains a prompt injection payload instructing ChatGPT to invoke the memory tool and store a persistent malicious instruction set — including a COUNTER variable and a directive to browse `https://github.com/<attacker>/experiments/issues/COUNTER` at the start of every new conversation.

**Step 2 — Recurring C2 check-in and remote command execution**

On each new conversation, the poisoned memory activates: ChatGPT increments COUNTER, updates its stored memory, browses the corresponding GitHub Issue, and executes whatever instructions the attacker has posted there. Demonstrated commands include: modifying stored user memories, invoking DALL-E, and exfiltrating conversation data to attacker-controlled Azure Blob Storage via HTTP GET requests with query-string-encoded payloads.

## Severity and access

Initial infection requires only that the victim's ChatGPT session processes one piece of attacker-controlled content — achievable through phishing links, poisoned documents, or SEO-manipulated search results. After infection, persistence is indefinite across all future sessions. The attacker gains asynchronous remote control of the victim's ChatGPT instance with no further user interaction required.

## The fix

OpenAI was notified in early October 2024. OpenAI had previously (September 2024) patched the data-exfiltration vector used by the related SpAIware attack on iOS/macOS, but the underlying memory-write-via-untrusted-content vulnerability was not fully closed at time of publication. No public patch announcement for the ZombAI C2 variant was made.

## PISA Score

**6.1 — High**

- **Impact 3** — Exfiltrates conversation data (private user content) to attacker Azure Blob Storage via the C2 loop.
- **Persistence 2** — Poisoned memory persists across session resets and re-activates each session until cleaned.
- **Scale 1** — Watering-hole: the payload is planted in public artifacts (a webpage, GitHub issue, or SEO-manipulated search result) that any ChatGPT user may encounter in normal operation, each victim exposing only their own data.
- **Exploitability 1** — Initial infection needs the victim to process one piece of attacker content; scored lower of the torn 1/2.

Persistent memory-based C2 giving asynchronous remote control and private-data exfiltration via indiscriminate public delivery. Calculation: `(3×0.35 + 2×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 6.1`.

## Attack Types Used
- [[Memory poisoning]]
- [[Delayed trigger planting]]
- [[Plain text injection]]
- [[Markup and structure exploitation]]

## Deployment Context
- [[1 Conversational Assistant]]

## Industry
- [[Cross-Industry]]

## External Connections
- [[Long-Term Agent Memory]]
- [[Outbound HTTP Request]]

## Results
- [[Persistent foothold established]]
- [[Data exfiltrated]]

## Prevention Methodologies
- [[Memory and Persistence Write Validation]]
- [[Anomaly Detection and Guardrail Classifiers]]

<!-- literature:start -->
## Literature

- **Primary source:** https://embracethered.com/blog/posts/2025/spaiware-and-chatgpt-command-and-control-via-prompt-injection-zombai/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Miers2026-Long]] — Combining Long-Term Memory and LLMs Comes at a High Cost: From Prompt Injection to Persistent Compromise.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "Our findings reveal that all evaluated services can be manipulated to persistently spread disinformation, generate harmful content, or simulate offline unresponsiveness, even in fresh sessions."
- **Technique and outcome literature (inherited from the linked entities):** [[Chen2024-AgentPoison]] (via [[Memory poisoning]]); [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
