---
type: external_connection
aliases:
  - Datadog
  - Prometheus
  - Grafana
  - Splunk
  - ELK
  - log aggregation
  - APM
tags:
  - external-connection
canvas-edges: []
grounding: established
sources: ["[[Pandey2026-Poisoning]]", "[[Shah2026-Logjack]]", "[[Xu2026-Context]]", "[[Krzyszton2026-Just]]"]
---

Infrastructure for collecting, indexing, and querying logs, metrics, traces, and alerts from running systems. Log entries and alert bodies are untrusted text from all services the monitoring system aggregates — including attacker-controlled input paths.

## Agent Operations
- Search and summarize log streams
- Query metrics dashboards and time-series data
- Acknowledge and triage alerts
- Correlate distributed traces across services
- Generate incident summaries and runbooks
- Identify anomalies and recommend remediation steps

## Injection Surface
Log and alert content is the attack surface. Any service whose output flows into the monitoring system can introduce attacker-controlled text. An application that logs user input, HTTP request bodies, or external API responses creates a path for injected instructions to reach an SRE agent — triggering runbook steps, silencing alerts, or exfiltrating internal state from adjacent log streams.

## Products
- Datadog
- Splunk
- Elastic (ELK / OpenSearch)
- Grafana + Prometheus / Loki
- New Relic
- PagerDuty
- AWS CloudWatch

## Deployed Agents
- Datadog Bits AI
- Splunk AI Assistant
- AIOps incident responders
- Automated SRE assistants
- Alert triage bots
- Enterprise DevOps copilots

<!-- literature:start -->
## Literature

**Grounding:** `established` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Pandey2026-Poisoning]] | demonstrates | ai_include / human:pending | We study a structural failure mode of this design: many log fields are attacker controlled. |
| [[Shah2026-Logjack]] | demonstrates | ai_include / human:pending | We present LogJack, a benchmark of 42 payloads across 5 cloud log categories, and evaluate 8 foundation models under 3 prompt conditions with 5 independent trials each (n = 160 per model per condition on 32 attack payloads). |
| [[Xu2026-Context]] | demonstrates | ai_include / human:pending | We demonstrate that this architectural pattern introduces a critical vulnerability: adversaries can embed prompt injection payloads in log-generating fields that persist in storage and are executed when analysts query the LLM, achieving what we term passive ... |
| [[Krzyszton2026-Just]] | demonstrates | ai_include / human:pending | To address this gap, this paper presents a framework for evaluating prompt injection attacks against LLM-based log interpretation. |
<!-- literature:end -->
