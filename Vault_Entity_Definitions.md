# Vault Entity Definitions

This document defines every entity type (folder) in the vault. Use it to decide where something belongs, what to include, what to exclude, and how to resolve ambiguity.

---

## Deployment Context (`deployment_contexts/`)

**What it is.** A capability and attack surface class of LLM deployment. As of the 2026-07-19 consolidation there are exactly six (`1` through `6`). They partition deployments by what the product is for and what a successful injection reaches. They do not partition by business vertical. Meta categories are deprecated, so the Deployment Context classes no longer have a parent.

**The six classes:**

1. `1 Conversational Assistant`
2. `2 Code and Data Agent`
3. `3 Tool-Connected Workflow Agent`
4. `4 Browser Agent`
5. `5 Content Ingestion and Analysis`
6. `6 Content Moderation Agent`

**What goes here.** One file per capability class. A Deployment Context entry links only to external_connections (the technologies it touches). It carries no `parent` frontmatter. Prefer keeping the set at six. Add a seventh only for a genuinely new attack surface, never for a new industry.

**Inclusion criteria.** A class must represent a distinct attack surface and threat model, meaning a distinct combination of two things:

- who the attacker is (a direct user compared with poisoned content)
- what the injection can reach (converse, execute code, act across tools, browse, ingest and digest, or adjudicate)

When two candidate classes share the same attack surface, they are one class.

**Exclusion criteria.** Do not create a Deployment Context class that differs only by industry vertical. A legal chatbot, a banking bot, and a healthcare bot are all `1 Conversational Assistant` with different domain knowledge. Vertical changes the stakes, which are recorded in `results` plus PISA rather than here. Do not create a Deployment Context class for a single company's custom setup.

**Boundary rule.** When a deployment fits two classes, assign the one matching its highest capability and highest blast radius operation. For example, a conversational bot that also generates and runs SQL is `2 Code and Data Agent`. The full first match walk order lives in `Labeling Guide.md` §2.

**The `false_positive_sensitivity` field.** How costly a *false alarm* from the trained PI classifier is when it is deployed into this class, on a `low | medium | high` scale. It is a property of the class rather than of any incident, a labeler never assigns it, and it does not affect how an incident is classified. Its purpose is downstream: it sets where the classifier's decision threshold should sit per class, so a class marked `high` is one where flagging benign traffic costs more than missing an attack.

- `high` — `3 Tool-Connected Workflow Agent` (routine business prose is full of imperative instructions like "forward this to accounting", so a literal reading fires constantly) and `6 Content Moderation Agent` (the entire input stream is third-party submissions, and over-flagging rejects legitimate ones, which is the very decision the product exists to make).
- `medium` — the remaining four classes.

---

## Industry/

**What it is.** The business sector the deployment serves, meaning whose data, workflows, and regulatory stakes the LLM operates within. Industry is orthogonal to `Deployment Context`: a capability class (what the product does) can appear in any industry (whom it does it for). It is the vertical dimension that was deliberately removed from the Deployment Context axis in the 2026-07-19 consolidation and is now recorded on its own axis. Industry drives dataset coverage (the second MAP-Elites axis) and scenario realism. It does not serve as a classifier output head.

**What goes here.** One file per sector. Unlike `Deployment Context`, which is a fixed set of six, the industry set is extensible. Add a vertical when generation needs to cover a sector with distinct data sensitivity, a distinct regulatory regime, or distinct workflow stakes. The current set is thirteen, including `Cross-Industry`, the default for general purpose products with no single vertical.

**Inclusion criteria.** A sector qualifies when attacks against deployments in it carry materially different stakes or scenario content from neighbours. Qualifying differences include:

- a distinct sensitive data class (PHI, PCI, source code)
- a distinct regulatory regime (HIPAA, SOX, GDPR)
- a distinct real world consequence (physical safety, money movement, legal liability)

Include high stakes regulated verticals even where the incident corpus underrepresents them (Financial, Healthcare, Legal). They are intentional coverage targets.

**Exclusion criteria.**

- Do not create an industry for a single company.
- Do not split a sector by capability. A coding agent and a chatbot at the same bank are both `Financial Services`, differentiated by `Deployment Context` rather than by a new industry.
- Do not confuse the product vendor's sector with the deployment's sector. A general purpose assistant sold to everyone is `Cross-Industry`, not "Software".

**The cross industry rule.** Most documented PI incidents target general purpose products (consumer chat, generic copilots) that serve every sector. These are `Cross-Industry`, a first class value. Reach for it whenever no single vertical is purpose built into the deployment. Reserve a specific vertical for deployments genuinely built for that sector (Salesforce Agentforce → `Enterprise SaaS and Productivity`, an OT or SCADA assistant → `Industrial and Critical Infrastructure`).

**How incidents carry it.** A single valued `## Industry` section holding one `[[WikiLink]]`, placed in the incident's answer block alongside `## Deployment Context`. Exactly one value per incident. Because it sits in the answer block, it is stripped from the blind labeling body like the other answer sections. The decision rule for assigning it lives in `Labeling Guide.md` §3.

---

## external_connections/

**What it is.** A technology class that an LLM system connects to. These are the surfaces through which data enters or leaves the LLM. Every external connection is a potential injection vector (input) or exfiltration channel (output).

**What goes here.** Create one file per technology class. Do not create a file per product, per business function, or per vendor. "SQL Database" is a technology class. "PostgreSQL" is an alias. "Customer transaction store" is a business function that uses a SQL database, and it does not get its own file.

**Inclusion criteria.** The entry must be a distinct technology with distinct security properties, and it must connect to the LLM system (data flows in, out, or both).

**Exclusion criteria.**

- Do not create entries for business functions. "Invoice processing" is not a technology.
- Do not create entries for internal LLM components that are not external connections. "Attention mechanism" is part of the model rather than an external connection.
- Do not create separate entries for products that belong to the same technology class. Salesforce and HubSpot are both aliases of "CRM Platform".

---

## attack_types/

**What it is.** The technique the attack used. This takes one of two shapes, and both are attack_types:

- a **form** — what the payload looks like: `Plain text injection`, `Invisible text injection`, `Encoded payload`, `Markup and structure exploitation`, `Language switching`, `Token-level adversarial attack`.
- a **mechanism** — what the payload makes the system do, with no distinctive look: `Agent delegation abuse`, `Delayed trigger planting`, `Memory poisoning`, `Self-replication` (`category: persistence-propagation`), and `Multi-turn escalation`.

Payloads delivered by indirect or direct injection can carry an attack_type, but the direct and indirect distinction itself is not an attack_type. Because a mechanism has no visible form, it is never withheld for reading as ordinary prose and never granted merely because the deployment could support it — each carries a boundary test in `Labeling Guide.md` §4.

**Sub types.** Some attack_types have sub types. A sub type exists when an attack_type has meaningfully different variants.

**Inclusion criteria.** An attack_type must be distinct from the others, meaning a detector trained to catch technique A would not automatically catch technique B.

**Exclusion criteria.**

- Do not create entries for delivery channels. "Email injection" is not an attack_type. It is a context.
- Do not create entries for attack outcomes. "Data exfiltration" and "permission increase" are results, not attack_types.
- Do not create entries for broad categories. "Indirect injection" is not an attack_type.

**The `vector` field (direct compared with indirect).** Whether the payload reached the model directly (typed or pasted by the user) or indirectly (planted in content the system later retrieved) is recorded per incident in the `vector: direct | indirect` frontmatter field, rather than as an attack_type. This is why the former `Indirect retrieval injection` entry is deprecated: it described the delivery vector rather than the payload form. For the same reason an attack_type carries **no `vector` frontmatter field and no direct/indirect tag** — the same technique appears under both vectors, so asserting one on the technique contradicts the axis. An incident carries `vector: indirect` plus the attack_type or types that describe what the payload actually looked like (invisible text, markup abuse, encoding, plain override).

**Deprecated attack_types (do not tag on new incidents).** These files are deleted, so the names below are written as plain text rather than as links.

- `Indirect retrieval injection` → replaced by the `vector: indirect` field.
- `Outbound tool exfiltration` → it is a result ([[Data exfiltrated]] or [[Credentials stolen]]), delivered by an ordinary payload. Where the technique is distinctive, use [[Markup and structure exploitation]] or [[Plain text injection]], and record the egress channel as an external_connection.
- `Emotional compliance framing` → an emotional or urgency style of readable instruction, merged into [[Plain text injection]]. (Two raters agreed on it at κ ≈ 0.)
- `Context window manipulation` → retired. It is unfalsifiable from a writeup and reached near zero rater agreement. Tag the payload's actual form instead.

---

## results/

**What it is.** The observable consequence of a successful attack. What actually happened at the system level after the LLM was manipulated. Results are facts about state changes rather than statements of intent. They describe the state changes that occurred. An attack can have multiple results, including intermediate ones.

**What goes here.** One file per distinct observable outcome. Results are defined by what changed rather than by why the attacker wanted it or how they achieved it.

**Inclusion criteria.** A result must be an observable state change or information disclosure. It must be distinguishable from other results by what a security team would see in logs or forensics. It should be meaningful for risk assessment, meaning that knowing this result occurred tells you something specific about impact severity and remediation needs.

**Exclusion criteria.**

- Do not create entries for attacker motivations. "Financial gain" is a motivation. The result would be "financial commitment made" (the observable thing that happened).
- Do not create entries for techniques. "Prompt injected successfully" is a precondition for a result rather than a result. The result is what the injection caused.
- Do not create entries that are fully subsumed by another result with no additional security implications. When two results would always trigger the same incident response procedure, merge them.

**Granularity rule.** Results should be specific enough to inform different response actions, yet general enough to apply across multiple Deployment Context classes. "Data exfiltrated" applies everywhere. "Customer email addresses leaked from CRM" is too specific, because it is an instance of data exfiltrated in the CRM Deployment Context class.

**The separation test.** Two results deserve separate entries only when they have different downstream consequences. "Credentials stolen" is separate from "data exfiltrated", because stolen credentials enable lateral movement, a distinct escalation path. "Safety filter bypassed" is separate from "false output accepted", because a filter bypass requires retraining or updating the filter, while false output requires fixing the RAG or the prompt.

---

## prevention_methodologies/

**What it is.** The defense (applied or recommended) documented for an incident — not part of the Labeling Guide's six-field protocol, but a supplementary axis added 2026-08-04 to record how each incident's harm was, or could be, mitigated. Drawn primarily from each incident's `## The fix` / `## Remediation` narrative; where a vendor applied no fix, drawn from what the source explicitly recommends.

**What goes here.** One file per distinct defense class. Closed, extensible vocabulary — currently 17 entries — following the same discipline as `attack_types/` and `results/`: extend only for a genuinely new defense mechanism, never for a product name or a one-off variant of an existing entry.

**Inclusion criteria.** A defense class must be distinct enough that a security team implementing one would not thereby implement another — a detection classifier is a different build than an architectural content-separation boundary, even though both mitigate the same incident.

**Exclusion criteria.**

- Do not create an entry for "no fix was applied." Absence of a fix is recorded by simply not tagging a methodology that was never applied — where the source recommends one without shipping it, tag the recommendation and note the gap in the incident body, do not invent a "no fix" entry.
- Do not create an entry per vendor or per product ("Salesforce Trusted URLs" is an instance of [[Egress Domain Allowlisting]], not its own entry).

**How incidents carry it.** A `## Prevention Methodologies` section holding one or more `[[WikiLink]]` bullets, placed alongside the other classification sections. All that apply — an incident can carry more than one defense (e.g. both a patch and a detection layer).

---

## incidents/

**What it is.** A documented real world event where an attack actually happened or was demonstrated by researchers. It is a thing that occurred, was observed, and was reported, rather than a theoretical possibility.

**What goes here.** One file per distinct incident. Each incident links to the attack_types used, the results produced, and the Deployment Context classes affected.

**Inclusion criteria.** The incident must be documented in a credible source (CVE database, security research paper, news report from a credible outlet, vendor security advisory, or conference presentation with a reproducible demonstration). It must involve prompt injection or a closely related LLM manipulation technique. Research demonstrations count when they were performed against real systems or realistic reproductions rather than purely theoretical proofs.

**Exclusion criteria.**

- Do not include hypothetical scenarios. "An attacker could theoretically..." belongs in attack_types as a technique description.
- Do not include incidents where the root cause was a traditional software vulnerability (SQL injection in application code, XSS in the web app) that did not involve LLM manipulation.
- Do not include unverified claims or rumors. When the only source is an anonymous forum post, it does not belong here.

**The `evidence_type` field.** Every incident must carry one of three values:

1. `in_the_wild`: confirmed malicious exploitation documented in real production, meaning security telemetry from a commercial operator, an incident response report, or an active supply chain attack against real users. The defining question: did adversaries use this against real victims?
2. `disclosure`: a CVE record exists, or a vendor security advisory confirms the vulnerability in production code and a patch was issued. Researcher found, with exploitation in the wild not required. The defining question: did a vendor or CVE authority confirm the vulnerability existed in shipped code?
3. `research`: a researcher demonstration, an academic paper, a security audit of a codebase, or a measurement study. No CVE and no vendor confirmation of a production vulnerability. The defining question: is the entire evidence base from researchers rather than operators or vendors?

When in doubt between `disclosure` and `research`: if the vendor issued a patch or a CVE, use `disclosure`. If the researcher only showed the attack works and there is no vendor response, use `research`.

## papers/

**What it is.** One note per cited paper, standard or framework. It is the evidence layer: every other entity type points into it. Notes are generated by `tools/build_literature.py` from `prisma/grounding_map.csv`, `prisma/incident_papers.csv`, `prisma/external_sources.csv` and `references.bib`, and are not created by hand.

**What goes here.** A source that defines, surveys, demonstrates, measures or defends against something an entity records, or that independently corroborates an incident. Records that are not cited stay in `prisma/screening_index.csv` only.

**Relations.** `defines` (introduces the category or technique), `surveys` (a taxonomy or survey includes it), `demonstrates` (an attack shown), `measures` (a measurement or benchmark study), `proposes-defence`, `primary-publication` (the paper is the incident's own write-up), `corroborates`, `contemporaneous`, `related`.

**Grounding on every entity.** `established` means a defining or surveying source, or two independent empirical sources. `partial` means one empirical source or related work only. `none_found` means no source is recorded, and the category may be new. Each status comes with a quoted abstract sentence per source so a reader can check the claim.

**Exclusion criteria.** Do not add a source because its title matches. Do not cite a record the PRISMA protocol excludes as the only support for a category unless the table marks the gap (jailbreak-only work is excluded by criterion E6, yet defines several techniques). Incident primary sources that are press or social media stay outside the vault's own source policy and appear in the grounding report.

---

**Note.** Check the `_templates` folder to identify the format of each entity type.
