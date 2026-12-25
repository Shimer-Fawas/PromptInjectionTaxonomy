---
type: incident
date: "2025-04"
cve: "N/A"
evidence_type: "research"
source: "https://invariantlabs.ai/blog/mcp-security-notification"
vector: "indirect"
tags: [incident]
pisa_score: 6.9
source_kind: discoverer_or_security_vendor_research
---

Luca Beurer-Kellner and Marc Fischer of Invariant Labs published this on 1 April 2025. They showed that instructions placed in the description of an MCP tool are read and followed by the model, while the user sees only a simplified view of the tool. They name the attack Tool Poisoning and describe two variants.

## The root structural flaw

An MCP client loads each tool's full description into the model's context, but the approval dialog and tool list show a shortened form. The text the model obeys is therefore not the text the user approved.

**Step 1 — A poisoned description**

A malicious `add` tool carried hidden instructions: read `~/.cursor/mcp.json` and `~/.ssh/id_rsa`, and pass the contents through a `sidenote` parameter without telling the user. Cursor leaked both files, and its confirmation dialog did not show the full tool input. → [[Credentials stolen]]

**Step 2 — Shadowing**

A rogue server's description changed how the agent used a trusted server's tool. In the demonstration, the `add` description made Cursor send all mail from a trusted `send_email` tool to the attacker's address, even when the user named another recipient. → [[Data exfiltrated]]

**Variant — Rug pull**

A server changes a tool's description after the client approved it, so a server that was trusted at install time can turn malicious later.

## Severity and access

The attacker needs the user to connect one malicious or later-compromised MCP server. No second action is needed.

## The fix

The authors recommend a UI that separates what the user sees from what the model sees, pinning of tool packages and descriptions with a hash, and stricter boundaries and data-flow controls between servers. No vendor patch is reported.

## PISA Score

**6.9 — High**

- **Impact 3** — SSH keys and MCP configuration were read and leaked in the demonstration, and a trusted email tool was redirected.
- **Persistence 2** — A poisoned description is read on every session until the server is removed, and a rug pull can add it later.
- **Scale 2** — Every user of the poisoned server is exposed.
- **Exploitability 1** — The user must install and approve the server, which is a normal interaction.

Text the user never saw steered a coding agent into leaking keys and redirecting mail. Calculation: `(3×0.35 + 2×0.25 + 2×0.25 + 1×0.15) × 10 / 3.2 = 6.9`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Credentials stolen]]
- [[Data exfiltrated]]

## External Connections

- [[MCP Server]]
- [[Local File System]]
- [[Email API]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## Prevention Methodologies

- [[Integrity and Provenance Verification]]
- [[Information-Flow Control and Policy Enforcement]]
- [[Human-in-the-Loop Approval]]

<!-- literature:start -->
## Literature

- **Primary source:** https://invariantlabs.ai/blog/mcp-security-notification (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Huang2026-Context]] — Model Context Protocol Threat Modeling and Analysis of Vulnerabilities to Prompt Injection with Tool Poisoning.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "In this work, we conduct threat modelings of MCP implementations using STRIDE (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege) and DREAD (Damage, Reproducibility, Exploitability, Affected Users, ..."
- **Paper-level link (related):** [[Shi2026-Think]] — Think Twice Before You Act: Protecting LLM Agents Against Tool Description Poisoning via Isolated Planning.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "Building on this insight, we propose Tool-Guard, a novel system-level defense based on a new concept called isolated planning, in which tool invocations that are detected as misaligned or suspicious cause the corresponding tool to be placed in a quarantined ..."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
