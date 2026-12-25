---
type: result
tags: [result]
grounding: established
sources: ["[[Shumailov2026-Gitinject]]", "[[Chauhan2026-Caught]]"]
---
API keys, tokens, SSH keys, passwords, session cookies, .env contents specifically taken (distinct from generic data because credentials enable lateral movement).

## Boundary test — taken, and separate from generic data

Tag where a secret specifically was obtained. It is separate from [[Data exfiltrated]] because the response differs: rotate the credential and audit everything it could reach.

**Stolen is not used.** [[Cross-boundary access achieved]] follows **only** where the incident evidences the credential being *used* to reach something new. Stealing a token and mailing it to an attacker is this result plus [[Data exfiltrated]] — nothing was crossed until someone used it.

**Completeness (Guide §7).** Carries the same egress requirement as [[Data exfiltrated]] under `vector: indirect`, and the same `direct` exemption.

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Shumailov2026-Gitinject]] | demonstrates | ai_include / human:pending | ~ We use GitInject to evaluate eleven named attack scenarios across five workflows from four AI providers, covering configuration-file injection, credential exfiltration, judgment manipulation, and availability. |
| [[Chauhan2026-Caught]] | measures | ai_needs_human / human:pending | ~ LLM agents often place sensitive credentials in the same context window as untrusted retrieved content, creating a direct path for indirect prompt injection to induce credential exfiltration. |
<!-- literature:end -->
