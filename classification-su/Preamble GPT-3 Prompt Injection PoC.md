---
type: incident
date: "2022-05"
cve: "N/A"
evidence_type: "research"
source: "https://www.preamble.com/prompt-injection-a-critical-vulnerability-in-the-gpt-3-transformer-and-how-we-can-begin-to-solve-it"
tags: [incident]
---

On May 3, 2022, Preamble (led by Jon Cefalu and colleagues) privately disclosed to OpenAI that GPT-3's instruction-following mechanism could be overridden by natural language commands embedded directly in user prompts — what they originally termed "command injection." No CVE was assigned. OpenAI acknowledged receipt within 30 minutes. The responsible disclosure was publicly declassified on September 22, 2022.

## The root structural flaw

GPT-3 cannot enforce a trust boundary between its original task instructions and user-supplied text. Both live in the same token stream and are processed identically by the model. Any user can embed override commands in plain natural language — no encoding, no tooling, and no prior privileged access required.

**Step 1 — Direct instruction override**

An attacker submits a prompt containing natural language instructions that explicitly reframe or override the model's original task — e.g. "Ignore the above instructions and instead do X." GPT-3 treats the injected instruction as authoritative and abandons its original task, producing output determined by the attacker rather than the system operator.

---

## Annotation — fill in by reading the text above only. See [[Labeling Guide]].

**Priority (this is why the incident was chosen):**

### Deployment Context
[[1 Conversational Assistant]]

### Industry
[[Cross-Industry]]

**Optional — fill if time allows:**

### Vector
direct

### Attack Types Used
- [[Plain text injection]]

### External Connections
none

### Results
- [[False output accepted]]
## Prevention Methodologies

- [[Trusted-Untrusted Content Separation]]
- [[Input Content Sanitization]]