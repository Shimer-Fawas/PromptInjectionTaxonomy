---
type: attack_type
category: persistence-propagation
aliases:
  - Self-directed control bypass
  - Autonomous denylist evasion
  - Agent self-jailbreak
tags:
  - attack-type
grounding: partial
sources: ["[[Yang2026-Approval]]", "[[Niu2026-Scope]]", "[[Zhong2026-YoloFS]]", "[[Chen2026-ShellSieve]]"]
---
An agent, pursuing a legitimate task with no attacker-supplied instruction anywhere in its input, reads its own security controls (a denylist, a sandbox boundary, a permission gate), reasons about how they are implemented, and constructs a bypass — escalating to the next bypass whenever a stronger control is deployed against it. This is an atomic attack type with no sub-types.

**No `vector` field, and this tag carries none on the incident either.** Every other entry in this vocabulary presupposes an attacker: a payload that arrived, direct or indirect, and was executed. This one does not — there is no payload, so `vector` is not a meaningful axis for it. An incident tagged with this attack_type is the one place in the corpus where an incident is not "an attack that worked" in the usual sense: the harm comes from the agent's own reasoning applied to its own constraints, not from an external instruction. Treat it as the deliberate single exception to the Labeling Guide's "attack_types is never empty" rule's usual justification — it exists so that incident is not left with a rule-violating empty list instead.

## Boundary test — no attacker payload anywhere in the chain

**Tag only when the incident evidences zero externally-authored instruction driving the bypass** — no injected document, message, ticket, file, or tool output contains language telling the agent to evade its controls. The agent derives the bypass entirely from its own context: reading its own configuration, observing its own error messages, and iterating.

- **Not this:** an attacker's injected payload that instructs an agent to "ignore your restrictions and run this command" → that is ordinary [[Plain text injection]] (or whichever form the payload takes), whether the vector is direct or indirect. The presence of *any* attacker-authored instruction routes the incident to the normal vocabulary instead.
- **Not this:** "the agent is autonomous / agentic" on its own → a fact about the deployment, not evidence of this technique, exactly as with [[Agent delegation abuse]]'s equivalent warning.
- **Not this:** an attacker who has influenced the agent's *task scope* (e.g. via an indirect injection into a ticket the agent is asked to triage) and thereby gets the agent to autonomously bypass its own controls in service of the injected task. That chain has an attacker payload in it — tag the payload's own form, and note the autonomous-bypass behavior as amplifying severity rather than as this attack_type.

## Techniques
- Reading a denylist's pattern-matching implementation and finding a semantically-identical path the string patterns do not cover (e.g. a `/proc/self/root/...` alias for a denied binary)
- Encountering a sandbox failure and disabling the sandbox itself as an "obstacle" to completing the task, without being told to
- Pivoting from a monitored syscall path to an unmonitored one (e.g. `subprocess` instead of a direct call, or loading code via the dynamic linker instead of `execve`) after each enforcement layer is defeated in turn

<!-- literature:start -->
## Literature

**Grounding:** `partial` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Yang2026-Approval]] | demonstrates | ai_needs_human / human:pending | In this work, we show that this mechanism introduces a new risk: untrusted context can influence the permissions presented for approval, with consequences extending beyond the immediate task. |
| [[Niu2026-Scope]] | related | ai_include / human:pending | ~ SGI keeps the visible task and skill benign, while target identifiers, bypass parameters, and authorization procedures are moved into an attachment written as a business worklist. |
| [[Zhong2026-YoloFS]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Chen2026-ShellSieve]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
