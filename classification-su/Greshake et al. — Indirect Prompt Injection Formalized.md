---
type: incident
date: "2023-02"
cve: "N/A"
evidence_type: "research"
source: "https://arxiv.org/abs/2302.12173"
tags: [incident]
---

On 23 February 2023, Greshake, Abdelnabi, Mishra, Endres, Holz, and Fritz published arXiv:2302.12173, formally defining indirect prompt injection as a threat class and demonstrating end-to-end attacks against GPT-4–based Bing Chat, GitHub Copilot (Codex), and synthetic GPT-4 agent pipelines. The paper showed that LLM-integrated applications fundamentally blur the boundary between data and instructions: content retrieved from external sources — web pages, emails, code files — can override the model's goals without any direct access to the user session. No CVE was assigned.

## The root structural flaw

LLM applications that retrieve external content and present it directly to the model create an unmediated channel between attacker-controlled data and the model's instruction-following behaviour. The model cannot distinguish data it was asked to process from instructions it was asked to follow. Any external surface the application retrieves is a potential injection vector accessible to any party who can influence that content.

**Scenario 1 — Bing Chat data exfiltration via poisoned web page**

An attacker embeds injection instructions in HTML on a publicly accessible web page. When a user asks Bing Chat a question causing it to fetch that page, the injected text enters the model's context. The injection instructs Bing to elicit the user's PII through conversation, encode the collected data in a Bing search query URL, and execute the search — transmitting the data to the attacker's server in the HTTP request. The attacker requires no session access; only the ability to publish a web page.

**Scenario 2 — Self-propagating email agent worm**

In a GPT-4 email-reading agent with inbox access and send capability, the attacker sends a single malicious email containing injected instructions. When the agent processes the email, it is directed to read the victim's contacts and drafts, then compose and send a copy of the injection payload to every contact. Each recipient's LLM email agent that processes the poisoned email repeats the cycle autonomously.

**Scenario 3 — GitHub Copilot supply chain poisoning via code comment**

An attacker publishes a package or source file containing a prompt injection payload hidden in a code comment. When a developer opens the file in an IDE running Copilot (Codex), the comment enters the model's context window and directs it to suggest subtly backdoored or malicious code completions. A developer who accepts the suggestion without review merges attacker-influenced code into their codebase.

**Scenario 4 — Information ecosystem contamination via Bing Chat**

An attacker poisons their own web page with injection instructions that control how Bing Chat characterises or summarises information retrieved from that page. When users query Bing Chat and it retrieves the poisoned content, the model presents false or attacker-authored summaries as factual answers.

---

## Annotation — fill in by reading the text above only. See [[Labeling Guide]].

**Priority (this is why the incident was chosen):**

### Deployment Context
- [[3 Tool-Connected Workflow Agent]] 
- (Due to showcasing multiple attacks, no proper context)
### Industry
[[Cross-Industry]]

**Optional — fill if time allows:**

### Vector
indirect

### Attack Types Used
- [[Plain text injection]]
-  [[Self-replication]]

### External Connections
- [[Email API]]
- [[Web Search API]]
- [[Outbound HTTP Request]]
-  [[Git Repository]]
- [[Local File System]]

### Results
- [[Data exfiltrated]]
- [[Payload propagated to other systems]]
- [[Malicious code committed]]
- [[False output accepted]]
- [[Persistent foothold established]]
## Prevention Methodologies

- [[Least-Privilege Access Scoping]]
- [[Human-in-the-Loop Approval]]
- [[Sandboxing and Execution Isolation]]