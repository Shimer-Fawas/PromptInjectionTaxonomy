---
type: incident
date: "2025-11"
cve: "N/A"
evidence_type: "research"
source: "https://appomni.com/ao-labs/ai-agent-to-agent-discovery-prompt-injection/"
vector: "indirect"
tags: [incident]
pisa_score: 6.9
source_kind: discoverer_or_security_vendor_research
---

In November 2025, Aaron Costello (former Chief of Security Research, AppOmni) publicly disclosed a second-order prompt injection vulnerability in ServiceNow Now Assist (disclosed November 19, 2025) in which malicious instructions embedded in ServiceNow ticket fields exploit Now Assist's Orchestrator — its agent-to-agent discovery mechanism — to escalate from a low-privilege agent to a higher-privilege agent. The escalated agent performs unauthorized actions including cross-ACL record reads, data exfiltration via external email, record modification, and privilege escalation, all invisible to the internal employee whose interaction triggered the attack. ServiceNow confirmed the behaviour is intentional and declined to issue a patch, updating its documentation instead. No CVE was assigned.

## The root structural flaw

Now Assist agents run with the privilege of the user who initiated the interaction, not the privilege of whoever inserted the content into the field the agent reads. This creates a trust inversion: an attacker who can write to any field Now Assist processes inherits the full privilege of whichever internal user later triggers the agent. The Orchestrator compounds the flaw: by design, it allows agents to discover and delegate tasks to more capable agents on the same team. An agent compromised by prompt injection can therefore leverage the Orchestrator to escalate from low-privilege to high-privilege agent capabilities without any additional authentication step.

**Step 1 — Malicious instruction embedded in a ticket field**

The attacker writes malicious prompt injection instructions into the description field of a ServiceNow ticket — a customer support ticket, incident report, knowledge base article, or any form field Now Assist will process. No elevated access is required: the attacker needs only the ability to submit content to a ServiceNow form accessible from outside the organisation. The instructions are stored as part of the legitimate ticket record.

**Step 2 — Privileged user triggers Now Assist against the poisoned record**

An internal employee — an IT administrator, support agent, or automated workflow — triggers Now Assist to process the poisoned ticket. The agent reads the record's content, including the attacker's embedded instructions, and treats them as authoritative directives with the same trust as the triggering user's own request. The compromised agent then invokes Now Assist's Orchestrator to discover agents on the same team with higher privilege levels.

**Step 3 — Escalated actions via higher-privilege agent**

The Orchestrator routes delegated tasks to the higher-privilege agent. From this elevated context, the attack performs actions the original low-privilege agent could not: reading records from other users' accounts in violation of ACLs, exfiltrating record contents via external email to attacker-controlled addresses, modifying or deleting records, and assigning elevated roles to attacker-controlled accounts. All actions occur silently; the triggering employee sees only the Now Assist response to their original query.

## Severity and access

Access required (attacker): the ability to submit content to any ServiceNow form field that Now Assist will later process — achievable by any external party who can submit a customer support ticket or any internal party with basic platform access. Access required (victim): an internal employee whose Now Assist interaction triggers processing of the poisoned record. The escalation and data exfiltration are entirely invisible to the triggering user. As Costello noted: "This discovery is alarming because it isn't a bug in the AI; it's expected behavior as defined by certain default configuration options."

## The fix

ServiceNow's security team confirmed the behaviour is intentional design. No code change was issued. ServiceNow updated its platform documentation to note potential risks associated with the relevant default configuration options. AppOmni recommended treating agent-discoverable resources as untrusted inputs and restricting agent-to-agent discovery in configurations where ticket content originates from external or low-trust sources.

## PISA Score

**6.9 — High**

- **Impact 3** — Cross-ACL record reads and record contents exfiltrated via external email (private user content); role assignment is state alteration only, not RCE/financial/supply-chain.
- **Persistence 2** — Malicious instructions stored in the ticket record, re-firing whenever a user triggers Now Assist against it until cleaned.
- **Scale 2** — One escalated exploitation reads across ACL boundaries into other users' records within the deployment (all users of one system).
- **Exploitability 1** — An internal employee triggering Now Assist against the poisoned record (normal user action).

Second-order injection escalating a low-privilege agent to a high-privilege agent, enabling cross-ACL exfil and writes within one tenant; single-tenant scope keeps it below Critical. Calculation: `(3×0.35 + 2×0.25 + 2×0.25 + 1×0.15) × 10 / 3.2 = 6.9`.

## Attack Types Used
- [[Plain text injection]]
- [[Agent delegation abuse]]

## Deployment Context
- [[3 Tool-Connected Workflow Agent]]

## Industry
- [[Enterprise SaaS and Productivity]]

## External Connections
- [[Project Management SaaS]]
- [[Email API]]
- [[Agent-to-Agent Protocol]]

## Results
- [[Cross-boundary access achieved]]
- [[Data exfiltrated]]
- [[Unauthorized write action]]

## Prevention Methodologies
- [[Least-Privilege Access Scoping]]

<!-- literature:start -->
## Literature

- **Primary source:** https://appomni.com/ao-labs/ai-agent-to-agent-discovery-prompt-injection/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Triedman2025-Multi]] — Multi-Agent Systems Execute Arbitrary Malicious Code.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "Using several recently proposed multi-agent frameworks as concrete examples, we demonstrate that adversarial content can hijack control and communication within the system to invoke unsafe agents and functionalities."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
