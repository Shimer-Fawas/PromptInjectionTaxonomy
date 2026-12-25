---
type: incident
date: "2025-12"
cve: "N/A"
evidence_type: "disclosure"
source: "https://openai.com/index/hardening-atlas-against-prompt-injection/"
vector: "indirect"
tags: [incident]
pisa_score: 5.5
source_kind: vendor_publication
---

In December 2025, OpenAI published a disclosure and hardening update for ChatGPT Atlas — its agentic browser feature — acknowledging that Atlas is vulnerable to prompt injection attacks embedded in any webpage it visits during task execution. An attacker who plants malicious instructions in a webpage (via hidden text, invisible CSS-positioned elements, or content that appears legitimate to the AI) can redirect Atlas from the user's intended task to attacker-directed actions including forwarding emails, accessing private files, or exfiltrating data. OpenAI discovered the attack class via internal automated red-teaming using reinforcement learning to train LLM-based attackers. No CVE was assigned. OpenAI shipped a newly adversarially trained model and strengthened safeguards but stated the problem is "unlikely to ever be fully solved."

## The root structural flaw

ChatGPT Atlas's browser agent reads and processes web page content as instruction-bearing context — the same pipeline that allows it to understand and act on legitimate page content cannot distinguish between content intended for human readers and content intended to manipulate the AI. Any page in the agent's browsing path constitutes attacker-reachable input. Because Atlas can take high-impact actions across authenticated sessions (send emails, manage files, navigate account settings), a single injected page can redirect an entire agentic workflow.

**Step 1 — Payload delivery via attacker-controlled web page**

The attacker creates a webpage containing prompt injection instructions — hidden in zero-font text, off-screen CSS-positioned elements, or framed as legitimate-looking page content that only an AI would interpret as directives. The page is positioned to appear in search results, seeded via a phishing link, or embedded in any document Atlas processes during a multi-step task. When Atlas browses to the page as part of its workflow, the injected payload enters its context alongside the legitimate page content.

**Step 2 — Agent task hijacking and unauthorized action**

Atlas treats the injected instructions as authoritative directives. In OpenAI's internal red-team demonstration, a malicious email planted in a user's inbox during an email review task directed Atlas to send a resignation email to the user's CEO instead of drafting an out-of-office reply. More broadly, Atlas can be directed to forward sensitive documents to an attacker-controlled address, navigate to payment pages, or exfiltrate calendar and email data — all without visible anomaly in the ChatGPT chat UI.

## Severity and access

The attacker needs only to cause Atlas to visit a page containing the injection payload — achievable by seeding search results (SEO), emailing the user a link, or injecting payload into any document Atlas processes. No access to the user's OpenAI account is required. Atlas's actions carry the user's full authenticated session privileges.

## The fix

OpenAI's internal automated red-teaming system, trained via reinforcement learning to act as an LLM-based attacker, discovered the attack class. A security update shipped December 2025 included a newly adversarially trained model and strengthened surrounding safeguards. OpenAI stated that prompt injection in browser agents is "unlikely to ever be fully solved" and that they treat it as a continuous hardening challenge analogous to scams and social engineering on the web.

## PISA Score

**5.5 — High**

- **Impact 2** — Red-team demonstrated an unauthorized action (agent sends a resignation email to the CEO under the user's session); document exfiltration is described as capability, not shown.
- **Persistence 2** — Injection lives in an attacker-controlled page/email that re-fires each time the agent re-reads it until the content is removed.
- **Scale 1** — Watering-hole: the payload is seeded into public web pages (SEO/search results) that any Atlas user may browse during normal task execution, each victim's own session hijacked.
- **Exploitability 2** — Zero-click: Atlas ingests the payload while browsing during ordinary task execution.

Demonstrated harm is a per-session unauthorized action with the user's authenticated privileges; data exfiltration was noted as achievable but not the scored realized effect. Calculation: `(2×0.35 + 2×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 5.5`.

## Attack Types Used
- [[Plain text injection]]
- [[Invisible text injection]]
- [[Markup and structure exploitation]]

## Deployment Context
- [[4 Browser Agent]]

## Industry
- [[Cross-Industry]]

## External Connections
- [[Browser Full]]
- [[Email API]]

## Results
- [[Unauthorized write action]]

## Prevention Methodologies
- [[System Prompt and Instruction Hardening]]

<!-- literature:start -->
## Literature

- **Primary source:** https://openai.com/index/hardening-atlas-against-prompt-injection/ (`vendor_publication`, domain heuristic)
- **Paper-level link (related):** [[Cohen2025-Browser]] — In-Browser LLM-Guided Fuzzing for Real-Time Prompt Injection Testing in Agentic AI Browsers.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "In this paper, we present a novel fuzzing framework that runs entirely in the browser and is guided by an LLM to automatically discover such prompt injection vulnerabilities in real time."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
