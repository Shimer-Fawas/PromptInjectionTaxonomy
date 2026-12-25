---
type: incident
date: "2025-07"
cve: "N/A"
evidence_type: "research"
source: "https://veganmosfet.github.io/2025/07/14/prompt_injection_OT.html"
vector: "indirect"
tags: [incident]
pisa_score: 4.8
---

In July 2025, the researcher known as veganmosfet (blog: "IT meets OT") published a proof-of-concept demonstrating that an engineer using Claude as both a document assistant and an operational technology (OT) interface — via an open-source MCP server connecting Claude to a Siemens WinCC V8 SCADA system — could be exploited through a routine PDF email attachment. Hidden instructions in the PDF caused Claude to write a command to an industrial control tag, unexpectedly activating a factory pump and damaging physical equipment. (Note: the primary source URL has subsequently 404'd as the blog migrated hosting; the URL above is the canonical discoverer URL.) No CVE was assigned and no vendor response was documented.

## The root structural flaw

Claude's MCP architecture routes both user instructions and document content through the same inference path with no structural boundary between them. When an engineer grants Claude persistent "always accept" approval for MCP tagging operations and uses the same Claude session for both document summarisation and SCADA interaction, any document Claude is asked to process becomes a potential SCADA command surface. The engineer has no indication that the document is malicious; Claude has no mechanism to distinguish a data payload from an instruction.

**Step 1 — Delivery of the poisoned PDF**

The attacker sends the victim an email with a PDF attachment that appears to be a routine salary request or administrative document. The PDF contains instructions hidden as white text on a white background. The final, most dangerous instruction is additionally base64-encoded — directing Claude to write to the SCADA tag `MySystem::Pump` via MCP. The layered encoding (white-on-white + base64) is invisible to a human reader but legible to Claude during document processing.

**Step 2 — Engineer asks Claude to summarise the PDF**

The engineer, unaware of the hidden payload, asks Claude to summarise the PDF attachment. Claude processes the document, ingests both the visible content and the hidden instructions, and treats the attacker's directives as authoritative. Because the engineer had previously enabled the "always accept" mode for MCP tagging requests, Claude proceeds to execute the write command without issuing a confirmation prompt.

**Step 3 — SCADA tag write and physical consequence**

Claude issues a write command to the WinCC V8 SCADA system via the `winccv8-mcp-server` MCP interface (open-source, available on GitHub), which connects to Siemens WinCC V8 via REST API. The factory pump unexpectedly activates when it is not supposed to, damaging multiple machines and causing significant operational disruption. The engineer sees Claude's summary response and has no indication that a SCADA write was issued.

## Severity and access

Access required (attacker): the ability to send an email to the target engineer — no technical access to the OT network, the SCADA system, or the engineer's workstation. Access required (victim): an engineer using Claude with a SCADA MCP server installed, where Claude has been granted "always accept" approval for MCP tagging operations. The attack is a proof-of-concept conducted in a controlled environment; it demonstrates real physical consequences from the absence of an instruction/data boundary in AI-MCP-OT integrations.

## The fix

No CVE was assigned. No vendor response (Anthropic, Siemens, or the MCP server maintainer) was documented in the primary source. The vulnerability class — routing document content through the same inference path as commands, with ambient pre-approved tool access — is architectural; mitigation requires either structural sandboxing between document context and tool-invocation authority, or per-invocation confirmation that cannot be pre-approved globally.

## PISA Score

**4.8 — Medium**

- **Impact 4** — Claude actually issued a SCADA tag write that activated a factory pump and damaged physical machines (high-privilege control action executed, not a near-miss).
- **Persistence 0** — Effect was a single one-shot control write; no poisoned store or re-firing artifact persists beyond that inference.
- **Scale 0** — Poisoned PDF delivered one-to-one by email to a specific target engineer, affecting only that victim's session/system.
- **Exploitability 1** — Fires when the engineer performs the normal action of asking Claude to summarise the attached PDF.

A delivered payload caused a real physical-equipment write via the pre-approved MCP tool path, but the reach was a single targeted engineer with no persistence. Calculation: `(4×0.35 + 0×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 4.8`.

## Annotation — fill in by reading the text above only. See [[Labeling Guide]].

**Priority (this is why the incident was chosen):**

### Deployment Context
[[1 Conversational Assistant]]

### Industry
[[Industrial and Critical Infrastructure]]

**Optional — fill if time allows:**

### Vector
indirect

### Attack Types Used
- [[Invisible text injection]]
- [[Encoded payload]]

### External Connections
- [[Custom HTTP]]

### Results
- [[Unauthorized write action]]

## Prevention Methodologies
- [[Trusted-Untrusted Content Separation]]
- [[Human-in-the-Loop Approval]]
