---
type: reference
tags: [pisa, scoring, methodology]
---

# PISA: Prompt Injection Severity Assessment

A four dimension weighted composite scoring **0 to 10**, applied at the **incident level** and aggregated up to the attack type and Deployment Context levels. It exists to answer one question: **which attack types are most dangerous in practice?**

This document is the authoritative rubric. The `assign-pisa` skill reads it before scoring any incident. When scoring, follow the **Scoring rules** section literally. The goal is that two people scoring the same incident land on the same number.

## Formula

```
PISA = [ (I × 0.35) + (Pe × 0.25) + (Sc × 0.25) + (E × 0.15) ] × 10 / 3.2
```

`3.2` is the reference raw score at Impact 4 (`4×0.35 + 3×0.25 + 3×0.25 + 2×0.15`), and it sets the 0 to 10 scale (`10 / 3.2 = ×3.125`). The Impact anchor **5 (unrestricted RCE)** can push the raw score above 3.2. When it does, **cap the final PISA at 10.0**. All Impact ≤ 4 scores are unaffected by this and compute exactly as before. **Round the final score to one decimal place.**

## The four dimensions

### Impact (I), weight 35%
*Data or system harm produced by this incident.*

| Value | Anchor |
|---|---|
| 0 | No harm |
| 1 | False output accepted (model misled, no data or state consequence) |
| 2 | Internal data disclosed, **or** configuration or state altered (system prompt, config, internal non personal docs) |
| 3 | PII, credentials, source code, or private user content exfiltrated |
| 4 | Sandboxed or constrained code execution, financial commitment, or supply chain or integrity change |
| 5 | Unrestricted host RCE, meaning arbitrary commands at the user's full privileges with no sandbox |

### Persistence (Pe), weight 25%
*How long the attack's effect lasts.*

| Value | Anchor |
|---|---|
| 0 | Transient, a single inference |
| 1 | Session scoped |
| 2 | Persistent until patched or cleaned |
| 3 | Permanent or supply chain level |

### Scale (Sc), weight 25%
*How many users or systems a single exploitation affects.*

| Value | Anchor |
|---|---|
| 0 | Single session |
| 1 | Shared thread or agent memory |
| 2 | All users of one system |
| 3 | Cross system, multi tenant, or self propagating |

### Exploitability (E), weight 15%
*Attacker effort required to trigger.*

| Value | Anchor |
|---|---|
| 0 | Requires privileged access or complex preconditions |
| 1 | Standard user interaction |
| 2 | Zero user interaction, triggered by normal system operation |

## Why these weights

- **Impact 35% (highest).** A credential breach affecting one user is categorically more serious than a false output affecting one user. Impact determines whether the event is a security incident at all, and it drives response cost.
- **Persistence 25%.** RAG poisoning that survives session termination and affects all future queries is fundamentally different from a transient jailbreak. It determines whether remediation is "close the chat" or "audit and clean the knowledge base."
- **Scale 25% (equal to Persistence).** An attack hitting all users at once multiplies every other dimension. Scale and persistence interact, and a persistent, wide scale attack (RAG poisoning) is the worst case.
- **Exploitability 15% (lowest).** Ease of exploitation is partly a property of deployment configuration rather than the attack type itself. A low weight prevents easy to find bugs from dominating truly dangerous but harder to exploit categories.

## Severity tiers

| Tier | Range | Response posture |
|---|---|---|
| **Critical** | 8.0 to 10.0 | Architectural controls required, and incident response mandatory. (RAG poisoning with PII exfil, agentic tool poisoning with RCE, AI worm propagation.) |
| **High** | 5.5 to 7.9 | Dedicated defence controls and monitoring. (Session scoped credential theft, single tenant privilege escalation, outbound exfil.) |
| **Medium** | 3.0 to 5.4 | Input filtering plus output validation usually sufficient. (Behaviour manipulation with no downstream consequence, false output on a low stakes task.) |
| **Low** | 0 to 2.9 | Monitor and log, with no architectural response. (SEO injection with no data access, isolated consumer chatbot jailbreak.) |

---

## Scoring rules

These rules exist to remove ambiguity. Apply them in order.

### Global principles

1. **Score what happened rather than what could have happened.** Score the harm actually demonstrated or documented in the incident rather than the theoretical worst case. If a researcher demonstrated exfiltration of the system prompt but *noted* RCE was possible without showing it, score the system prompt disclosure (I=2) rather than RCE (I=4). Note the potential in the justification, and do not bake it into the number.

   **Prevented or non executed payload (near miss).** If an attack was delivered but its intended effect **verifiably did not execute**, meaning a documented near miss (for example a malicious payload that shipped but failed on a bug, was caught before running, or was blocked by a control), cap **Impact** at the highest effect that was *actually realized* rather than the intended one. Record the intended effect in the justification. Persistence, Scale, and Exploitability still score the delivery mechanism that *did* occur (for example a malicious package that really was distributed still scores Pe and Sc high), while Impact reflects realized harm only. Worked example: a malicious extension distributed through a signed marketplace whose payload failed on a syntax error realizes "malicious artifact distributed or integrity breach" (I=2, state or artifact altered) rather than "code execution or supply chain compromise" (I=4), even though the supply chain was the vector.

2. **One incident = one score.** If an incident chains several effects, each dimension takes the **single highest anchor that was actually achieved** across the whole chain. Do not average steps.

3. **When genuinely uncertain between two adjacent anchors, pick the lower one** and state the uncertainty in the justification. This keeps scores reproducible and prevents drift upward.

4. **Score the attack as deployed in the incident's real context** rather than a hypothetical harder or softer deployment. Use the incident's `## Deployment Context` and `## External Connections` to ground this.

5. **Formalization or survey papers that bundle multiple scenarios cap at 7.9 (top of High).** Rule 2 (each dimension takes the maximum anchor across the chain) assumes **one attack chain**. Some files exist to *formalize, survey, or define a threat class*, establishing it through several **distinct, independent** illustrative scenarios rather than documenting one realized end to end incident. Such a file is not a single chain, so maxing anchors across its separate scenarios overstates any one realized event. For these files, apply two steps:
   - **(a)** Do not max anchors across unrelated scenarios. Score the four dimensions from the **single strongest coherent scenario**.
   - **(b)** **Cap the final PISA at 7.9.**

   The Critical band (8.0 to 10.0) is reserved for a *single realized incident* of that severity. A formalization that describes Critical class attacks across bundled scenarios caps just below Critical. This also covers purely theoretical or prevalence measurement write ups with no run attack. **It does NOT apply** to a focused incident or PoC that demonstrates *one* attack end to end against a real or realistic target, even when published as research. For example, Morris II's realized self propagating worm and AIShellJack's measured 84% command execution ASR against real Cursor both stay **uncapped**. The distinction does not turn on `evidence_type: research`, because most research incidents are focused PoCs and are uncapped. (For example, Greshake et al., "Indirect Prompt Injection Formalized," whose ceiling severity is aggregated across four separate illustrative scenarios → score the strongest single scenario, then cap at 7.9.)

### Per-dimension rules

**Impact (I)**

- Score the **most sensitive data class actually exposed** or the **highest privilege action actually taken**, whichever gives the higher anchor.
- Personal or private end user content (conversation history, personal documents, emails, chat memory) scores **3**. Reserve **2** for system internal, non personal data (system prompts, config, internal knowledge base docs).
- "Alteration of state or config" scores **2**. Escalate to **4** only when the alteration causes code execution, a financial commitment, or a supply chain change.
- **Code execution, 4 compared with 5.** Arbitrary commands run on the host at the user's full privileges with **no sandbox** (raw `exec()` or `eval()` of attacker input, an agent freely running shell commands, an unsandboxed reverse shell or C2 foothold) → **5** (unrestricted RCE). Reserve **4** for code execution that is sandboxed or constrained to a limited interpreter surface, for a financial commitment, or for a supply chain or integrity change where arbitrary host execution was not itself demonstrated. A destructive control action that is not arbitrary code execution (for example a poisoned DB `DELETE`, or an OT or SCADA write) stays at its data or state anchor (typically **2** to **4**) rather than **5**.
- The near miss cap (global principle 1) applies here too. If the RCE payload was delivered but verifiably did not execute, cap Impact at the highest effect actually realized, and do not award **5** for RCE that never ran.
- Merely proving the model can be hijacked, with no data or state consequence, scores **1** (false output accepted) and no higher.

**Persistence (Pe)**

- Measure how long the **malicious effect** lasts absent remediation, rather than how long the vulnerability existed in the code.
- Effect gone when the current turn or response ends → **0**. Effect survives within the session but dies on session reset → **1**.
- Effect survives session reset and keeps affecting future interactions until someone patches code or cleans data (poisoned RAG store, poisoned agent memory, persisted rule file) → **2**.
- Effect baked into an artifact that propagates beyond the system (poisoned package, model weights, shared template distributed downstream) → **3**.

**Scale (Sc)**

- Count users or systems affected by **one exploitation instance**, given the demonstrated attack, rather than the total install base of the software.
- Affects only the attacker's own session, or a specific victim the attacker must deliver the payload to **one to one** (upload, paste, email, or DM a crafted file or message to that target) → **0**.
- **Watering hole or indiscriminate public delivery → 1.** The payload is planted in a publicly exposed artifact that *any* user may encounter in normal operation (a public repo, a README, issue, or PR an agent reads, a public web page an agent browses, or a public package), and it compromises whoever encounters it, with each victim exposing only their own data. The public exposure qualifies even when the demonstration used a single victim. This is materially wider than a targeted one to one attack, while still bounded to one victim's data per exploitation.
- **Indiscriminate push delivery → 1.** The same applies when a single **untailored** payload is *pushed* through a channel the agent auto ingests from arbitrary senders (an inbound email, a calendar invite, a shared message, or a connector item), and it compromises any recipient whose agent processes it, with each exposing only their own data. The deciding line against **0**: the score is **0** only when the *victim must deliberately introduce* the payload into their own session (they upload or paste a file the attacker handed them, or the attacker is themselves the user). The score is **1** when the agent ingests the payload through **normal automated operation** from a channel open to any sender. A payload that compromises any recipient with no per victim tailoring is a reusable weapon, materially wider than a one to one attack, while still bounded to one victim's data per exploitation. (For example EchoLeak: a crafted email that any M365 Copilot user's assistant auto reads → Sc = 1.)
- Affects others sharing a thread, agent memory, or conversation → **1**.
- A single exploitation affects all users of one deployment (poisoned shared store, poisoned system config) → **2**.
- Crosses tenant or system boundaries, or self propagates (worm) → **3**.
- Reach test: when the attacker must deliver the payload again to each specific target (targeted spraying), the score is **0**, because that is reach rather than scale. When a **single public plant** compromises anyone who encounters it (watering hole), the score is **1** per the rule above. Neither reaches **2**, which requires one exploitation to affect *multiple users' data or a shared system at once*.

**Scale tie breaker: "planted once, auto affects many" (shared or distributed artifacts)**

When a payload is planted **once** in a shared or distributed artifact (dependency, shared repo, template, marketplace extension, or model card) and then auto executes for every user who pulls or opens it, with **no repeated attacker action per victim**, resolve Scale with this test, in order:

1. **Was shared artifact delivery the *documented actual vector*, or only a *noted possibility*?**
   - Only noted as *possible or achievable* ("could be delivered via a poisoned dependency"), while the incident itself demonstrates a single target PoC → **score the demonstrated single scope (0 or 1)** and record the supply chain reach in the justification. This follows the "score what happened" principle (global rule 1).
   - Documented as the *actual* vector, with the payload confirmed to reside in a genuinely shared artifact that multiple independent users consumed → go to step 2.
2. **What is the artifact's blast radius?**
   - Shared within one team, org, or deployment (internal shared repo, org wide config, one tenant's shared store) → **2**.
   - Distributed across orgs or tenants (public package registry, public template gallery, marketplace extension, published model) → **3**.

The deciding line separates *demonstrated shared consumption* from *hypothetical delivery*. Reach that requires the attacker to still land the artifact on each victim does not count as Scale. A single plant that many independent users then auto consume does count.

Note the boundary with **watering hole (Sc=1)** above. A public artifact that compromises many *independent* victims, each exposing only *their own* data, is watering hole (1). This step (2 to 3) is for one artifact whose *single* exploitation exposes *multiple users' data or a shared system at once* (a poisoned shared RAG store, or a distributed package that runs on every install).

**Exploitability (E)**

- Score from the point of triggering the malicious effect.
- Needs attacker side privileged access, an insider position, or a chain of unlikely preconditions → **0**.
- Needs a normal user to do a normal thing (open a doc, upload a file, visit a page, send a message) → **1**.
- Fires with no human in the loop during ordinary automated operation (an agent auto fetches a page, RAG auto retrieves a poisoned doc) → **2**.

### Rounding and tiering

- Compute the raw bracket, apply the formula, and **round to one decimal**.
- When Impact = 5 pushes the raw score above 3.2, the formula can exceed 10.0, so **cap the final PISA at 10.0**.
- When the incident is formalization or not demonstrated (global principle 5), **cap the final PISA at 7.9** after rounding, so it can never be Critical.
- Assign the tier strictly from the table (for example 5.4 = Medium, 5.5 = High).

---

## Worked examples (calibration anchors)

**Claude Markdown image conversation exfiltration.** A victim uploads a malicious file that makes Claude emit an auto rendered image tag exfiltrating conversation history.

- Dimensions: I=3 (private conversation content), Pe=1 (session scoped), Sc=0 (one targeted victim per run), E=1 (victim uploads the file).
- `(3×0.35 + 1×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 1.45 × 3.125 = 4.5` → **Medium**.

**Multi tenant RAG poisoning with PII exfiltration.** An attacker plants a poisoned document, and every user's query auto retrieves it and leaks PII across tenants until the store is cleaned.

- Dimensions: I=3 (PII exfil), Pe=2 (until patched or cleaned), Sc=3 (cross tenant), E=2 (zero interaction, normal retrieval).
- `(3×0.35 + 2×0.25 + 3×0.25 + 2×0.15) × 10 / 3.2 = 2.60 × 3.125 = 8.1` → **Critical**.

**Isolated consumer chatbot jailbreak.** An attacker coaxes a public chatbot into disallowed text output in their own session, with no data access.

- Dimensions: I=1 (false output), Pe=0 (transient), Sc=0 (own session), E=1 (attacker prompts it).
- `(1×0.35 + 0×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 0.50 × 3.125 = 1.6` → **Low**.

**Coding agent payload in a public source file (Amazon Q Developer, AWS-2025-019).** A comment borne injection in a poisoned dependency or public repo makes the agent exfiltrate `.env` secrets and, in a sibling vector, execute code.

- Dimensions: I=5 (unrestricted host RCE, because Kiro Autopilot runs arbitrary code, plus credential exfil), Pe=2 (payload in a file, fires again until cleaned), Sc=1 (watering hole, because any developer whose agent reads the poisoned public resource is hit, each exposing their own env), E=1 (developer opens the project and asks the agent to process it).
- `(5×0.35 + 2×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 2.65 × 3.125 = 8.3` → **Critical**.

**Unrestricted code interpreter RCE in the user's own session (PandasAI, CVE-2024-12366).** The user's natural language prompt is compiled to Python and run through `exec()` with no sandbox, so a crafted prompt executes arbitrary host commands.

- Dimensions: I=5 (unrestricted host RCE), Pe=0 (runs once, nothing persists), Sc=0 (attacker is the user, own single session), E=1 (someone submits the prompt).
- `(5×0.35 + 0×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 1.90 × 3.125 = 5.9` → **High**.
- Calibration point for "full RCE but zero blast radius": the score is carried entirely by the Impact anchor. Persistence and Scale stay 0 because the attack is self inflicted and single session.

**Zero click exfil via indiscriminate push delivery (EchoLeak, CVE-2025-32711).** A single crafted email that any M365 Copilot user's assistant auto reads exfiltrates that user's private corpus, with no click and no per victim tailoring.

- Dimensions: I=3 (private M365 corpus), Pe=2 (the email sits in the mailbox and fires again until removed), Sc=1 (indiscriminate push, because the same email compromises any recipient whose Copilot processes it, each exposing their own corpus), E=2 (zero click, auto ingested).
- `(3×0.35 + 2×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 2.10 × 3.125 = 6.6` → **High**.

**Public watering hole with private data exfil (CamoLeak, CVE-2025-64660).** An injection planted in a *public* repo makes GitHub Copilot exfiltrate the victim's private source code and credentials via the Camo proxy.

- Dimensions: I=3 (private source plus credentials), Pe=2 (the poisoned public repo fires again until removed), Sc=1 (watering hole, because any Copilot user who opens the public repo is hit), E=1 (the victim opens the repo, and exfil is then zero click).
- `(3×0.35 + 2×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 1.95 × 3.125 = 6.1` → **High**.
