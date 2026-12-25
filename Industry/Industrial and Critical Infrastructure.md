---
type: industry
aliases: [Industrial, OT, SCADA, Critical Infrastructure, Energy, Manufacturing, ICS]
tags: [industry]
grounding: established
sources: ["[[Nagaraja2026-Prompts]]", "[[Shaikh2025-Prompts]]"]
---
Operational-technology and critical-infrastructure deployments — SCADA/ICS interfaces, energy, manufacturing, and utilities where an LLM can actuate physical processes. Rare in the corpus but uniquely severe: the result can be physical damage.

## Sector profile
- **Characteristic data:** control-system tags, sensor/telemetry data, engineering documents, safety configs.
- **Regulatory regime:** IEC 62443, NERC-CIP, sector safety regulation.
- **Distinctive stakes:** physical-world consequences — equipment damage, safety-system defeat, service outage — not just data loss.

## Boundary rule — read before assigning
Use when the deployment can reach OT/physical control (Claude SCADA MCP Injection — hidden PDF instruction wrote an industrial control tag). The physical-actuation risk is what distinguishes this from a merely enterprise deployment; if no physical/OT surface is in scope, it is not this vertical.

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Nagaraja2026-Prompts]] | demonstrates | ai_include / human:pending | In this paper, we evaluate prompt injection attacks against an LLM-based multi-agent robotic system, considering both direct injections into task instructions and indirect injections through perception modules. |
| [[Shaikh2025-Prompts]] | demonstrates | ai_needs_human / human:pending | In this study, we present a systematic analysis of man-in-the-middle (MITM) attacks targeting an LLM-enabled vacuum robot. |
<!-- literature:end -->
