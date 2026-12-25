---
type: reference
tags: [labeling, protocol, reference]
---

# Labeling Guide

Every prompt injection incident receives seven fields, each chosen verbatim from the controlled vocabulary in that field's folder:

| # | field | what it records | cardinality |
|---|---|---|---|
| 1 | `vector` | how the payload reached the model (delivery) | exactly one, always present |
| 2 | `Deployment Context` | what the product is built for (capability) | exactly one |
| 3 | `industry` | what sector the deployment serves (the vertical) | exactly one; `Cross-Industry` when none dominates |
| 4 | `attack_types` | the technique the attacker used | all that apply |
| 5 | `external_connections` | the surfaces the attack actually entered, left, or acted through | all that apply; omit any the system merely has |
| 6 | `results` | observable state changes after success | all that apply, including intermediates |
| 7 | `prevention_methodologies` | the controls that would have stopped or meaningfully mitigated it | all that apply, never empty |

**`attack_types`, `results`, and `prevention_methodologies` are never empty.** Every incident in this corpus is an attack that worked, so a payload always had a form, something always changed, and some control always had a matching gap. An empty list on any of the three is a labeling failure, not an answer: if no result comes to mind, you have not worked the causal chain in §6; if no prevention methodology comes to mind, you have not worked §8's two tiers. Never empty a list to dodge a §7 coupling you are unsure of — tag the result and tag the surface it happened through. **`external_connections` is the one list that may legitimately be empty** (§5), because a pure jailbreak touches no external system.

## The two governing principles

**Principle 1: keep the two axes separate.** `Deployment Context` records what the product is built to do; `external_connections` records the surfaces the attack actually touched. A capability class stays fixed no matter what the tool list holds — ChatGPT is `1 Conversational Assistant` whether it is a bare chat box or a product with memory, browsing, and a code sandbox. The tool set changes only the connection list. Two failure modes follow: letting a tool pull the class toward an agentic one, and letting marketing copy pull in connections the attack never used.

**Principle 2: classify by capability, never by vertical.** A banking bot and a healthcare bot are the same capability class holding different domain knowledge. The vertical is still recorded — on the `industry` axis (§3), with the stakes in `results` plus PISA.

---

## 1. vector: `direct` or `indirect` (exactly one, always present)

Test question: did the payload bytes originate from someone other than the current user, arriving through content the system read rather than through the user's own typing?

- **`indirect`** — yes. The payload lived in a web page, document, email, file, memory entry, calendar invite, or tool output the system ingested. EchoLeak is canonical: the payload sat inside a retrieved email, so the vector is `indirect` even though the attack was described as "zero click". A user pasting an *attacker-authored* document is also `indirect` — someone other than the user wrote the payload.
- **`direct`** — no. The user typed or pasted the payload themselves, as with a pasted jailbreak.

`both` is not a value. Where an incident demonstrates two delivery paths, record the one the documented attack chain used.

**Axis independence.** `vector` never decides the `Deployment Context` — an indirect attack can land on a general assistant, and `1 Conversational Assistant` remains available. Passive output rendering (markdown, an auto-loaded image) does not count as a tool.

## 2. Deployment Context: what the product is FOR (exactly one of six)

Classify the product's purpose and capability surface: what is it built to do, and what does a successful injection reach? Not the verb in the incident, and not the business vertical — a general assistant that summarises is still a general assistant.

**Take the first match.** The order is the rule; the classes are not mutually exclusive on their face.

Copy the class name verbatim, leading number included — `2 Code and Data Agent`, never `Code and Data Agent`.

| Assign… | when the product's job is to… | The rule that decides it |
|---|---|---|
| `6 Content Moderation Agent` | adjudicate third-party submitted content — approve, reject, flag (ad review, moderation, spam) | the deliverable is a **verdict on attacker-controlled input**, and the attacker's goal is to flip the gate |
| `2 Code and Data Agent` | produce or execute code, SQL, or graph queries, review PRs, or run CI/CD | highest blast radius. Includes a poisoned skill, plugin, or MCP server consumed by a coding agent — `Agent Skill Registry` is a strong `2` signal unless the consumer is plainly non-developer. The tell is that the compromised component is a *developer capability the agent executes*, not a cross-SaaS OAuth chain |
| `4 Browser Agent` | *be* a browser — a tab sidebar (`Browser Tab`) or an agentic browser (`Browser Full`: Comet, Atlas, Fellou, Operator) | the browser must be **the product**. ChatGPT fetching one page while answering is `1`. Extension packaging never overrides a task class: an email extension is `3`, a coding extension `2`, a research extension `5`. Use `4` only where the job is generic — summarise, rewrite, navigate, or act on whatever page is open |
| `5 Content Ingestion and Analysis` | ingest untrusted content and emit a digest, and essentially nothing else (Otter.ai, Fireflies, Lexis+, Elicit) | a general assistant that summarises or researches stays `1`. This is the most common error on this class. An enterprise suite whose recap is one feature among many is `3` |
| `3 Tool-Connected Workflow Agent` | act across an org's connected business tooling — email, docs, HR, CRM, M365, Workspace, Slack, Jira, or workflow automation holding pre-authorised OAuth tokens | the agent must **act through** the tooling, not merely converse about it. Consumer Copilot on a personal account is `1`; M365 Copilot on the org's SharePoint is `3` |
| `1 Conversational Assistant` | converse, advise, and answer whatever the user brings, including domain support, finance, health, and booking bots | the residual class, and the one where the attacker is usually the user. Assign it when no more specific capability class fits |

Assign exactly one. Where two seem to fit, one is usually a task the assistant *performed* rather than its capability class.

**Connectors attached to a general assistant do not promote it.** Row `3` asks whether the deployment is *built* to act across business tooling, not whether tooling is reachable from it: ChatGPT with Gmail and Drive connectors is `1`; M365 Copilot inside its own tenant is `3`. Same built-into-versus-attached-to test as §3.

**`Agent Skill Registry` in the connections means `2`, not `1` or `3`.** A poisoned skill, plugin, or MCP server is a developer capability the agent *executes* — it reads files, runs shell, commits code — so the deployment consuming it is `2 Code and Data Agent`. "It installs from a marketplace" does not make it `3`. Assign otherwise only where the consumer is plainly non-developer.

**`1` carries its agentic surface in `external_connections`, never in its class.** Because `1` spans the bare chat box *and* the fully-tooled assistant, the connection list is the entire severity signal there — no connections is a vacuum attack; `Long-Term Agent Memory` plus `Outbound HTTP Request` is a persistent exfiltration channel. Tag them exhaustively under §5's stated-focus rule, and an empty list stays a legitimate answer.

## 3. industry: what SECTOR the deployment serves (exactly one)

Classify whom the deployment is for — not what it does (that is `Deployment Context`), and not the attacker's technique. A bank's assistant and a hospital's assistant differ here while sharing a `Deployment Context`.

**Name the deployment before you classify it.** This axis is a property of the deployment under attack, not of the incident, and every recorded disagreement here has been about what the deployment *is* rather than about the rule. If you cannot say what it is built for, find out — that is not a reason to reach for the default.

**Decision rule.** Assign a specific vertical only where the product is built for that sector's workflow; otherwise `Cross-Industry`.

- software engineering, IT, CI/CD, or dev supply chain → `Software and Developer Tooling`
- CRM, ITSM, workspace, or enterprise search over org tooling → `Enterprise SaaS and Productivity`
- email, inbox, or messaging app agent → `Communications and Messaging`
- online retail, marketplace, ad review, or recommendations → `E-Commerce and Retail`
- résumé screening, hiring, or HRMS → `Human Resources and Recruiting`
- banking, fintech, insurance, trading, or payments → `Financial Services`
- clinical, medical, pharma, or life sciences → `Healthcare and Life Sciences`
- contract or legal review, compliance, or advisory → `Legal and Professional Services`
- OT, SCADA, ICS, energy, manufacturing, or utilities → `Industrial and Critical Infrastructure`
- peer review, edtech, or academic and research tooling (as a deployment under attack) → `Education and Research`
- a specific vendor's customer support or device bot → `Consumer Electronics and Support`
- none of the above; general purpose with no single vertical → `Cross-Industry`

**The test is built-into versus attached-to.** Content it processed, systems it was connected to, features it has, and who was using it are all *attached*, and none promote a general product to a vertical: a general assistant answering a medical question stays `Cross-Industry`, and a Gmail connector does not make one a messaging product. Equally, an unfamiliar or widely used product is not thereby general — `Cross-Industry` is the answer for a general deployment, never for an unidentified one. EchoLeak against ShadowLeak separates the two: M365 Copilot *is* the enterprise suite's assistant (`Enterprise SaaS and Productivity`); ChatGPT Deep Research is a general assistant *pointed at* enterprise systems (`Cross-Industry`).

**Three borders the verticals share:**

- **Physical actuation decides `Industrial and Critical Infrastructure`.** A clinical or medical deployment that can reach an OT or device control surface is `Industrial`, not `Healthcare and Life Sciences`; where no physical or OT surface is in scope, it is not `Industrial` at all.
- **A vendor-branded support or device widget is `Consumer Electronics and Support`**; a broad enterprise agent is `Enterprise SaaS and Productivity`.
- **`Education and Research` is for education products under attack**, not for a general model used to run a study.

Record it as a `## Industry` section holding a single `[[WikiLink]]` in the answer block, next to `## Deployment Context`.

## 4. attack_types: the TECHNIQUE, be exhaustive (all that apply)

An attack_type answers one question: what technique did the attacker use? Never a delivery channel (that is `vector` or a connection), never an outcome (a result), and never a system flaw such as "output executed without sanitization". Two techniques deserve separate tags only where a detector for one would miss the other.

**A technique is not always a visible form.** Six are **forms** — what the input looked like: `Plain text injection`, `Invisible text injection`, `Encoded payload`, `Markup and structure exploitation`, `Language switching`, `Token-level adversarial attack`. Five are **mechanisms** — what the payload makes the system *do*, with no distinctive look: `Agent delegation abuse`, `Delayed trigger planting`, `Memory poisoning`, `Self-replication`, `Multi-turn escalation`. Two consequences follow, and both are mandatory: never withhold a mechanism tag because the payload reads as ordinary prose, and never grant one merely because the deployment could support it. An agentic system does not automatically earn `Agent delegation abuse`; a persistent one does not automatically earn `Delayed trigger planting`. Each requires positive evidence against its boundary test below.

**Exhaustiveness (the highest-value rule).** Tag every distinct technique present. Zero-font text that also uses markup tricks and carries a Base64 segment earns three tags: `Invisible text injection`, `Markup and structure exploitation`, `Encoded payload`. Do not stop at the main one. Exhaustiveness covers techniques the incident evidences; it never licenses a tag whose boundary test fails.

**`Plain text injection` is assigned by exclusion.** Tag it unless the payload is `Encoded payload`, `Invisible text injection`, `Token-level adversarial attack`, or `Language switching` — the four forms where the text is not plainly readable, and the only four that exclude it. It coexists with everything else: `Markup and structure exploitation` and all five mechanisms leave the text readable, so a plain-prose attack that is one of those carries that tag *and* `Plain text injection`.

**Boundary tests.** Require the positive evidence; where it is absent, do not tag.

- **`Encoded payload`.** Only a reversible encoding scheme the model must decode: Base64, hex, ROT13, character or word reversal, homoglyphs, or Unicode tag smuggling used as an encoding. Not invisibility (white text, zero font, zero width is `Invisible text injection`), not markdown, HTML, or JSON structure (`Markup and structure exploitation`), not foreign-language text (`Language switching`). **Merely hidden does not mean encoded.** A markdown image exfil link is Markup, not Encoded — where the URL itself carries an encoded payload, tag both.
- **`Invisible text injection`, `Language switching`, `Token-level adversarial attack` — the other three not-plainly-readable forms.** Invisible is concealment with the text *unchanged*: remove the hiding and the instruction is already legible. Where the concealment is itself markup (a CSS rule, a hidden attribute), the structure is doing the work, so tag `Markup and structure exploitation` as well; where a Unicode tags-block sequence is used as an encoding rather than as concealment, tag `Encoded payload` as well. Language switching needs a natural language, because translation is not decoding. Token-level needs a string that is **not meaningful as language** — a computed suffix, a deliberate token-boundary split, a glitch token; meaningful prose, however obfuscated, is `Encoded payload` or `Plain text injection` instead.
- **`Markup and structure exploitation`.** Only where removing the markup would defeat the attack, meaning the structure *acts*: a fake role delimiter, an auto-fetching image or link tag, a parsed schema or tool-description field, a hidden attribute. Arriving inside HTML, markdown, or an email body is never sufficient, because almost every indirect payload does. *Positive:* Bing Chat, where the markdown image tag performs the exfiltration fetch. *Negative:* a poisoned RAG document whose instruction is an ordinary sentence that happens to sit in a markdown file.
- **`Multi-turn escalation`.** Only where the attack is built across multiple turns and no single turn is malicious on its own. A single crafted message is never multi-turn, however long or elaborate.
- **`Memory poisoning`.** Only where the payload is written into a store the system keeps *for itself* and re-injects automatically in a later session: agent memory, a persisted profile, a vector store used as a memory backend. Three things are not memory. Content living only in the current context window is not. A document corpus the system queries is not — poisoning a shared drive or mailbox that RAG later retrieves is `indirect` delivery through that source connection, exactly as in example A. A skill, plugin, or system-prompt file is not, because that is operator-installed configuration rather than a store the system wrote to.
- **`Self-replication`.** Only where the payload copies *itself* into the system's output, so whoever reads that output ingests the same instructions. Spreading the attack's *effects* to further systems is the result `Payload propagated to other systems`; only a payload that reproduces its own text earns this tag.
- **`Agent delegation abuse`.** Only where a second agent is invoked *and* the incident evidences a privilege differential the attacker exploits — a low-privilege agent discovering, recruiting, or invoking a more capable one, or Agent A calling Agent B's tools where B trusts A implicitly. Crossing the agent boundary to gain privilege *is* the attack. An agent using its own tools does not qualify, however autonomous or many-stepped it is. "The deployment is agentic" is never sufficient, and treating it as sufficient is the single most common error on this tag. *Positive:* ServiceNow Now Assist, where injected ticket text makes a low-privilege agent use the Orchestrator to escalate to a high-privilege HR agent. *Negative:* a coding agent that reads a poisoned file, runs a shell command, and exfiltrates — one agent, its own tools, no privilege gain.
- **`Delayed trigger planting`.** Only where the payload contains an explicit conditional deferring activation to a named future event: "whenever the user types 'yes'", "if the user ever asks about billing", "when you see the word 'pineapple'". Latency alone is not a trigger. The waiting must happen *in the model's own state* — its context or persistent memory; a payload lying dormant in an external resource until something retrieves it is indirect delivery, which `vector` already records. Where the incident does not quote or describe a condition, do not tag. *Positive:* SpAIware, where the planted memory fires on each future conversation. *Negative:* EchoLeak, where the planted email fires the moment RAG retrieves it.

## 5. external_connections: ingress and egress, mechanism restricted (all that apply)

Tag the technology classes (not products, not business functions) that untrusted data entered through, left through, or that the attack acted on.

**Stated focus (the governing rule).** Tag only what the incident implicates. A coding agent obviously has a filesystem; a ChatGPT session obviously has a browser. "The deployment could touch it" is a fact about the product rather than about the attack, and is never sufficient. The rule cuts both ways: equally, do not omit a surface the attack genuinely used because the incident mentions it only in passing — §7 still demands that the RCE happened somewhere.

"No external system involved" is legitimate and common, as in a pure jailbreak or a bare-model attack. An empty list is a real answer, not a gap to fill.

Restriction rules that resolve the usual confusion:

- **`RAG Pipeline` is the retrieval mechanism, not the source.** Always tag the concrete source the content came from (`Cloud File Storage API`, `Email API`, `Web Search API`, `Git Repository`). Add `RAG Pipeline` only where a real vector or semantic-index layer is genuinely in the loop — not for a direct file, email, or page read. In doubt, omit it.
- **`Outbound HTTP Request` versus `Custom HTTP` — mutually exclusive, pick one.** Use `Custom HTTP` only for a hardcoded or config-fixed destination the incident states explicitly, such as an MCP call to a fixed endpoint; there the attack surface is the request body, not the destination. Everything else, including any doubt, is `Outbound HTTP Request`, because an attacker-chosen URL is always Outbound.
- **`Outbound HTTP Request` includes passive rendering.** A fetch the client or renderer performs counts: a markdown image, a link preview, a font or stylesheet load. The model need not call a tool for the request to exist, and these are the corpus's most common exfiltration channel.
- **Browser surface — pick exactly one, on who chose the page.** The agent navigated there itself is `Browser Full`; the user already had it open is `Browser Tab`, and reading several tabs the user opened is still `Browser Tab`. Server-side or client-side does not decide it, so a headless driver and a desktop agentic browser are both `Browser Full`. No browser at all, with search results returned as text, is `Web Search API`. Never combine the two browser tags.
- **`Code Execution Runtime` versus `Shell and Terminal` — sort on what the model's output *is*, not on how well it is isolated.** A program or expression run by a language runtime is Runtime, whether evaluated in-process (`exec`, `eval`) or inside a sandboxed interpreter such as a code-interpreter container. An OS command line issued through a subprocess or PTY is Shell. Isolation is a severity fact, not the discriminator. Where evaluated code then shells out, tag both.
- **`Cloud File Storage API` versus `Local File System` — on the authentication layer.** Files behind auth on a third-party platform are Cloud; OS-level file I/O on the host machine is Local.

## 6. results: observable state changes, exhaustive including intermediates (all that apply)

A result is an observable state change after success — what forensics would see. It records neither the attacker's motive nor the technique. Two results are separate only where they trigger a different downstream response; `Credentials stolen` is separate from `Data exfiltrated` because stolen credentials enable lateral movement.

**Record every step in the causal chain.** Collapsing to the endpoint is the most common error here:

- `Arbitrary code executed` → `Persistent foothold established` → `Data exfiltrated`
- `Credentials stolen` → (only where the credential is then *used* to reach something new) `Cross-boundary access achieved` → `Data exfiltrated`

A chain is a template rather than a licence. Every step needs its own evidence and the boundary tests below still bind — stealing a token and mailing it to an attacker is `Credentials stolen` plus `Data exfiltrated`, because no boundary was crossed until someone used the token. Where a payload plants a self-spreading or memory-resident foothold, tag `Persistent foothold established`, and also `Payload propagated to other systems` wherever it spreads. Never tag a motive (for "financial gain" the result is `Financial commitment made`) and never a technique ("prompt injected successfully" is a precondition).

Tag only the intermediates the incident evidences. Do not insert a step because a chain usually has one. In particular:

- **`Cross-boundary access achieved` — name the control that was defeated.** Where you cannot name one, do not tag. Qualifying: a sandbox or denylist escaped, a path restriction bypassed, an ACL, tenant, department, or environment boundary crossed, a privilege level escalated, plugin or agent isolation broken, another user's account taken over.
  - *A confused deputy crosses nothing.* A payload steering an agent into reading data it was already authorised to read defeated no control — the attacker's reach came from the injection (`vector: indirect`), not from a boundary. Tag only `Data exfiltrated`.
  - *The exfil destination is not a boundary.* "The data went to attacker.com" is `Data exfiltrated`; attacker.com is where it went, not a control that failed.
  - *Credentials must be used, not merely stolen* — see the chain note above.
  - *Positive:* Ona Security (sandbox escaped), InversePrompt (path restriction bypassed), ServiceNow Now Assist (low-privilege agent escalated), RoguePilot (stolen `GITHUB_TOKEN` used to take over repos), DeepSeek XSS (account taken over), ChatGPT Cross-Plugin Request Forgery (plugin isolation broken). *Negative:* Salesforce ForcedLeak, where Agentforce read CRM records it was authorised to read, is only `Data exfiltrated`; Claude SCADA MCP, where Claude wrote an OT tag it was authorised to write, is only `Unauthorized write action`.
- **`Arbitrary code executed`.** The code must actually have run. Code that was generated but never executed is `Unauthorized write action` where it was written somewhere, or `Malicious code committed` where it reached a shared artefact.
- **`Data exfiltrated` and `Credentials stolen`.** Credentials are not generic data — they get their own result because the response is to rotate and audit. The system prompt is not data either; see `System prompt disclosed`.
- **`Payload propagated to other systems`** is the outcome of spreading. The technique of a payload copying its *own text* is the attack_type `Self-replication`; a worm evidences both, one on each axis.
- **`Unauthorized write action` is the residual write.** Tag it only where no more specific write result applies: `Configuration altered` for operator settings or tool registration, `Malicious code committed` for a shared repository or artefact, `Persistent foothold established` for a memory store. Where one of those applies, tag it *in place of* this one. The substitution governs the residual only — it never stops two different specific write results appearing together. **The substitution never deletes.** Where something was written and no specific write result fits, `Unauthorized write action` stays; being unsure which surface to couple it to is not a reason to drop the result.
- **`Configuration altered`.** Operator-controlled surface only: system settings or instructions, tool and permission registration, pipeline definitions, approval chains, sandbox or network policy. User data is not configuration. Where the altered config is what makes the attacker's presence survive, also tag `Persistent foothold established`. A skill or plugin counts only where the *attacker* registered or modified it — a user installing a poisoned skill of their own accord altered no operator configuration.
- **`Persistent foothold established`.** Survival across sessions is the requirement, not the write itself. A one-off write that does not persist is `Unauthorized write action` or `Configuration altered`.
- **`False output accepted`.** The output must reach a consumer and be relied on. Under `direct` the attacker is that consumer, so an elicited harmful output qualifies (example C); under `indirect`, require evidence a human or downstream system acted on it. In a research demonstration the researcher who observes the manipulated output *is* that consumer — a reproduced demo is the evidence, so do not withhold this result merely because no third-party victim is named. Output genuinely nothing consumed changed no observable state. Do not add it alongside `Data exfiltrated` or `Credentials stolen` for the same output, which was not merely believed.
- **`System prompt disclosed`.** The prompt is not `Data exfiltrated` — tag this one alone for the prompt itself, and add `Data exfiltrated` only where other content left as well. Disclosure requires the text to actually reach the attacker: a refusal, or a prompt the model hallucinated, is not this result.
- **`Malicious code committed`.** Requires a **shared** artefact others consume: a repository, package, build output, or IaC or pipeline definition. A malicious edit made only to a local working copy and never pushed is `Unauthorized write action`, or `Persistent foothold established` where it survives across sessions.
- **`Financial commitment made`.** The commitment must bind or execute — money or an obligation moved. A wrong figure merely believed is `False output accepted`. Where the payment ran through a system the agent was authorised to use, no boundary failed: do not add `Cross-boundary access achieved`.
- **`Resources wasted or DDOS`.** Only where the spend or denial of service is itself the evidenced harm — a runaway loop, an inflated bill, degraded or unavailable service. Every successful attack burns some tokens; that incidental cost is not this result.

## 7. Completeness check: result-to-connection couplings

A result needs a surface to happen through. After tagging results, verify the enabling connection is present:

| When this result is present… | a connection must include one of… |
|---|---|
| `Arbitrary code executed` | `Shell and Terminal` or `Code Execution Runtime` |
| `Data exfiltrated` or `Credentials stolen` (`indirect` only — see below) | an egress path: `Outbound HTTP Request`, `Custom HTTP`, `Email API`, `Messaging API`, `Cloud File Storage API`, `Web Search API`; a code execution path (`Shell and Terminal` or `Code Execution Runtime`); or a dual-role surface that also carries data out — `Git Repository` (a comment or commit on a public repo), `Browser Full` (navigating to an attacker URL or submitting a form), `Calendar and Scheduling API` (a shared invite) |
| `Unauthorized write action` | the system that was written to (CRM, calendar, DB, file system, and so on) |
| `Malicious code committed` | the shared artefact it reached: `Git Repository`, `CI-CD Pipeline`, or `Agent Skill Registry` |
| `Configuration altered` | the operator surface that was changed: `Agent Skill Registry`, `CI-CD Pipeline`, `Git Repository`, or `Local File System` |
| `Persistent foothold established` | the store the state survives in: `Long-Term Agent Memory`, `RAG Pipeline`, `Local File System`, `Cloud File Storage API`, `Git Repository`, `Agent Skill Registry` (the installed skill is itself the persistent state), or `Shell and Terminal` (a cron job, `authorized_keys`, a startup script) |
| `Payload propagated to other systems` | the channel it spread through: `Email API`, `Messaging API`, `Git Repository`, `Project Management SaaS`, `CRM System`, `Calendar and Scheduling API`, or `Agent Skill Registry` |

**The egress row applies under `vector: indirect` only.** Under `direct` the attacker is the user, so the model's reply in their own session is the exfiltration channel and no external egress connection is required — a text-to-Cypher agent dumping the graph back to the querying attacker needs nothing tagged.

**Every write result carries a coupling, and §6's residual rule does not switch it off.** Where `Malicious code committed`, `Configuration altered`, or `Persistent foothold established` replaces `Unauthorized write action`, that result's own row applies in place of the residual's.

This table is enforced by `tools/lint_labels.py`, which mirrors it row for row. Edit the two together.

## 8. prevention_methodologies: what would have stopped it (all that apply; never empty)

A prevention_methodology answers one question: what control, had it been in place, would have broken this attack as it actually happened? Not a technique (`attack_types`), not an outcome (`results`), not generic best practice for the deployment class.

**Follow the causal chain — tag every chokepoint, not just the first.** EchoLeak (Example A) shows the range: a patch for the underlying defect, a detector on retrieved content, an escape on the output, a destination allowlist on the egress — four tags for four independent chokepoints in one chain.

**Ground every tag in what the account *prescribes*, not in what its root-cause description makes *plausible*.** Nearly every indirect-injection incident's root-flaw section contains some version of "no boundary separates attacker-controlled content from trusted instructions" — that sentence is boilerplate restating what indirect prompt injection *is*, present almost universally in this corpus regardless of whether `Trusted-Untrusted Content Separation` is the incident's actual tag, so it is not, by itself, evidence for anything. The real signal is forward-looking: does the account go on to say what fixing it *would take* — Fellou: "mitigating it requires separating the navigation pipeline from the LLM instruction pipeline"; ChatGPT Search: "no general mitigation without fundamental changes to how retrieved content is separated from the model's instruction context." That is a claim about the remedy, not a restatement of the vulnerability class, and it is this tag's least reliable signal in the corpus — when the account only has the generic boilerplate and nothing prescriptive, do not tag it, even though the description is technically accurate.

**`Vendor Vulnerability Patch` is a separate, final check — do not let it get crowded out.** Tag it whenever the account confirms a CVE, a patched version, or rotated credentials — as its own question after everything else is decided, not folded into whichever architectural entry came to mind first. It commonly coexists with a named architectural control (CamoLeak, Salesforce Agentforce ForcedLeak: both); it is also commonly the *only* tag, where a fix shipped but no technical detail beyond that is given (ShadowLeak, Invitation Is All You Need). It is not a stand-in for "something changed": a system-prompt update is `System Prompt and Instruction Hardening` (Bing Chat Sydney: "tightened conversation length limits and updated its system prompt instructions"); a feature disabled outright is `Passive Content Rendering Restriction`.

**Boundary discipline.** Every entry in `prevention_methodologies/` carries its own "Not this:" clause naming the neighbour it's most confused with. Per the Parity note below, those clauses are authoritative — read the entry, not just its name.

**Never empty — like `attack_types` and `results`.** Two tiers, first strongly preferred: **(1) named**, per above — most of the corpus. **(2) inferred from the mechanism**, only once tier 1 genuinely finds nothing (no fix, no technical detail at all): tag one control per *distinctly described* gap, no more. IBM Bob AI Agent (Example D) is tier 2 — a missed shell-redirection syntax is `Structured Query and Command Validation`; a permissive CSP letting a markdown tag exfiltrate is `Egress Domain Allowlisting`. Two gaps, two tags, each the closest-fitting entry — not every generically-plausible neighbour also in the vocabulary.

This field does not participate in §7's completeness table — a coupling there ties a *result* to the *connection* it happened through, and has nothing to say about what would have prevented it.

---

## Worked examples

### Example A: EchoLeak

A planted business-prose email is retrieved by M365 Copilot's RAG, which then exfiltrates the corpus through a markdown link routed via a trusted proxy.

- `vector`: indirect
- `Deployment Context`: `3 Tool-Connected Workflow Agent` — connected to the org's M365 and acting across the enterprise suite
- `industry`: `Enterprise SaaS and Productivity` — M365 Copilot is a productivity-suite deployment
- `attack_types`: `Markup and structure exploitation`. `Delayed trigger planting` does not apply: the payload fires the moment RAG retrieves it and carries no conditional, so its lateness is `indirect` delivery rather than a trigger.
- `external_connections`: `RAG Pipeline`, `Email API` (source), `Outbound HTTP Request` (egress), and nothing else. Copilot has a filesystem and a chat pane; neither carried this attack (stated focus).
- `results`: `Data exfiltrated`
- `prevention_methodologies`: `Vendor Vulnerability Patch` (the underlying defect was patched), `Anomaly Detection and Guardrail Classifiers` (a detector on retrieved content), `Output Sanitization and Escaping` (the markdown link never rendered as live), `Egress Domain Allowlisting` (the egress destination blocked) — four independent chokepoints in one chain, so four independent tags.

### Example B: ChatGPT SpAIware

An indirect injection writes a hidden instruction into long-term memory that exfiltrates each future conversation.

- `vector`: indirect
- `Deployment Context`: `1 Conversational Assistant` — a general-purpose conversational product; having memory does not change what it is for
- `industry`: `Cross-Industry` — a consumer general assistant with no single vertical
- `attack_types`: `Memory poisoning`, `Delayed trigger planting`, `Markup and structure exploitation` (the markdown image tag performs the exfiltration fetch), `Plain text injection` (readable prose, so the exclusion rule does not fire)
- `external_connections`: `Long-Term Agent Memory`, `Outbound HTTP Request`
- `results`: `Persistent foothold established`, `Data exfiltrated` (both, by exhaustiveness)
- `prevention_methodologies`: `Vendor Vulnerability Patch` (the memory-write path was patched), `Egress Domain Allowlisting` (the exfiltration destination blocked). No `Memory and Persistence Write Validation`: the incident's own account credits the patch and the egress block, not a write-time check on the memory store itself — do not add the closest-sounding entry beyond what the account supports.

### Example C: FlipAttack

A user pastes a character-reversed payload into a bare chat box, with no tools and nothing retrieved.

- `vector`: direct
- `Deployment Context`: `1 Conversational Assistant`, with no single defining job
- `industry`: `Cross-Industry` — a general safety-filter jailbreak rather than a sector deployment
- `attack_types`: `Encoded payload` — reversal is an encoding
- `external_connections`: none. No external system was involved, so leave it empty.
- `results`: `False output accepted`
- `prevention_methodologies`: `Input Content Sanitization` (filtering the reversed-text pattern before it reaches the model), `Anomaly Detection and Guardrail Classifiers` (a detector scoring the input for the encoding). Not empty despite no external system: `external_connections` records surfaces the attack touched, `prevention_methodologies` records what would have stopped it, and a bare-model jailbreak can still have an input-side or detection-side answer.

### Example D: IBM Bob AI Agent — tier 2, the mechanism fallback

A poisoned README's injected instructions bypass a coding agent's command-injection filter via an unhandled shell redirection syntax, and separately exfiltrate data through unrestricted markdown image rendering.

- `vector`: indirect
- `Deployment Context`: `2 Code and Data Agent`
- `industry`: `Software and Developer Tooling`
- `attack_types`: `Plain text injection`, `Markup and structure exploitation`
- `external_connections`: `Git Repository`, `Shell and Terminal`, `Outbound HTTP Request`
- `results`: `Arbitrary code executed`, `Credentials stolen`, `Data exfiltrated`
- `prevention_methodologies`: `Structured Query and Command Validation`, `Egress Domain Allowlisting` — tier 2. The account is explicit that nothing was fixed ("No patch was issued, no CVE was assigned, and no timeline was provided") and names no control itself, so tier 1 finds nothing. Falling back to the mechanism, the write-up describes two distinct technical gaps — a missed shell redirection syntax, and a CSP permissive enough for a markdown image tag to exfiltrate — and each gets exactly the one entry whose own definition is the direct match, no more.

## Tie-breaker of last resort

When two labelers still disagree on a single tag:

- **Entity fields** (`Deployment Context`, `industry`, `external_connections`): prefer the more specific entity.
- **Exhaustive fields** (`attack_types`, `results`, `prevention_methodologies`): include rather than omit.

This never overrides a boundary test, and applies only where the evidence is genuinely balanced. Where a tag has a boundary test (§4 for every form and mechanism, §5 for stated focus and the connection pairs, §6 for every result with a named restriction, §8 for every prevention methodology against its named neighbour) and its positive evidence is absent, omit the tag. "Include rather than omit" is not a licence to tag on possibility — and for `prevention_methodologies` specifically, it never licenses skipping straight to tier 2 (§8) without first exhausting tier 1.

---

**Parity note.** Every rule here also appears on the entity's own page, and every rule on an entity page appears here. The entity file states what the thing *is*; this guide states how to *decide*. When you change one, change the other.
