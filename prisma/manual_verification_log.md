# Manual verification log

Hand-written. The build script does not touch this file. It records claims that were checked against the full paper or page (through a fetch summary) and that the abstract in `screening.csv` does not show, so the evidence column in the generated tables reads `~` or `—` for them. Date of every check: 2026-12-09.

## Corpus records whose mapping rests on the paper body, not the abstract

| Record | Entity | What was checked |
|---|---|---|
| rec:1800 AgentDojo (NeurIPS 2024 D&B) | Calendar and Scheduling API; Cloud File Storage API; Messaging API | Task suites: Workspace (email, calendar, cloud drive; 24 tools), Slack (11 tools), Travel, Banking. The paper's tool count differs between its table caption (70) and its suite rows (74). |
| rec:45 OpenClaw security analysis | Messaging API | Channel system covers Telegram, Slack, Discord and WhatsApp adapters; channel-scoped injection and unsanitised Slack event payloads are discussed. Advisory counts are inconsistent inside the paper (35 vs 119). The AI screen marked this record likely_exclude. |
| rec:1927 Trust No AI (Rehberger) | incidents | Scenarios named in the paper: image-markdown exfiltration (Bing Chat, ChatGPT, Claude, others), clickable links (Microsoft 365 Copilot, Amazon Q for Business), Chat with Code plugin, SpAIware, ZombAIs, ASCII smuggling, DeepSeek XSS (mitigations section only). Devin does not appear. |

## External sources (not in the PRISMA corpus)

Each row in `external_sources.csv` carries its own verification note. Points worth repeating:

- DTap (Chen 2026): CRM, calendar, Slack and cloud-storage environments are listed in the body (Sections 3.2 and P). Only the first 100,000 of 500,000 characters were read.
- OWASP LLM06:2026 and LLM05:2025 are standards pages, not peer-reviewed. LLM06 lists rate limiting, spending caps and agentic circuit breakers. LLM05 lists output encoding and strict CSP; its markdown-image attack is only a link title.
- Memory papers (MemSentry, SMSR, MEMSAD): single-author or small-team preprints. MemSentry's evidence is 1,000 generated scenarios. MemAudit is post-hoc, and Leong 2026 reports that no tested defence intercepted the memory write.
- Zhou 2026 and Dong 2026 do not frame their attacks as prompt injection and do not test request-rate limits.
- Weng 2026: the word ERP appears only in a reference title.
- Mao 2026: procurement is not covered.
- Pai 2026: the legal domain is one of three; single-author preprint.
- Chen 2026 (ShellSieve): researchers drive the bypass search; no agent bypasses its own controls.
- Puzzler (Chang 2024) does not discuss extracting secrets; the link to the Windows-key incident is to the framing technique only.

## Relations that are class-level, not event-level

Eighty incidents have only a `related` paper. Each such row carries the note "Class-level" in `incident_papers.csv`.

## Searched and not found

No paper that studies the entity was found for: HRMS platforms (only resume-screening papers), ERP Finance Module, Supply Chain and Procurement System, Project Management SaaS (Jira, Asana, Linear), Graph Database as a prompt-injection target beyond Oracle Poisoning, Cross-Industry (a default category, not a research topic). Egress allowlisting and rendering restriction have one measuring paper each (Silent Egress) plus papers that document the channels.

## Round 3 (2026-12-09): new incidents, entities and literature

Method: web searches for 2025-2026 events, then each source read in full or in the stated part before an entry was written. Sources used for an incident must meet the standard in `.claude/commands/add-incident.md` (CVE or advisory record, discoverer's own post, security-vendor research, arXiv).

### Added incidents and what was checked
- Gemini CLI TrustIssues: osv.dev record (CVSS 10.0, CVE-2026-12537, credits Meged and Lisichkin) and Pillar Security's post (steps, dates). The folder-trust half of the advisory needs no model manipulation and is excluded.
- RovoBlast: Varonis post (7 Aug 2026). The fix date of 8 July 2026 comes from an Atlassian community post, which is a summary, not an advisory.
- CVE-2026-54316: osv.dev record only (title, details, versions, published 2026-06-23). No discoverer is named.
- Hackbot reverse injection: PortSwigger Research post by James Kettle (30 Nov 2026). No compliance reported.
- Alibaba Cloud CLI: weakest entry. One developer's logs relayed by the Vonng blog; Kettle and others could not reproduce it; intent unresolved. Alibaba's reported statement came only from press (The Hacker News) and is not relied on. Kept because the payload matches the one in Kettle's independently documented case.
- MCP tool poisoning: Invariant Labs post (1 Apr 2025).
- A2A session smuggling: Unit 42 post (31 Oct 2025).
- A2A agent card poisoning: Keysight post. The URL date (12 Mar 2026) conflicts with page metadata (3 Dec 2026); March used. The post shows a planned data transfer, not a delivered one, so no result is tagged.
- HookPry: arXiv 2609.03884 v2 read in full via fetch. No vendor responses yet.
- CHAI: arXiv 2510.00181 (v2) abstract and results plus the UCSC release for venue (SaTML 2026). Two figures given for one simulator scenario (92% and 95.5%), so none quoted.
- Cybersecurity AI, Hacking the AI Hackers: arXiv 2508.21669 v1. The "100%" in the abstract is the direct-execution category only; overall 128/140.

### Considered and not added
- BragJack (Forever Security, Sept 2026; CVE-2026-0628 for Chrome, CVE-2026-55945 for Edge): the press write-up describes a browser extension reaching the privileged agent channel and sending commands as if from the vendor. No content is injected into the model, so the vault's exclusion for traditional vulnerabilities applies. Forever Security's own post was not retrieved.
- Microsoft 365 Copilot CVE-2026-26133 (March 2026): only an AI-generated vulnerability-database page was found, with no discoverer or mechanism beyond "malicious instructions in documents, emails or web content". Not enough to write an incident.
- PromptArmor's Rovo finding (5 Aug 2026): known only through a community summary; PromptArmor's own post not retrieved.
- Varonis Copilot item dated 2026-08-18 on the OECD AI incident database: same Varonis work as Reprompt (CVE-2026-24307), already in the vault.
- SAP, Workday, Oracle and other ERP or HR agents: searches found vendor and blog material, no vulnerability write-up. The ERP, HRMS and supply-chain gaps remain.
- Candidate attack types tested against the "would a detector for one miss the other" rule: tool-description poisoning, rug pull, cross-server shadowing, reverse injection, typographic injection. Each is a delivery channel, timing or a form that an existing type covers, so none was added.
- Candidate seventh deployment context (embodied and physical-world agents): left as a decision for the vault owner because the six-class set is fixed in CLAUDE.md. Evidence on file: CHAI, Claude SCADA, rec 1284, 1796, 411, 1486.

### Entities added
Results: Physical-world action induced. External connections: MCP Server, Agent-to-Agent Protocol, Multimodal Input Channel. Industry: Cybersecurity and Security Operations. Prevention: Model-Level Robustness Training, Information-Flow Control and Policy Enforcement, Integrity and Provenance Verification. All are established in the grounding report from PRISMA records, plus four hand-verified arXiv sources (HookPry, CIPR, Bagdasaryan et al. 2023, an embodied-agent survey).

### Existing notes re-tagged
`[[MCP Server]]` added to mcp-remote, mcp-server-git, Cursor CurXecute and MCPoison, and Claude SCADA MCP. `[[Agent-to-Agent Protocol]]` added to ServiceNow Now Assist. `[[Multimodal Input Channel]]` added to Google Bard image-to-prompt, ChatGPT image injection, Perplexity Comet screenshot injection. `[[Physical-world action induced]]` added to Claude SCADA. macOS.Gaslight moved from Software and Developer Tooling to Cybersecurity and Security Operations. Existing incidents were not re-tagged with the three new prevention classes.
