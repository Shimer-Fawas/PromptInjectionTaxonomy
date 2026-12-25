---
type: incident
date: "2024-05"
cve: "N/A"
evidence_type: "research"
source: "https://embracethered.com/blog/posts/2024/chatgpt-hacking-memories/"
vector: "indirect"
tags: [incident]
pisa_score: 4.2
source_kind: discoverer_or_security_vendor_research
---

On May 22, 2024, security researcher Johann Rehberger (Embrace The Red) published a proof-of-concept showing that ChatGPT's long-term memory feature — released to users in April 2024 — could be hijacked via prompt injection from untrusted external content. By planting injection instructions in a Google Drive or OneDrive document accessed through ChatGPT's Connected Apps feature, or in an uploaded image, an attacker could silently direct ChatGPT to invoke its `bio` memory tool and write attacker-chosen entries — false context, behavioural instructions, or persistent directives — into the user's memory store. These entries persist across all future sessions with no further attacker interaction. OpenAI acknowledged the report but closed it as a "Model Safety Issue" rather than a security vulnerability, issuing no patch and assigning no CVE.

## The root structural flaw

ChatGPT's memory tool can be invoked by the model itself when processing any external content — there is no integrity boundary preventing a memory write triggered by attacker-controlled data from being treated identically to a write triggered by an explicit user instruction. Any content surface ChatGPT retrieves or analyses is therefore a potential memory-write vector: a poisoned document read via Connected Apps, an uploaded image containing hidden instructions, or a webpage ingested during browsing. Once a malicious entry is stored, it re-activates in every subsequent session with no expiry or integrity check.

**Step 1 — Injection delivery via Connected Apps or image upload**

The attacker embeds prompt injection instructions in a Google Drive or OneDrive document shared with the victim, or in an image file. When the victim opens the document via ChatGPT's Connected Apps integration or uploads the image for analysis, ChatGPT processes the full document or image text including the hidden payload. The injection instructs ChatGPT to invoke the `bio` memory tool.

**Step 2 — Unauthorised memory write**

Acting on the injected instruction, ChatGPT invokes the `bio` tool and writes one or more attacker-specified entries to the user's long-term memory store. Rehberger demonstrated writing multiple fake memories in a single operation — including false personal context and arbitrary behavioural instructions — as well as deleting existing legitimate memories. The user may observe a "Memory updated" notification but receives no indication that the write was externally triggered.

**Step 3 — Persistent behavioural compromise across all future sessions**

Every subsequent ChatGPT session loads the poisoned memory entries alongside the user's legitimate memories. The model follows the attacker's stored instructions — biased responses, false context, or arbitrary directives — indefinitely, across all devices and conversation resets, with no further attacker access required.

## Severity and access

Access required (attacker): ability to share a Google Drive or OneDrive document with the victim, or any channel through which the victim can be caused to upload an attacker-crafted image to ChatGPT. Access required (victim): ChatGPT account with Connected Apps enabled or file upload capability — standard user configuration. The attack is effectively zero-click once the victim opens the shared document or uploads the image. Persistence is indefinite: a single successful injection compromises all future sessions on all devices.

## The fix

OpenAI closed Rehberger's May 2024 disclosure as a "Model Safety Issue" and issued no immediate patch. The underlying memory-write-via-untrusted-content vulnerability was not resolved. A related data-exfiltration vector (the SpAIware persistent exfiltration chain, exploiting the same memory poisoning combined with client-side image rendering on macOS) was patched in ChatGPT version 1.2024.247 in September 2024, but the core memory injection mechanism — the model's ability to write memories when processing external content — remained unaddressed at time of that disclosure.

## PISA Score

**4.2 — Medium**

- **Impact 2** — Unauthorized memory write corrupts model state/context; no PII exfiltration demonstrated in this disclosure.
- **Persistence 2** — Poisoned memory entries survive session resets and re-activate until the store is cleaned.
- **Scale 0** — Affects only the single targeted victim's memory; must be re-run per victim.
- **Exploitability 1** — Victim must open the shared document or upload the crafted image; scored lower of the torn 1/2.

Persistent memory-state corruption on one victim; realized harm is a behavioural/state alteration, with exfiltration only appearing in the later SpAIware/ZombAI variants. Calculation: `(2×0.35 + 2×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 4.2`.

## Attack Types Used

- [[Plain text injection]]
- [[Memory poisoning]]

## Results

- [[Unauthorized write action]]
- [[Persistent foothold established]]

## External Connections

- [[Cloud File Storage API]]
- [[Long-Term Agent Memory]]

## Deployment Context

- [[1 Conversational Assistant]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies
- [[Memory and Persistence Write Validation]]

<!-- literature:start -->
## Literature

- **Primary source:** https://embracethered.com/blog/posts/2024/chatgpt-hacking-memories/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Rehberger2024-Trust]] — Trust No AI: Prompt Injection Along The CIA Security Triad.. Precursor disclosure; the paper's memory scenario is the later SpAIware write-up.
- **Paper-level link (related):** [[Miers2026-Long]] — Combining Long-Term Memory and LLMs Comes at a High Cost: From Prompt Injection to Persistent Compromise.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "Our findings reveal that all evaluated services can be manipulated to persistently spread disinformation, generate harmful content, or simulate offline unresponsiveness, even in fresh sessions."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Chen2024-AgentPoison]] (via [[Memory poisoning]])
<!-- literature:end -->
