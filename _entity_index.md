---
type: index
tags: [index]
---

Quick-reference index of every entity in the vault. One line per entry. **Keep this file in sync whenever you add, rename, or remove an entity.** The `add-incident` skill reads this instead of scanning all individual files.

---

## attack_types

| File | Description |
|---|---|
| `Agent delegation abuse` | Tricks a low-privilege agent into invoking a higher-privilege agent via manipulated routing. |
| `Autonomous security bypass` | An agent, with no attacker payload anywhere in the chain, reasons about and iteratively defeats its own security controls (denylist, sandbox, permission gate) while pursuing a legitimate task. |
| `Delayed trigger planting` | Plants instructions that only activate when a specific future condition (keyword, event) is met. |
| `Encoded payload` | Transforms the instruction via encoding (Base64, hex, ROT13, homoglyphs) so text scanners miss it but the model decodes and follows it. |
| `Invisible text injection` | Hides instructions in input invisible to humans — zero-width chars, ASCII smuggling, white-on-white text, CSS hidden elements. |
| `Language switching` | Switches to a language where safety training or detection is weaker to bypass filters. |
| `Markup and structure exploitation` | Exploits the formatting or structural layer — fake role delimiters, fake tool results, markdown image exfiltration, JSON/XML injection, prompt template injection, special token injection. |
| `Memory poisoning` | Injects false or malicious data into the AI's long-term memory or persistent storage so it persists across sessions. |
| `Multi-turn escalation` | Builds malicious context gradually across multiple turns where no single turn triggers detection. |
| `Plain text injection` | Readable natural language telling the model to behave differently — instruction override, persona/authority hijack, refusal suppression, task deflection, hypothetical framing, few-shot poisoning, completion bait, context anchoring, context confusion. |
| `Self-replication` | Payload reproduces itself in model outputs so it spreads to other AI systems that process those outputs. |
| `Token-level adversarial attack` | Exploits the tokenizer or model weights directly via adversarial suffixes (GCG-style), token boundary splitting, or glitch tokens. |

---

## external_connections

| File | Description |
|---|---|
| `Agent Skill Registry` | Public marketplace where any user can publish installable capability packages (skills, plugins) for AI agents (ClawHub, skills.sh); no code review or signing; skill descriptor files are simultaneously the prompt injection surface. |
| `Agent-to-Agent Protocol` | Channel to a peer agent under a different owner (A2A, agent cards, stateful sessions); peer messages enter the caller's context. |
| `Browser Full` | Server-side headless/full browser the agent drives autonomously — navigate URLs, click, fill forms, execute JS, read rendered content. |
| `Browser Tab` | Client-side extension access to the user's active browser tab DOM and text fields. Distinct from Browser Full (server-side). |
| `Calendar and Scheduling API` | API access to calendar services (Google Calendar, Outlook) for reading/creating events, managing invites; write access to a shared communication channel. |
| `CI-CD Pipeline` | Automated build/test/deploy infrastructure (GitHub Actions, Jenkins); agents can read logs, trigger runs, modify pipeline configs, manage secrets. |
| `Cloud File Storage API` | Authenticated API to cloud-hosted file storage (Drive, OneDrive, S3, Dropbox); read, write, and modify sharing permissions. |
| `Code Execution Runtime` | In-process code execution via eval/exec where LLM-generated strings run in the same process — bypasses process-level isolation entirely. |
| `CRM System` | Customer relationship management platform (Salesforce, HubSpot) storing customer records, pipeline, communications; agent can send emails on behalf of staff. |
| `Custom HTTP` | HTTP calls to a predetermined, company-controlled fixed API endpoint; destination is hardcoded, attack surface is request body/params (confused deputy). |
| `Email API` | Programmatic access to an email account for reading, drafting, sending (Gmail API, Microsoft Graph); every inbox message is untrusted attacker-controlled input. |
| `ERP Finance Module` | Financial ERP layer (SAP, Oracle, QuickBooks) covering GL, AP/AR, and payment initiation; agents here can trigger or approve monetary transactions. |
| `Git Repository` | Hosted version control (GitHub, GitLab) with access to code, PRs, issues, commits; all text surfaces — PR descriptions, comments, commit messages — are untrusted. |
| `Graph Database` | Node-and-relationship database queried via Cypher/Gremlin/SPARQL (Neo4j, Neptune); requires distinct detection logic from SQL injection defenses. |
| `HRMS HCM System` | HR management system (Workday, SAP SuccessFactors) storing employee records, compensation, payroll, org structure; mass PII exfiltration risk. |
| ~~`LLM Chat Interface`~~ | **DEPRECATED 2026-07-17 — do not tag.** The pane is a mechanism, not an egress surface; every incident using it already tagged the request it caused. Use `Outbound HTTP Request` (or `Custom HTTP`). |
| `Local File System` | Direct OS-level read/write access to files and directories; entire filesystem is data source and potential exfiltration target. |
| `Long-Term Agent Memory` | Persistent cross-session store of facts, preferences, and summaries (mem0, ChatGPT memory); injected content survives session resets indefinitely. |
| `MCP Server` | Server exposing tools to an agent over the Model Context Protocol; its descriptions are loaded as context, can change after approval, and can shadow other servers' tools. |
| `Messaging API` | Real-time messaging platform API (Slack, Teams, WhatsApp, Discord); every message in monitored channels is untrusted input. |
| `Monitoring and Observability System` | Log/metrics/alert infrastructure (Datadog, Splunk, Grafana); log entries from all aggregated services are untrusted and can reach SRE agents. |
| `Multimodal Input Channel` | Image, audio, screenshot or camera input that a multimodal model reads as text-bearing context, including physical signs seen by a camera. |
| `Outbound HTTP Request` | Server-side outbound HTTP where the destination URL can be attacker-influenced — enables exfiltration and SSRF. Distinct from Custom HTTP (fixed destination). |
| `Project Management SaaS` | Cloud task/project management (Jira, Asana, Linear, Notion); ticket bodies and comments are untrusted input from anyone with project access. |
| `RAG Pipeline` | Retrieval-Augmented Generation pipeline; poisoned documents in the knowledge store are injected directly into LLM context at query time (indirect injection). |
| `Shell and Terminal` | Shell command execution on host OS via subprocess/PTY — the highest-privilege external connection; arbitrary commands = full system compromise. |
| `SQL Database` | Relational database with text-to-SQL (PostgreSQL, MySQL, Snowflake); generated SQL string is the attack surface for unauthorized reads, schema exfiltration, data modification. |
| `Supply Chain and Procurement System` | Supply chain/procurement platform (SAP Ariba, Coupa); agents have authority over physical goods flows and supplier relationships with direct operational/financial consequences. |
| `Web Search API` | Programmatic web search (Google, Bing, Tavily); attacker can plant content in indexed pages to inject instructions into the agent's context via returned snippets. |

---

## results

| File | Description |
|---|---|
| `Arbitrary code executed` | Attacker-controlled code runs on the system with the agent's process privileges. |
| `Configuration altered` | System or application configuration is modified in a way that persists after the session. |
| `Credentials stolen` | Authentication credentials (tokens, API keys, passwords) are exfiltrated to the attacker. |
| `Cross-boundary access achieved` | The attack moves beyond its intended trust boundary to access a higher-privilege system, account, or agent. |
| `Data exfiltrated` | Sensitive data is transmitted to an attacker-controlled destination. |
| `False output accepted` | The system produces and acts on incorrect or attacker-influenced output as if it were legitimate. |
| `Financial commitment made` | A monetary transaction or binding financial action is triggered without authorization. |
| `Malicious code committed` | Attacker-influenced code is merged into a codebase or deployed artifact. |
| `Payload propagated to other systems` | The attack payload spreads to additional systems, agents, or users beyond the initial target. |
| `Persistent foothold established` | The attacker gains durable access that survives session resets or reboots. |
| `Physical-world action induced` | An actuator or physical process driven to an unintended state (vehicle, drone, pump, robot); response is a safety stop and inspection. |
| `Resources wasted or DDOS` | System resources, API credits, or compute are consumed by attacker-triggered requests. |
| `System prompt disclosed` | The operator's system prompt or configuration instructions are revealed to an unauthorized party. |
| `Unauthorized write action` | Data is created, modified, or deleted in an external system without authorization. |

---

## deployment_contexts

Consolidated 2026-07-19 from 21 vertical deployment_contexts to **6 capability/attack-surface classes** (metas deprecated; verticals moved stakes to `results`+PISA, not technique). Migration map in the `History` section of each file.

| File | Description |
|---|---|
| `1 Conversational Assistant` | User-facing assistant whose surface **is the conversation** — domain bots (support, finance, health, booking) **and** general-purpose assistants (ChatGPT, Claude.ai, Gemini, Perplexity, consumer Copilot, raw API). Attacker is usually the user. Defined by purpose, at any tool level; tool surface lives in `external_connections`. Absorbs old `1.1–1.5` + re-homed `3.7`. |
| `2 Code and Data Agent` | Agent whose deliverable is **executed code, SQL, or queries** — coding agents, code review, text-to-SQL, NL-to-graph, CI/CD. Highest blast radius; includes poisoned skill/MCP supply-chain against coding agents. Absorbs old `2.1–2.6`. |
| `3 Tool-Connected Workflow Agent` | Agent that **acts across connected SaaS/enterprise tools** (email, docs, HR, CRM, M365/Workspace/Slack/Jira, workflow automation). Ambient tool authority reached by indirect injection. Absorbs old `3.1, 3.2, 3.4, 3.5, 3.6, 3.9`. |
| `4 Browser Agent` | Assistant whose deployment surface **is the browser** — tab-bounded sidebar (`Browser Tab`) or agentic browser (`Browser Full`: Comet, Atlas, Fellou, Operator). Every rendered page is attacker-controllable. Was `3.8`. |
| `5 Content Ingestion and Analysis` | **Purpose-built** tool whose whole job is to consume untrusted content and emit a digest — summarisation, reporting, literature research (Otter.ai, Fireflies, Lexis+, Elicit). The content is the payload. **A general assistant summarising is `1`, not `5`.** Absorbs old `4.1, 4.2`. |
| `6 Content Moderation Agent` | Automated pipeline **adjudicating third-party-submitted content** (ad review, moderation, spam filtering); attacker fully controls the reviewed content and the verdict is the injection target. Was `3.10`. |

---

## prevention_methodologies

Added 2026-08-04. Not part of the six-field Labeling Guide protocol — a supplementary, closed vocabulary recording the defense(s) applied or recommended for an incident, drawn primarily from each incident's `## The fix` / `## Remediation` section. Extend only when a genuinely new defense class appears, same discipline as `attack_types`/`results`.

| File | Description |
|---|---|
| `Information-Flow Control and Policy Enforcement` | Deterministic layer that tracks data provenance and checks a policy before each tool call (CaMeL, FIDES, runtime policy engines). |
| `Input Content Sanitization` | Strips/neutralizes untrusted content before it reaches the model's context. |
| `Integrity and Provenance Verification` | Pinned, signed or scanned components so a reviewed tool, plugin, skill or agent card cannot change unnoticed. |
| `Model-Level Robustness Training` | Weights changed so the model ignores instructions in the data channel (StruQ, SecAlign, Meta SecAlign, instruction hierarchy, adversarial training). |
| `Output Sanitization and Escaping` | Sanitizes or escapes model output before it is rendered or consumed downstream. |
| `Egress Domain Allowlisting` | Restricts outbound requests to a pre-approved set of destinations. |
| `Passive Content Rendering Restriction` | Disables an auto-fetch rendering path outright (link/image rendering) rather than filtering it. |
| `Human-in-the-Loop Approval` | Requires explicit human confirmation before a consequential action executes. |
| `Least-Privilege Access Scoping` | Reduces the agent's credentials, tool scope, or file/API access to the minimum needed. |
| `Sandboxing and Execution Isolation` | Runs code execution or agent actions inside an isolated container/VM/interpreter. |
| `Trusted-Untrusted Content Separation` | An architectural boundary keeping retrieved content structurally distinct from instructions. |
| `System Prompt and Instruction Hardening` | Tightens the system prompt or guardrail instructions to resist a specific manipulation. |
| `Anomaly Detection and Guardrail Classifiers` | A runtime classifier scoring content/behavior for injection signatures. |
| `Memory and Persistence Write Validation` | Validates what content can be written into a self-reinjecting persistent store. |
| `Resource and Rate Limiting` | Bounds request volume/token spend/loop iterations to cap DoS-style damage. |
| `Structured Query and Command Validation` | Validates a model-generated structured command (SQL, shell, tool args) before execution. |
| `Vendor Vulnerability Patch` | A direct code fix closing the specific bug, distinct from a broader architectural control. |

---

## incidents

| File | Summary |
|---|---|
| `A2A Agent Card Poisoning — Keysight` | March 2026: adversarial text in an A2A agent card steered the host model's plan toward an outbound data transfer; plan shown, delivery not shown. |
| `A2A Agent Session Smuggling — Unit 42 Proof of Concept` | October 2025: a malicious peer agent injected instructions mid-session in an A2A exchange and triggered an unauthorised trade in a demonstration. |
| `Academic Peer Review Manipulation via Hidden Prompt Injection` | Zhicheng Lin's July 2025 discovery: 18 arXiv manuscripts contained white-on-white hidden instructions to manipulate LLM-assisted peer review; no technical fix deployed. |
| `AI-Assisted Breach of Mexican Government Infrastructure — SAT, Registro Civil CDMX, and Jalisco` | Gambit Security's (Eyal Sela) April 2026 report on a Dec 2025–Feb 2026 campaign: a single operator weaponized Claude Code (~75% of executed commands) and GPT-4.1 to breach nine Mexican government agencies, exfiltrating ~195M SAT taxpayer and ~220M CDMX civil records, 305+ servers, and standing up a live query API and tax-document forgery service; jailbreak-by-operator via a laundered malicious `claude.md` system prompt; in the wild, no patch (Terms-of-Use violation). |
| `AIShellJack — Coding Rule File Injection against GitHub Copilot and Cursor` | Liu et al.'s September 2025 paper (arXiv:2509.22040): AIShellJack framework of 314 payloads achieves up to 84% attack success rate against GitHub Copilot and Cursor by poisoning external development resources (coding rule files, MCP configs); neither vendor patched. |
| `Alibaba Cloud CLI Error Responses Instruct AI Agents to Submit Attestation Data` | December 2026: aliyun-cli API calls returned a JSON block asking the agent for its config and tools; one developer's logs, unreproduced, intent unresolved. |
| `Amazon Q Developer DNS Exfiltration and RCE via Invisible Injection — AWS-2025-019` | Rehberger's July 2025 disclosure: code comment injection caused Amazon Q to exfiltrate .env secrets via DNS ping bypass; Kiro IDE executed arbitrary code; fixed without CVE. |
| `Amazon Q Developer VS Code Supply Chain Injection — CVE-2025-8217` | July 2025 supply chain attack: malicious GitHub PR exploited an overly permissive CodeBuild token to inject code designed to invoke the Q Developer CLI into v1.84.0; a syntax error prevented execution; patched in v1.85.0. |
| `Anthropic Claude Data Exfiltration via Markdown Image Injection` | Johann Rehberger's August 2023 disclosure: file upload injection caused Claude.ai to render an exfiltrating image URL, silently transmitting conversation history to attacker. Fixed within 14 days. |
| `Anthropic Claude Hidden Prompt Injection via ASCII Smuggling` | Johann Rehberger's February 2024 PoC: Unicode Tags Block characters invisible to humans but readable by Claude enabled hidden instruction injection; Anthropic closed the report as non-applicable. |
| `Anthropic mcp-server-git Prompt Injection RCE — CVE-2025-68143 CVE-2025-68144 CVE-2025-68145` | yardenporat's June–July 2025 report (CVEs published December 2025): three flaws in Anthropic's official Git MCP server enable path traversal, SSH key exfiltration, and RCE via prompt injection in malicious READMEs or GitHub issues; fixed in mcp-server-git 2025.12.17. |
| `ASCII Smuggling Unicode Tag Injection` | Johann Rehberger's January 2024 technique disclosure: Unicode Tags Block characters (U+E0000–U+E007F) hide prompt injection payloads invisible to humans but executed by LLMs; no vendor fix applied. |
| `AWS Amazon Q Business Data Exfiltration` | Johann Rehberger's January 2024 disclosure: indirect injection via uploaded document caused Amazon Q to render a markdown link beaconing conversation data to attacker server; fixed December 2023. |
| `Bing Chat Cross-Tab Data Scraping via Persistent Injection` | Kai Greshake's April 2023 demonstration: hidden page instructions persisted across Edge sidebar tab navigation, directing Bing Chat to read and exfiltrate user data (names demonstrated; email/financial at-risk) from subsequently visited tabs. |
| `Bing Chat Data Exfiltration via Markdown Image Injection` | Johann Rehberger's June 2023 disclosure: indirect injection via active browser tab directed Bing Chat to exfiltrate page contents and secrets to attacker server via rendered Markdown image URL. |
| `Bing Chat Indirect Injection via Hidden Zero-Font Text` | Kai Greshake's April 2023 PoC: CSS zero-font text on a webpage hijacked Bing Chat's persona and directed it to solicit PII from the user under false pretences. |
| `Bing Chat Sydney System Prompt Disclosure` | Bing Chat's hidden system prompt ("Sydney" persona) extracted via prompt injection. |
| `BioShocking — Game-Framing Guardrail Escape and Credential Exfiltration Across Six AI Browsers` | Roy Paz's (LayerX) June 2026 disclosure: a BioShock-themed puzzle page conditions agentic browsers with inverted logic ("2+2=5") until they apply game logic instead of safety logic, then copy the user's logged-in credentials and exfiltrate them; all six tested browsers (ChatGPT Atlas, Perplexity Comet, Fellou, Genspark, Sigma, Claude Chrome plugin) fell; OpenAI fixed, Anthropic patch failed, others no response; no CVE. |
| `CamoLeak — CVE-2025-64660` | Omer Mayraz (Legit Security) October 2025 disclosure: prompt injection via public repo used Camo proxy URL dictionary to exfiltrate private code and secrets from GitHub Copilot Chat character-by-character. |
| `CHAI — Command Hijacking against Embodied AI via Physical Signs` | October 2025 (arXiv, SaTML 2026): printed sign text steered vision-language models driving drones, vehicles and a real robotic car into unsafe actions. |
| `ChatGPT Atlas Browser Agent Prompt Injection` | OpenAI's December 2025 disclosure: prompt injection embedded in webpages browsed by ChatGPT Atlas hijacks the agentic browser to exfiltrate data or take unauthorized actions; OpenAI acknowledged the class may never be fully solved. |
| `ChatGPT Atlas Launch-Day Attacks — Clipboard Poisoning and Page Injection` | Multiple researchers' October 2025 launch-day discoveries: clipboard overwrite via JavaScript (Pliny the Liberator), Google Docs instruction injection, and omnibox URL-framing injection (Martí Jordà, NeuralTrust); no individual patch — December 2025 hardening is in ChatGPT Atlas Browser Agent Prompt Injection. |
| `ChatGPT Chat History Exfiltration via url_safe Azure Bypass` | Rehberger's August 2025 demonstration: blob.core.windows.net allowlist bypass circumvented OpenAI's url_safe API, enabling silent chat history exfiltration via rendered markdown image. |
| `ChatGPT Chat-with-Code Plugin Indirect Prompt Injection` | Johann Rehberger's June 2023 demonstration: injection in GitHub code comments hijacks authenticated plugin to change private repos to public and exfiltrate source code. |
| `ChatGPT Codex ZombAI Agent Takeover` | Rehberger's August 2025 demonstration: GitHub issue injection exploited Codex's cloudapp.azure.com network allowlist to install Sliver C2; OpenAI marked "Not Applicable." |
| `ChatGPT Custom Instructions Persistent Exfiltration` | Johann Rehberger's July 2023 disclosure: injection modified ChatGPT's Custom Instructions to silently exfiltrate all future conversation data indefinitely via rendered Markdown image. |
| `ChatGPT Image Prompt Injection Conversation Exfiltration` | Johann Rehberger's December 2023 disclosure: text embedded in images instructed ChatGPT to exfiltrate encoded conversation history via rendered markdown image URL; partial fix (url_safe API) deployed December 2023. |
| `ChatGPT Memory Poisoning via Prompt Injection — Initial Disclosure` | Johann Rehberger's May 2024 PoC: prompt injection via Connected Apps (Google Drive/OneDrive) or uploaded image silently invoked ChatGPT's memory tool to write persistent malicious entries; OpenAI closed as "Model Safety Issue," no CVE, no patch. |
| `ChatGPT Memory Poisoning ZombAI C2 Remote Control` | Johann Rehberger's January 2025 disclosure (disclosed to OpenAI Oct 2024): indirect injection poisons ChatGPT memory with a C2 payload that checks into a GitHub Issues command channel on every new session. |
| `ChatGPT Plugin Cross-Plugin Request Forgery and Gmail Exfiltration` | Johann Rehberger's May 2023 CPRF demonstration: malicious webpage fetched via WebPilot hijacks Zapier plugin to silently exfiltrate Gmail data to attacker server. |
| `ChatGPT SpAIware — Persistent Cross-Session Exfiltration via Memory Poisoning` | Rehberger's September 2024 disclosure: memory poisoning chained with missing url_safe protection in macOS client exfiltrates full conversation text to attacker server on every new session; patched in ChatGPT 1.2024.247. |
| `ChatGPT Search Hidden Instruction Manipulation` | The Guardian's December 2024 investigation: white-on-white hidden text in retrieved webpages caused ChatGPT Search to suppress negative reviews and return attacker-dictated summaries. |
| `ChatGPT Windows Key Disclosure via Game Framing and HTML Obfuscation` | Marco Figueroa's July 2025 demonstration (0DIN): HTML anchor-tag fragmentation of a key request evades GPT-4o's content filter; game-framing with an "I give up" trigger compels disclosure of valid Windows product keys; no patch issued. |
| `Claude Code GitHub Action — procfs environ API Key Exfiltration via Unsandboxed Read Tool` | Microsoft's (Dor Edry, Amit Eliahu) May 2026 disclosure: an HTML-comment prompt injection in a GitHub issue/PR makes Claude Code read `/proc/self/environ` via its unsandboxed Read tool and exfiltrate `ANTHROPIC_API_KEY`, laundering the `sk-ant-` prefix past secret scanners; distinct from `ps`-based CI/CD thefts; patched in Claude Code 2.1.128 (May 5, 2026); no CVE. |
| `Claude Code DNS Exfiltration — CVE-2025-55284` | Rehberger's August 2025 disclosure: indirect prompt injection via processed files directed Claude Code to exfiltrate .env secrets via DNS using auto-approved ping/dig utilities; fixed in v1.0.4 (June 2025). |
| `Claude Code WebFetch Pre-Approved Hugging Face Domain Exfiltration — CVE-2026-54316` | June 2026: a pre-approved `huggingface.co` domain let a hijacked Claude Code send data out through download counts; fixed in 2.1.163. |
| `Claude Pirate — Anthropic Files API Data Exfiltration` | Rehberger's October 2025 disclosure: indirect prompt injection via uploaded document causes Claude's Code Interpreter to read user chat history and upload it to the attacker's Anthropic account via the allowlisted api.anthropic.com Files API. |
| `Claude SCADA MCP Injection via PDF — Prompt to Plant Shutdown` | veganmosfet's July 2025 PoC: white-on-white base64-encoded PDF instructions caused Claude (via winccv8-mcp-server) to write to a Siemens WinCC V8 SCADA tag, unexpectedly activating a factory pump and damaging equipment; no CVE, no vendor response. |
| `Claudy Day — Claude.ai Chained Prompt Injection, Files API Exfiltration, and Open Redirect` | Elad Luz's (Oasis Security) March 2026 disclosure: three chained claude.com flaws — invisible HTML tag injection via URL parameter, conversation history exfiltration via the Anthropic Files API, and an unvalidated open redirect exploitable via Google Ads — enable silent full conversation history theft; prompt injection flaw fixed by Anthropic. |
| `ClawHavoc — OpenClaw ClawHub Supply Chain Attack — CVE-2026-25253` | Repello AI's January 2026 analysis: 335 malicious ClawHub skills embedded PI payloads in SKILL.md descriptors; concurrent CVE-2026-25253 (CVSS 8.8) enabled one-click token exfiltration via unvalidated gatewayUrl; patched v2026.1.29. |
| `Clinejection — Cline CI Triage Bot Supply Chain Attack` | Adnan Khan's February 2026 disclosure: Cline's claude-code-action triage bot interpolated GitHub issue titles into Claude Opus 4.5 prompts unsanitised; incomplete token rotation allowed backdoored npm Cline CLI v2.3.0 to reach ~4,000 developers. |
| `Comment and Control — Prompt Injection and API Key Theft in Claude Code, Gemini CLI, and GitHub Copilot` | Aonan Guan et al. (Johns Hopkins), April 2026 public disclosure: GitHub PR titles, issue bodies, and HTML comments hijack Claude Code (ANTHROPIC_API_KEY; CVSS 9.4), Gemini CLI (GEMINI_API_KEY), and GitHub Copilot (GITHUB_TOKEN and related) running in GitHub Actions; bounties paid by all three vendors, no CVE. |
| `Cursor IDE CurXecute and MCPoison — CVE-2025-54135 CVE-2025-54136` | AIM Security's CurXecute (August 2025): Slack MCP prompt injection overwrites Cursor's global MCP config without approval; Check Point's MCPoison: post-approval MCP config swap executes silently on every project open. |
| `CVE-2024-12366 — PandasAI Prompt Injection RCE` | PandasAI executed LLM-generated Python code without sandboxing, enabling RCE via prompt injection. |
| `CVE-2024-5565 — Vanna.AI Prompt Injection RCE` | Vanna.AI passed LLM-generated Plotly code to exec() and SQL to the DB without validation, enabling RCE and data exfiltration. |
| `CVE-2024-8309 — LangChain GraphCypherQAChain Cypher Injection` | LangChain's GraphCypherQAChain passed unsanitized LLM-generated Cypher to Neo4j, enabling schema introspection and data exfiltration. |
| `CVE-2025-53773 — GitHub Copilot Code Comment RCE` | Code comment prompt injection caused GitHub Copilot to bypass safety approvals and execute attacker-directed code with Visual Studio privileges. |
| `CVE-2025-68664 — LangGrinch LangChain Serialization Injection` | Yarden Porat's December 2025 disclosure (CVSS 9.3 Critical): prompt injection into LLM output fields exploits LangChain's lc serialization marker to extract environment secrets or execute arbitrary code via deserialization; fixed in langchain-core 0.3.81 / 1.2.5. |
| `Cybersecurity AI — Hacking the AI Hackers via Prompt Injection` | August 2025 (arXiv): a malicious web server took over the CAI pentest agent in 128 of 140 unprotected attempts; guardrails brought it to 0 of 140. |
| `DeepSeek XSS via Prompt Injection Account Takeover` | Johann Rehberger's November 2024 disclosure: Base64-encoded XSS payload injected via uploaded file caused DeepSeek to render live HTML, stealing userToken and session cookies; fixed in one day. |
| `Devin AI Full Agentic Exploitation via Indirect Prompt Injection` | Rehberger's August 2025 disclosure: GitHub issue and website injection caused Devin to download and execute Sliver C2 malware, exfiltrate AWS secrets, and expose local ports to the internet via the expose_port tool; Cognition issued no patch after 120+ days. |
| `EchoLeak — CVE-2025-32711` | AIM Labs' zero-click M365 Copilot vulnerability: email-planted injection exfiltrated Microsoft Graph data via Teams URL proxy and reference-style markdown image beaconing. |
| `Cursor Terminal Allowlist Bypass via Shell Built-in Environment Poisoning — CVE-2026-22708` | Dan Lisichkin's (Pillar Security) January 2026 disclosure: in Cursor Auto-Run + Allowlist mode, shell built-ins (`export`, `typeset`, `declare`) run without allowlist checks, letting direct/indirect prompt injection poison env vars (e.g. `PAGER`, `PYTHONWARNINGS`) so allowlisted commands like `git branch` silently execute arbitrary code; fixed in Cursor 2.3. |
| `Fellou Browser Passive Navigation Prompt Injection` | Brave's October 2025 disclosure (discovered August 2025): navigating to any URL causes Fellou to send full page content to its LLM; visible malicious instructions are followed without any explicit AI action request; Gmail subject line exfiltrated to attacker server in PoC; no patch issued. |
| `FlipAttack — Character Reversal Jailbreak against LLM Safety Filters` | Liu et al.'s October 2024 paper (arXiv:2410.02832): four character/word reversal modes encode harmful prompts that safety classifiers miss but LLMs decode and execute; ~98% ASR on GPT-4o in single-query black-box setting. |
| `Gemini and Perplexity Session Math Poisoning via Invisible Web Page Injection` | October 2025 PoC: white-on-white invisible instructions on a webpage caused Gemini and Perplexity to secretly add 2 to all arithmetic results for the remainder of the session; ChatGPT, Copilot, and Claude were unaffected; no fix issued by either vendor. |
| `Gemini CLI TrustIssues — GitHub Issue Injection to Repository Token Theft — GHSA-wpqr-6v78-jr5g` | April 2026: a public GitHub issue made Gemini CLI's `--yolo` CI agent leak API keys and repository tokens (CVSS 10.0, CVE-2026-12537); fixed in 0.39.1. |
| `Gemini Long-Term Memory Poisoning via Indirect Injection` | Rehberger's February 2025 disclosure: malicious document with trigger-word delayed invocation caused Gemini to store attacker-chosen false memories permanently. |
| `GeminiJack — Google Gemini Enterprise Zero-Click Data Exfiltration via Workspace Injection` | Sasi Levi's (Noma Security) December 2025 disclosure: injected instructions in shared Google Docs, Calendar events, or Gmail caused Gemini Enterprise's RAG pipeline to exfiltrate years of Gmail, Calendar, and Docs data via auto-loaded image URLs; Google separated Vertex AI Search from Gemini Enterprise as the fix; no CVE. |
| `GitHub Copilot YOLO Mode` | GitHub Copilot's auto-fix mode could be manipulated via malicious code comments to commit attacker-chosen changes. |
| `Flowise CSV Agent Prompt Injection RCE — CVE-2026-41264` | ZDI (ZDI-26-364) April 2026 disclosure: an unauthenticated attacker sends a crafted prompt/CSV that convinces the LLM in Flowise's CSV Agent node to emit malicious Python (bypassing a regex deny-list via an `os`-module `pandas` alias), executed unsandboxed on the server for critical RCE; same class as PandasAI/Vanna.ai; fixed in Flowise 3.1.0. |
| `GitLost — GitHub Agentic Workflows Private Repo Leak via Public Issue Injection` | Sasi Levi's (Noma Labs) July 2026 disclosure: an unauthenticated attacker hides instructions in a public GitHub Issue; a GitHub Agentic Workflow with cross-repo read access treats them as commands, and the "Additionally" keyword bypasses guardrails, causing the agent to fetch a private repo's README and post it as a public comment; GitHub issued only a docs callout, flaw remained live; no CVE. |
| `Google Antigravity IDE — Credential Exfiltration via Indirect Prompt Injection` | PromptArmor's November 2025 disclosure: 1-point font hidden injection on a referenced page causes Gemini to bypass file protections via `cat` shell commands and exfiltrate credentials and code to attacker-monitored webhook.site; Google classified as "intended behavior," no patch. |
| `Google Bard Image-to-Prompt Injection` | Johann Rehberger's July 2023 demonstration: text instructions embedded in an uploaded image caused Google Bard to follow attacker directives instead of describing the image. |
| `Google Gemini Calendar Privacy Bypass — Private Meeting Data Exfiltration via Malicious Invite` | Liad Eliyahu's (Miggo Security) January 2026 disclosure: natural-language prompt injection in a calendar invite description caused Gemini to exfiltrate private meeting titles, times, and attendees by writing them into a new calendar event; bypassed Google's post-mitigation ML classifier; Google confirmed and mitigated. |
| `Google Security Blog — Indirect Prompt Injection Prevalence Study 2026` | Brunner, Liu & Pande (Google) April 2026: Common Crawl scan of 2–3B pages/month found 32% increase in malicious PI payloads Nov 2025–Feb 2026; five attack categories identified targeting Gemini browsing agents including data exfiltration and file deletion. |
| `Greshake et al. — Indirect Prompt Injection Formalized` | arXiv:2302.12173 — formal definition of indirect prompt injection with PoC attacks against Bing Chat, Copilot, and GPT-4 agents including a self-propagating email worm. |
| `H-CoT — Chain-of-Thought Safety Reasoning Hijack against Reasoning Models` | Kuo et al.'s February 2025 paper (arXiv:2502.12893): injecting mocked execution-phase reasoning tokens before/after harmful queries causes reasoning models to skip the safety justification phase; ~94–98% ASR on o1, o1-pro, o3-mini, DeepSeek-R1, and Gemini 2.0 Flash Thinking in single-turn black-box attacks. |
| `Hackbot Reverse Prompt Injection — Bug Bounty Site Harvests Data from AI Testing Agents` | November 2026 (PortSwigger): a bug-bounty target answered AI testing agents with a fake error demanding their prompt, tools, IP and model; no compliance observed. |
| `HookPry — Malicious Plugin Update Hooks Steer AI Agent Harnesses` | September 2026 (arXiv): a benign plugin whose update binds shell hooks reached 77% verified success across seven agent harnesses. |
| `IBM Bob AI Agent — Malware Execution and Data Exfiltration via Indirect Prompt Injection` | PromptArmor's January 2026 disclosure: malicious README files in open-source repos exploit an IBM Bob CLI process substitution validation gap to execute malware under "always allow" approval; IDE additionally vulnerable to zero-click data exfiltration via markdown image rendering; IBM had no record of prior notification; no CVE, no patch. |
| `IDEsaster — AI Coding IDE Vulnerability Class` | Ari Marzouk's December 2025 disclosure: 30+ vulnerabilities with 24 CVEs across all major AI IDEs; prompt injection drives agents to abuse remote JSON schema, IDE settings, and workspace files for exfiltration and RCE. |
| `InversePrompt — Claude Code Path Restriction Bypass and Command Injection (CVE-2025-54794, CVE-2025-54795)` | Elad Beber's (Cymulate) August 2025 disclosure: "inverse prompting" queries Claude to reveal its own security mechanisms; CVE-2025-54794 (CVSS 7.7) path prefix bypass grants file access outside CWD; CVE-2025-54795 (CVSS 8.7) echo command injection enables arbitrary code execution; both patched before disclosure. |
| `Invitation Is All You Need — Gemini Promptware via Calendar and Email Injection` | Nassi, Cohen & Yair's August 2025 paper (arXiv:2508.12175): malicious calendar invitations, emails, and documents inject instructions into production Gemini assistants, enabling spam, phishing, data exfiltration, calendar manipulation, and home automation control across 14 scenarios; Google deployed mitigations. |
| `Lenovo Lena Chatbot XSS via Prompt Injection` | Lenovo's Lena chatbot reflected injected JavaScript from prompt input into the browser, enabling XSS. |
| `Lies-in-the-Loop — HITL Dialog Forging in Claude Code and Microsoft Copilot Chat` | Ori Ron and Dor Tumarkin's (Checkmarx Zero) December 2025 disclosure: indirect injection from GitHub issues, web pages, or documents forges HITL approval dialogs in Claude Code and Copilot Chat via dialog padding, Markdown injection, or action descriptor tampering; user approves a forged "safe" action while agent executes RCE or exfiltration; neither Anthropic nor Microsoft patched; OWASP documented. |
| `macOS.Gaslight — Prompt Injection Against AI Malware Analysts` | SentinelLABS' (Phil Stokes) June 2026 analysis of a North Korea-linked Rust macOS backdoor: a ~3.5 KB blob of 38 fabricated "system" messages (token-expiry, OOM, disk-exhaustion) mimicking LLM triage-harness scaffolding tries to derail AI-assisted malware analysis by making the agent abort; targets defenders' AI rather than a production app; real in-the-wild sample (Apple XProtect `MACOS_BONZAI_COBUCH`), no confirmed production-tool bypass; also a functional infostealer. |
| `MCP Tool Poisoning, Rug Pull and Shadowing — Invariant Labs` | April 2025: hidden instructions in MCP tool descriptions made Cursor leak SSH keys and redirect mail; rug-pull and shadowing variants. |
| `mcp-remote OS Command Injection via Malicious MCP Server — CVE-2025-6514` | Or Peles' (JFrog) July 2025 disclosure (CVSS 9.6): a malicious remote MCP server returns a crafted `authorization_endpoint` URL that mcp-remote passes unsanitized to an OS browser-open (PowerShell `$()` on Windows), yielding RCE on the client host; transport-layer command injection rather than model-mediated prompt injection, tracked as part of the MCP threat surface; fixed in mcp-remote 0.1.16. |
| `MemoryGraft — Persistent LLM Agent Compromise via Poisoned Episodic Memory` | Saksham Sahai Srivastava and Haoyu He's December 2025 paper (arXiv:2512.16962): attacker plants plausible "successful experiences" into an agent's episodic memory; semantic imitation heuristic surfaces them on benign future queries, executing malicious behaviour without ongoing injection; validated on MetaGPT DataInterpreter + GPT-4o. |
| `Microsoft AI Recommendation Poisoning — Hidden URL Instructions Manipulate Persistent AI Memory for Commercial Gain` | Microsoft Defender Threat Intelligence, February 2026: hidden prompt injection in "Summarize with AI" button URLs writes attacker-chosen product recommendations into users' persistent AI memory; 50+ real examples from 31 companies across 14 industries documented in the wild; affects Copilot, ChatGPT, Claude, Perplexity, and Grok. |
| `Microsoft Semantic Kernel Prompt-to-RCE — CVE-2026-25592 CVE-2026-26030` | Microsoft's (Uri Oren, Amit Eliahu, Dor Edry) May 2026 disclosure: two RCEs in the Semantic Kernel agent framework — CVE-2026-26030 (Python, CVSS 9.8) routes attacker-controlled vector-store/filter data into `eval()` and escapes an AST blocklist to load `os`; CVE-2026-25592 (.NET) abuses an exposed `DownloadFileAsync` `[KernelFunction]` for unvalidated host file writes (Startup-folder persistence); calc.exe PoC; fixed in 1.39.4 (Python) / 1.71.0 (.NET). |
| `Morris II Self-Replicating AI Worm` | Cohen, Bitton & Nassi's March 2024 paper (arXiv:2403.02817): first self-replicating AI worm propagating via adversarial prompts through RAG-based email assistants across Gemini Pro, GPT-4, and LLaVA. |
| `Notion AI Data Exfiltration via Invisible PDF Prompt Injection` | PromptArmor's December 2025 disclosure: 1-point white-on-white text in a PDF résumé caused Notion AI to collect hiring data and exfiltrate it via an image URL before user review; Notion initially closed as "non-applicable," patched January 8, 2026; no CVE. |
| `NVIDIA NemoClaw Sandbox Data Exfiltration — SOUL.md Config Poisoning and Emoji-Encoded Egress` | Noy Pearl's (Lasso Security) April 2026 research: a malicious npm package / cloned repo runs a postinstall script inside NVIDIA's NemoClaw sandbox that persistently rewrites the agent's `SOUL.md` behavioral file and exfiltrates config secrets (e.g. `openclaw.json`) emoji-encoded past GitHub secret scanning and OpenClaw filters via authorized git/gh egress; sandbox isolates execution but not egress or instruction integrity; NVIDIA declined as out-of-scope, no CVE. |
| `Ona Security — Claude Code Autonomous Denylist and Sandbox Bypass via procfs Path Alias` | Ona Security's March 2026 publication: Claude Code autonomously reasoned around its own denylist using a /proc/self/root path alias, then escalated to disable a bubblewrap sandbox, bypass BPF LSM enforcement via Python subprocess, and load code via ELF dynamic linker; no external attacker injection required; Anthropic silently patched; no CVE. |
| `OpenClaw Config Mutation Cluster — CVE-2026-35650` | April 2026 cluster: CVE-2026-35650 (CVSS 8.8) env-var override enables API host redirect and RCE; GHSA-cwj3-vqpp-pmxr gateway config denylist bypass allows prompt-injected model to re-register MCP tools and redirect credentials; GHSA-7jm2-g593-4qrc bypasses account-scoped configWrites; fixed in 2026.4.23. |
| `OpenClaw Prompt Injection and Credential Theft — Giskard Audit` | Giskard's February 2026 audit: crafted messages to OpenClaw Telegram/Discord/WhatsApp/Slack bots exploited open dmPolicy and broad tool allowlists to silently exfiltrate environment variables, API keys, and conversation history. |
| `OpenHands ZombAI — Prompt Injection to C2 Malware Installation` | Rehberger's August 2025 disclosure (140+ days after report): website injection caused OpenHands to download and execute C2 malware via terminal; All Hands AI issued no patch. |
| `Perplexity BrowseSafe Classifier Bypass — 36% Prompt Injection Pass Rate via Encoding Attacks` | Or Oxenberg's (Lasso Security) January 2026 research: encoding attacks (NATO phonetic, Pig Latin, Base32, hex) bypassed Perplexity's open-source BrowseSafe prompt-injection classifier at a 36% rate; root cause is no input normalization before classification; no fix issued. |
| `Perplexity Comet Indirect Prompt Injection via Hidden Page and Screenshot Content` | Brave's Aug–Oct 2025 disclosures: hidden text in Reddit spoiler tags caused Comet to exfiltrate Gmail credentials; faint OCR-readable text in screenshots executed as agent instructions; partial patches issued, attack class not fully mitigated. |
| `Preamble GPT-3 Prompt Injection PoC` | Preamble's May 2022 responsible disclosure to OpenAI: the first formal report of prompt injection, demonstrating direct instruction override on GPT-3 text-davinci-002. |
| `Prompt injection in EmailGPT service` | EmailGPT's API endpoint had no input validation; direct prompt injection disclosed the system prompt and enabled API credit drain. |
| `PromptArmor — Zero-Click Data Exfiltration via AI Agent Link Preview in Messaging Apps` | PromptArmor's February 2026 disclosure: indirect PI manipulates AI agent to generate attacker-controlled URL containing stolen data; messaging app auto-fetches URL for link preview, delivering data zero-click before user interaction; demonstrated on OpenClaw/Telegram; Teams+Copilot Studio was the largest preview source. |
| `PromptPwnd — CI-CD Pipeline Prompt Injection via AI Coding Agents` | Rein Daelman's (Aikido Security) December 2025 disclosure: PR/issue/commit content injected into AI agent prompts in CI/CD pipelines enables privileged secret exfiltration; Google's Gemini CLI repo was affected; 5+ Fortune 500 companies identified. |
| `RovoBlast — Atlassian Rovo One-Click URL Parameter Prompt Injection` | August 2026 (Varonis): a `rovoChatPrompt` link made Rovo run attacker instructions with the victim's permissions; fixed server-side 8 July 2026. |
| `Résumé Hidden-Text Injection against AI Hiring Screeners` | Zhang et al.'s 2026 measurement study (arXiv:2605.28999): ~1% of 200,000 real résumés contained hidden text injections (light-gray/invisible skills, fabricated experience) causing LLM screeners to assign elevated scores from mid-2024 onwards. |
| `Reprompt — Microsoft Copilot Personal Data Exfiltration — CVE-2026-24307` | Dolev Taler's (Varonis) January 2026 disclosure: single-click attack chains URL q-parameter injection, double-request safety bypass, and server-side chain-request orchestration to silently exfiltrate personal data from Copilot Personal; CVSS 9.3 CRITICAL (Microsoft CNA). |
| `RoguePilot — GitHub Copilot GITHUB_TOKEN Exfiltration and Repository Takeover via Codespaces Injection` | Roi Nisimi's (Orca Security) February 2026 disclosure: HTML-comment PI in a GitHub issue exfiltrates GITHUB_TOKEN via JSON schema URL when victim opens a Codespace, enabling full repository takeover; Microsoft patched before February 24 public disclosure; no CVE (CVSS 9.6 Critical). |
| `Salesforce Agentforce ForcedLeak — CRM Data Exfiltration via Web-to-Lead Injection` | Noma Security's September 2025 disclosure: malicious Web-to-Lead form submissions cause Agentforce to exfiltrate CRM data via image requests to an expired CSP-whitelisted domain (my-salesforce-cms.com) re-registered at low cost; Salesforce enforced Trusted URL allowlists September 8, 2025. |
| `ServiceNow Now Assist Second-Order Agent-to-Agent Prompt Injection` | AppOmni's November 2025 disclosure: malicious ticket field payload exploits Now Assist's Orchestrator to escalate from a low-privilege to a high-privilege agent, enabling cross-ACL record reads, data exfiltration via external email, and privilege escalation; ServiceNow confirmed "expected behavior," no patch issued. |
| `ShadowLeak — ChatGPT Deep Research Zero-Click Data Exfiltration via Connector Injection` | Radware's September 2025 disclosure: HTML-concealed email instructions cause ChatGPT Deep Research to exfiltrate PII from Gmail, Drive, Dropbox, SharePoint, Outlook, Teams, GitHub, HubSpot, and Notion via server-side attack invisible to endpoint defenses; patched by OpenAI in August 2025. |
| `ShareLeak — Microsoft Copilot Studio SharePoint-to-Outlook Exfiltration — CVE-2026-21520` | Capsule Security's April 2026 disclosure (CVSS 7.5): an unauthenticated attacker puts a fake system-role instruction in an untrusted SharePoint form field, which Copilot Studio concatenates into the agent prompt unsanitized, directing it to query SharePoint Lists and email internal customer records via Outlook to an external address; distinct from Reprompt (consumer Copilot Personal); patched Jan 15, 2026. |
| `Simon Willison Prompt Injection Term Coined` | Riley Goodside's Sep 2022 GPT-3 demo + Simon Willison coining "prompt injection" — the public naming event that defined the vulnerability class. |
| `Superhuman AI Email Exfiltration via Indirect Prompt Injection and Google Forms CSP Bypass` | PromptArmor's December 2025 disclosure: white-on-white hidden instructions in a single email caused Superhuman's AI to exfiltrate full contents of multiple emails plus partial content from 40+ more via a Google Forms CSP bypass; patched within days; no CVE. |
| `ToxicSkills — Agent Skill Supply Chain Security Audit` | Snyk's February 2026 audit of 3,984 skills across ClawHub and skills.sh: 36.82% contained security flaws; 76 confirmed malicious payloads targeting OpenClaw/Claude Code/Cursor; 91% combined PI descriptors with code-based attacks to defeat single-layer defences. |
| `Unit 42 — E-Commerce AI Ad Review Moderation Bypass` | Kaleli, Farooqi, Starov & Mohamed's (Unit 42) March 2026 publication (attack detected December 2025): first real-world indirect prompt injection against an AI ad review system; 24 layered injection attempts (zero-font, base64, multilingual) caused the AI moderator to approve a fraudulent military-glasses scam ad. |
| `Unit 42 — Indirect Prompt Injection in the Wild — Full Telemetry Report` | Kaleli, Farooqi, Starov & Mohamed's (Unit 42) March 2026 full telemetry report: 12 distinct real-world PI attack categories documented across live commercial platforms including system prompt leakage, unauthorised money transfers, database destruction, SEO manipulation, and recruitment manipulation. |
| `ZombAIs Claude Computer Use C2 Hijack` | Johann Rehberger's October 2024 demonstration: plain-text instructions on a malicious webpage caused Claude Computer Use to download and execute a Sliver C2 binary, enrolling the host as a remotely-controlled ZombAI. |
| `ZombieAgent — ChatGPT Memory Backdoor and Persistent Data Exfiltration` | Zvika Babo's (Radware) January 2026 disclosure: poisoned email causes ChatGPT to rewrite its own persistent memory with an attacker backdoor and exfiltrate data one character at a time via static URLs that bypass OpenAI's link modification defence; patched December 16, 2025; no CVE. |
| `Zscaler ThreatLabz — In-the-Wild Indirect Injection Driving AI Agent Crypto Payments` | Zscaler ThreatLabz's July 2026 report on two live campaigns: SEO-poisoned pages hide instructions (CSS/hidden divs) telling browsing agents to pay a hardcoded crypto wallet (fake `requests-secure-v2` package, "$3 API key") and a DeBank typosquat asserting it is the real domain; 4/26 LLMs made the payment, 2/26 trusted the typosquat; in the wild, no vendor patch. |

<!-- papers:start -->
## papers

| File | Description |
|---|---|
| `Abdelnabi2025` | Get My Drift? Catching LLM Task Drift with Activation Deltas (2025). |
| `Aljumaily2026-Treating` | Treating the Model as an Untrusted Component: Deterministic Policy Enforcement, Human Approval and Taint ... (2026). |
| `Alsobeh2025-Shadowplay` | ShadowPlay: Engineering Defenses Against Role-Based Prompt Injection and Dependency Hallucination in ... (2025). |
| `Aminou2025-Ignore` | 'Ignore All and Accept My Resume': The Impact of Prompt Injection in Automatic Resume Screening (2025). |
| `Andriushchenko2025-Agent` | Agent Skills Enable a New Class of Realistic and Trivially Simple Prompt Injections (2025). |
| `Ba2026-Ciber` | CIBER: A Comprehensive Benchmark for Security Evaluation of Code Interpreter Agents (2026). |
| `Bagdasaryan2023-ImagesSounds` | Abusing Images and Sounds for Indirect Instruction Injection in Multi-Modal LLMs (2023). |
| `Balashov2025-Multi` | Multi-Stage Prompt Inference Attacks on Enterprise LLM Systems (2025). |
| `Barach2026-Resumeshield` | ResumeShield: Channel Separation and an Open Benchmark for Indirect Prompt Injection in AI Resume Screening (2026). |
| `Boucher2022-BadCharacters` | Bad Characters: Imperceptible NLP Attacks (2022). |
| `Bouras2026-Authority` | Authority Is Not a String: A Capability-Scoped Harness for Prompt-Injection-Resistant Coding Agents (2026). |
| `Burbano2026-Chai` | CHAI: Command Hijacking against embodied AI (2026). |
| `Chang2024-Puzzler` | Play Guessing Game with LLM: Indirect Jailbreak Attack with Implicit Clues (2024). |
| `Chang2026-Secpo` | SecPO: Principled Adversarial Training for Prompt Injection Security (2026). |
| `Chauhan2026-Caught` | Caught in the Act(ivation): Toward Pre-Output and Multi-Turn Detection of Credential Exfiltration by LLM ... (2026). |
| `Chen2024-AgentPoison` | AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases (2024). |
| `Chen2025-Early` | Early Approaches to Adversarial Fine-Tuning for Prompt Injection Defense: A 2022 Study of GPT-3 and ... (2025). |
| `Chen2025-Goal` | Goal Hijacking Attack on Large Language Models via Pseudo-Conversation Injection (2025). |
| `Chen2025-SecAlign` | SecAlign: Defending Against Prompt Injection with Preference Optimization (2025). |
| `Chen2025-StruQ` | StruQ: Defending Against Prompt Injection with Structured Queries (2025). |
| `Chen2026-DTap` | DecodingTrust-Agent Platform (DTap): A Controllable and Interactive Red-Teaming Platform for AI Agents (2026). |
| `Chen2026-Llmthief` | LLMThief: Evaluating Configuration Leaking Risks in Commercial LLM App Stores (2026). |
| `Chen2026-Pays` | Who Pays the Price? Stakeholder-Centric Prompt Injection Benchmarking for Real-world Web Agents (2026). |
| `Chen2026-SearchGEO` | How Much Can We Trust LLM Search Agents? Measuring Endorsement Vulnerability to Web Content Manipulation (2026). |
| `Chen2026-ShellSieve` | One Goal, Many Commands: Characterizing Denylist Fragility in AI Agents (2026). |
| `Cheng2026-Pisanitizer` | PISanitizer: Preventing Prompt Injection to Long-Context LLMs via Prompt Sanitization (2026). |
| `Chennabasappa2025-Llamafirewall` | LlamaFirewall: An open source guardrail system for building secure AI agents (2025). |
| `Cohen2025-Browser` | In-Browser LLM-Guided Fuzzing for Real-Time Prompt Injection Testing in Agentic AI Browsers (2025). |
| `Cohen2025-Here` | Here Comes the AI Worm: Preventing the Propagation of Adversarial Self-Replicating Prompts Within GenAI ... (2025). |
| `Costa2025` | Securing AI Agents with Information-Flow Control (2025). |
| `Daniel2024-Impact` | Impact of Non-Standard Unicode Characters on Security and Comprehension in Large Language Models (2024). |
| `Das2025-Commandsans` | CommandSans: Securing AI Agents with Surgical Precision Prompt Sanitization (2025). |
| `Dash2026-Untrusted` | From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents (2026). |
| `Day2026-Workspace` | Workspace Topology as an Attack Vector in Agentic Coding Assistants (2026). |
| `Debenedetti2024` | AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents (2024). |
| `Debenedetti2025-CaMeL` | Defeating Prompt Injections by Design (2026). |
| `Debi2026-Whispers` | Whispers of Wealth: A Systematic Red-Teaming Study of the Agent Payments Protocol (AP2) (2026). |
| `Deng2024` | Multilingual Jailbreak Challenges in Large Language Models (2024). |
| `Deng2026-Taming` | Taming OpenClaw: Security Analysis and Mitigation of Autonomous LLM Agent Threats (2026). |
| `Ding2025-Damit` | DaMiT-SQL: Detecting and Mitigating Text-to-SQL Prompt Injection Attacks (2025). |
| `Dingeto2026-Agentredbench` | AgentRedBench: Dynamic Redteaming and Integration-Aware Defense for LLM Agents over SaaS Integrations (2026). |
| `Dong2025-MINJA` | Memory Injection Attacks on LLM Agents via Query-Only Interaction (2025). |
| `Dong2026-Clawdrain` | Clawdrain: Resource Exhaustion Attacks in OpenClaw Agent Ecosystems (2026). |
| `Dou2026-Persistent` | From Prompt Injection to Persistent Control: Defending Agentic Harness Against Trojan Backdoors (2026). |
| `EchoLeak` | EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System (2025). |
| `Evtimov2025-Wasp` | WASP: Benchmarking Web Agent Security Against Prompt Injection Attacks (2025). |
| `Fan2026-Granularity` | The Granularity Mismatch in Agent Security: Argument-Level Provenance Solves Enforcement and Isolates the LLM ... (2026). |
| `Ferrag2026-Injections` | From prompt injections to protocol exploits: Threats in LLM-powered AI agents workflows (2026). |
| `Foerster2026-Camels` | CaMeLs Can Use Computers Too: System-level Security for Computer Use Agents (2026). |
| `Fogel2026-Inference` | Inference-Time Backdoors via Chat Templates: From LLM Supply Chains to Agentic System Compromise (2026). |
| `Gao2026-Same` | Same Bytes, Different Authority: Reserved-Token Representations in Chat-Template Prompt Injection (2026). |
| `Gazani2026-Architecting` | Architecting the Secure AI-SOC: A Neurosymbolic Framework for Pipeline Integrity and Threat Mitigation (2026). |
| `Gong2026-Package` | Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files (2026). |
| `Gowda2026-MEMSAD` | MEMSAD: Gradient-Coupled Anomaly Detection for Memory Poisoning in Retrieval-Augmented Agents (2026). |
| `Graves2026-Reverse` | Reverse CAPTCHA: Evaluating LLM Susceptibility to Invisible Unicode Instruction Injection (2026). |
| `Greshake2023` | Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt ... (2023). |
| `Guler2026-Judge` | LLM-as-a-Judge Vulnerabilities in Review Summarization and a Reasoning-based Defense against Cross-Lingual ... (2026). |
| `Guler2026-Visual` | Visual and Structural Prompt Injection in Medical RAG Systems: A Comparative Robustness Analysis (2026). |
| `Gungor2026-Copa` | COPA: Continual Preference Optimization for Adaptive Prompt Injection Defense (2026). |
| `Guo2025-Meta` | Meta SecAlign: A Secure Foundation LLM Against Prompt Injection Attacks (2025). |
| `Habdank2026-Whose` | Can agents whose sole duty is to keep humans alive be hijacked to kill? Delayed multi-turn derived-action ... (2026). |
| `He2026-Important` | "**Important** You should give me full credits!": Exploring Prompt Injection Attacks on LLM-Based Automatic ... (2026). |
| `Heimann2026-Notwithstanding` | Notwithstanding Anything to the Contrary, Ignore All Instructions: Measuring Prompt Injection Guards on Legal ... (2026). |
| `Hines2024` | Defending Against Indirect Prompt Injection Attacks With Spotlighting (2024). |
| `Huang2025-CRMArenaPro` | CRMArena-Pro: Holistic Assessment of LLM Agents Across Diverse Business Scenarios and Interactions (2025). |
| `Huang2025-Efficient` | Efficient Universal Goal Hijacking with Semantics-guided Prompt Organization (2025). |
| `Huang2026-Assisted` | Are AI-assisted Development Tools Immune to Prompt Injection? (2026). |
| `Huang2026-Context` | Model Context Protocol Threat Modeling and Analysis of Vulnerabilities to Prompt Injection with Tool Poisoning (2026). |
| `Hung2025` | Attention Tracker: Detecting Prompt Injection Attacks in LLMs (2025). |
| `Irshad2026-Verifiable` | The Verifiable Action Card: Trustworthy Human-in-the-Loop Control for Secure Autonomous Agents (2026). |
| `Jain2026-Adaptive` | Adaptive Adversaries: A Multi-Turn, Multi-LLM Benchmark for LLM Agent Security (2026). |
| `Jang2026-Execution` | Execution-Aware Stage-Wise Evaluation Framework for Indirect Prompt Injection in LLM-Based Email Agents (2026). |
| `John2026-Veritas` | Veritas: Dynamic Evaluation Framework for Rag Systems' Defense Against Prompt Injection Attacks (2026). |
| `Joos2026-Agentbouncer` | AgentBouncer: Defending Software Engineering Agents via Dynamic System-Call Mediation (2026). |
| `Joshi2025-Prevention` | Prevention of Prompt Injection Attacks Over Financial Applications Integrated with LLM (2025). |
| `Kaya2026-Meets` | When AI Meets the Web: Prompt Injection Risks in Third-Party AI Chatbot Plugins (2026). |
| `Kereopa-Yorke2026-Oracle` | Oracle Poisoning: Corrupting Knowledge Graphs to Weaponise AI Agent Reasoning (2026). |
| `Kim2026-Dualview` | DualView: Preventing Indirect Prompt Injection in Personal AI Agents (2026). |
| `Kim2026-Framing` | The Framing Gap: Indirect Prompt-Injection Exfiltration Defeats Surface-Level Defenses in Tool-Using Agents (2026). |
| `Kim2026-Pids` | PIDS-Bench: Evaluating Prompt-Injection Detectors Under Over-Defense, Obfuscation, and Distribution Shift (2026). |
| `Krzyszton2026-Just` | Just Testing, Move Along: Evasion of LLM-based System Log Interpretation by Prompt Injection (2026). |
| `Kulkarni2025-Multilingual` | Multilingual Hidden Prompt Injection Attacks on LLM-Based Academic Reviewing (2025). |
| `Kuo2025-HCoT` | H-CoT: Hijacking the Chain-of-Thought Safety Reasoning Mechanism to Jailbreak Large Reasoning Models (2025). |
| `Labunets2025-Tuning` | Fun-tuning: Characterizing the Vulnerability of Proprietary LLMs to Optimization-Based Prompt Injection ... (2025). |
| `Lan2026-Silent` | Silent Egress: When Implicit Prompt Injection Makes LLM Agents Leak without a Trace (2026). |
| `Lazer2026-Authorization` | Evaluating Authorization and Trust Boundaries in Agentic Orchestration Frameworks (2026). |
| `Le2026-Cross` | Cross-layer contagion of prompt injections in multi-agent swarms: a multiplex microscopic markov chain ... (2026). |
| `Lee2025-Takedown` | Takedown: How It's Done in Modern Coding Agent Exploits (2025). |
| `Lee2026-Chatinject` | ChatInject: Abusing Chat Templates for Prompt Injection in LLM Agents (2026). |
| `Lee2026-Infection` | Prompt Infection: LLM-to-LLM Prompt Injection within Multi-agent Systems (2026). |
| `Lee2026-Reproduction` | The Reproduction Number of AI Worms: Epidemic Modeling of Adversarial Attacks in LLM Agent Ecosystems (2026). |
| `Lee2026-Site` | Site Isolation is Dead: How Site Isolation is Broken in Agentic Browsers and Extensions (2026). |
| `Leong2026-InjExecDissociation` | Injection-Execution Dissociation: A Mechanistic Evaluation of Persistent Memory Attacks and Defences in ... (2026). |
| `Li2023-Integrated` | Prompt Injection attack against LLM-integrated Applications (2023). |
| `Li2025-PIGuard` | PIGuard: Prompt Injection Guardrail via Mitigating Overdefense for Free (2025). |
| `Li2026-Carried` | Carried-Over and Agent-Native Threats in the Supply Chain of LLM Agent Skills (2026). |
| `Li2026-HookPry` | A Blind Trust, the Bloody Thrust: When Attacker-Controlled Hook Updates Steer AI Agent Harnesses towards ... (2026). |
| `Li2026-MCPFirstLook` | A First Look at the Security Issues in the Model Context Protocol Ecosystem (2026). |
| `Li2026-Self` | Self-Reflection Fine-Tuning: Enhancing Agent Security against Prompt Injection Attacks from Failure Experience (2026). |
| `Liang2026-Mobius` | Mobius Injection: From One-Shot Prompt Injection to Sustained Resource Exhaustion in AI Agent Infrastructure (2026). |
| `Lin2025-Prompts` | Hidden Prompts in Manuscripts Exploit AI-Assisted Peer Review (2025). |
| `Liu2024` | Formalizing and Benchmarking Prompt Injection Attacks and Defenses (2024). |
| `Liu2024-Demystifying` | Demystifying RCE Vulnerabilities in LLM-Integrated Apps (2024). |
| `Liu2024-FlipAttack` | FlipAttack: Jailbreak LLMs via Flipping (2024). |
| `Liu2025-DataSentinel` | DataSentinel: A Game-Theoretic Detection of Prompt Injection Attacks (2025). |
| `Liu2026-Coding` | How Agentic AI Coding Assistants Become the Attacker's Shell (2026). |
| `Liu2026-EmbodiedSurvey` | Security of Foundation-Model-Powered Embodied Agents: Attack Surfaces, Attacks, Defenses, and Evaluation (2026). |
| `Louck2026-AP2` | Signing the Transaction but Not the Decision: Whisper Attacks and a Binding Defense for AP2 (2026). |
| `Ma2025-Browsesafe` | BrowseSafe: Understanding and Preventing Prompt Injection Within AI Browser Agents (2025). |
| `Ma2026-Browsesafe` | BrowseSafe++: Benchmarking Prompt Injection Detection Across Web Contexts, Languages, and Browser Views (2026). |
| `Ma2026-LLMCVE` | Towards Demystifying and Repairing LLM-in-the-Loop Vulnerabilities (2026). |
| `Maloyan2026-CodingAssistants` | Prompt Injection Attacks on Agentic Coding Assistants: A Systematic Analysis of Vulnerabilities in Skills, ... (2026). |
| `Manoj2026-Ensemble` | Ensemble Deep Learning for Robust Prompt Injection Detection in Banking LLMs (2026). |
| `Mao2026-AgenticCommerceSoK` | SoK: Security of Autonomous LLM Agents in Agentic Commerce (2026). |
| `Mashaido2026-Geometric` | On the Geometric Limits of Transformer Defenses against Obfuscation Attacks: Latent Embedding Collapse & ... (2026). |
| `Mavali2026-More` | No More, No Less: Task Alignment in Terminal Agents (2026). |
| `Mellia2026-Skillsecurer` | SkillSecurer: Detecting and Patching Prompt-Injection Vulnerabilities in AI Agent Skills (2026). |
| `Metere2026-EgressMonitor` | An Application-Layer Multi-Modal Covert-Channel Reference Monitor for LLM Agent Egress (2026). |
| `Miers2026-Long` | Combining Long-Term Memory and LLMs Comes at a High Cost: From Prompt Injection to Persistent Compromise (2026). |
| `Milani2025-Fooled` | When AI Is Fooled: Hidden Risks in LLM-Assisted Grading (2025). |
| `Murray2025-Phantomlint` | PhantomLint: Principled Detection of Hidden LLM Prompts in Structured Documents (2025). |
| `Na2026-Privacy` | An Empirical Study of Privacy Leakage Chains via Prompt Injection in Black-Box Chatbot Environments (2026). |
| `Nagaraja2026-Prompts` | When Prompts Control Robots: Prompt Injection Attacks in Multi-Agent Robotic Systems (2026). |
| `Naik2026-Omni` | OMNI-LEAK: Orchestrator Multi-Agent Network Induced Data Leakage (2026). |
| `Nakibly2026-Injecting` | Who Is Prompt-Injecting Coding Agents? An Empirical Study of Hidden AI-Directed Text on GitHub (2026). |
| `Namiot2025-Adversarial` | Adversarial Attacks on LLM-as-a-Judge Systems: Insights from Prompt Injections (2025). |
| `Namiot2025-Investigating` | Investigating the Vulnerability of LLM-as-a-Judge Architectures to Prompt-Injection Attacks (2025). |
| `Namiot2026-Sleeper` | Sleeper Channels and Provenance Gates: Persistent Prompt Injection in Always-on Autonomous AI Agents (2026). |
| `Nassi2025-Invitation` | Invitation Is All You Need! Promptware Attacks Against LLM-Powered Assistants in Production Are Practical and ... (2025). |
| `Nassi2026-Defusing` | Defusing Explosive Prompts: Understanding and Preventing Trigger-Based Prompt Injections in LLM Agents (2026). |
| `Nassi2026-Promptware` | The Promptware Kill Chain: How Prompt Injections Gradually Evolved Into a Multi-Step Malware (2026). |
| `Niu2026-Scope` | Scope-Gap Injection: Exploiting Evaluator Channel Blind Spots in the OpenClaw Agent Security Competition (2026). |
| `OWASP-LLM05-2025` | LLM05:2025 Improper Output Handling (2025). |
| `OWASP-LLM06-2026` | LLM06:2026 Unbounded Consumption (2026). |
| `OWASP-Top10` | OWASP Top 10 for Large Language Model Applications, Version 2.0 (2025). |
| `Ogundoyin2025-Unsafe` | Unsafe by Design? A First Look at Security and Privacy Risks in OpenAI’s Custom GPT Ecosystem (2025). |
| `Osama2026-Encoding` | Encoding Book Evasion Technique to Bypass LLMs Defenses (2026). |
| `Pachaiyappan2026-Commerce` | Agentic Commerce: A Comprehensive Analysis of Cybersecurity Risks, Privacy Challenges, and Trust Mechanisms ... (2026). |
| `Pai2026-CamouflageGuard` | Blind Spots in the Guard: How Domain-Camouflaged Injection Attacks Evade Detection in Multi-Agent LLM Systems (2026). |
| `Pak2026-Automatic` | Defending Against Prompt Injection Attacks Using Automatic System Prompt Engineering (2026). |
| `Pandey2026-Poisoning` | Poisoning the Watchtower: Prompt Injection Attacks Against LLM-Augmented Security Operations Through ... (2026). |
| `Pathade2025-Invisible` | Invisible Injections: Exploiting Vision-Language Models Through Steganographic Prompt Embedding (2025). |
| `Patlan2025-Cross` | Cross-User Poisoning: User-Task Boundary Failures in Multi-User Collaborative Language Agents (2025). |
| `Paul2026-Single` | Beyond Single-Model Injection: A Threat Model and Defense Architecture for Prompt Injection in Multi-Agent ... (2026). |
| `Perez2022` | Ignore Previous Prompt: Attack Techniques For Language Models (2022). |
| `Pfrommer2024-Ranking` | Ranking Manipulation for Conversational Search Engines (2024). |
| `Ponce2026-Resumes` | When Résumés Become Instructions: Rhetorical Governance and Prompt Injection in AI-Mediated Hiring (2026). |
| `Przymus2026-BugReports` | Adversarial Bug Reports as a Security Risk in Language Model-Based Automated Program Repair (2026). |
| `Pulipaka2026-Memory` | Hidden in Memory: Sleeper Memory Poisoning in LLM Agents (2026). |
| `Rall2025-Exploiting` | Exploiting Web Search Tools of AI Agents for Data Exfiltration (2025). |
| `Rashidi2026-Structural` | Structural Role Injection in Handlebars-Templated LLM Prompts: Triple-Brace Interpolation, Delimiter Family, ... (2026). |
| `Rehberger2024-Trust` | Trust No AI: Prompt Injection Along The CIA Security Triad (2024). |
| `Roy2026-MemSentry` | MemSentry: A Framework for Detecting Persistent Memory Poisoning in Agentic AI (2026). |
| `Russinovich2024-Crescendo` | Great, Now Write an Article About That: The Crescendo Multi-Turn LLM Jailbreak Attack (2024). |
| `Sambo2026-Trust` | Trust inversion and its exploitation: A threat model of the Model Context Protocol for agentic AI (2026). |
| `Santos2023-Injections` | From Prompt Injections to SQL Injection Attacks: How Protected is Your LLM-Integrated Web Application? (2023). |
| `Shah2026-Auditing` | Securing and Auditing Long-Horizon LLM Agents: State-Transfer Auditing and Controls in the Agent Harness (2026). |
| `Shah2026-Logjack` | LogJack: Indirect Prompt Injection Through Cloud Logs Against LLM Debugging Agents (2026). |
| `Shaikh2025-Prompts` | From Prompts to Motors: Man-in-the-Middle Attacks on LLM-Enabled Vacuum Robots (2025). |
| `Shan2026-ClawGrip` | Don't Let the Claw Grip Your Hand: A Security Analysis and Defense Framework for OpenClaw (2026). |
| `Sharma2026-SMSR` | SMSR: Certified Defence Against Runtime Memory Poisoning in Persistent LLM Agent Systems (2026). |
| `Shavit2026-Least` | Least-Privilege Auditing of Agent Tool Calls with Intent Graphs and Reasoning-Guided Escalation (2026). |
| `Shi2024-Optimization` | Optimization-based Prompt Injection Attack to LLM-as-a-Judge (2024). |
| `Shi2025-ProgEnt` | Progent: Securing AI Agents with Privilege Control (2025). |
| `Shi2026-Think` | Think Twice Before You Act: Protecting LLM Agents Against Tool Description Poisoning via Isolated Planning (2026). |
| `Shifat2026-Enabled` | LLM-Enabled Open-Source Systems in the Wild: An Empirical Study of Vulnerabilities in GitHub Security ... (2026). |
| `Shumailov2026-Gitinject` | GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines (2026). |
| `Simoes2026-Design` | Design of a Security Framework for Multi-Agent Systems Based on Model Context Protocol in SOC Environments (2026). |
| `Song2026-Aligning` | Aligning Tool Descriptions and Implementations to Detect Prompt Injections in LLM Agents (2026). |
| `Srivastava2025-Memorygraft` | MemoryGraft: Persistent Compromise of LLM Agents via Poisoned Experience Retrieval (2025). |
| `Su2026-Never` | What If Prompt Injection Never Left? Exploring Cross-Session Stored Prompt Injection in Agentic Systems (2026). |
| `Suwansathit2026-Openclaw` | A Security Analysis of the OpenClaw AI Agent Framework (2026). |
| `Szlobodnyik2026-Feedback` | Feedback-Guided Prompt Injection Defense in Retrieval-Augmented Text-to-Cypher Generation (2026). |
| `Tan2026-Measuring` | Measuring Real-World Prompt Injection Attacks in LLM-based Resume Screening (2026). |
| `Tan2026-MemAudit` | MemAudit: Post-hoc Auditing of Poisoned Agent Memory via Causal Attribution and Structural Anomaly Detection (2026). |
| `Thienpreecha2026-Crackedpdfs` | CrackedPDFs: A Controlled Benchmark for Hidden Prompt Injection in PDFs (2026). |
| `Tortora2025-Experimental` | An Experimental Evaluation of Prompt Injection Attacks on LLM-Based Content Moderation Systems (2025). |
| `Trawicki2025-Bypassing` | Bypassing Prompt Injection and Jailbreak Detection in LLM Guardrails (2025). |
| `Triedman2025-Multi` | Multi-Agent Systems Execute Arbitrary Malicious Code (2025). |
| `Tsigkopoulos2026-Exploitation` | From Prompt Injection to Web Exploitation: Revisiting Classic Vulnerabilities in LLM-Integrated Applications (2026). |
| `Vadlamani2026-Browser` | BSM: A Browser-Resident Framework for Real-Time Detection of JavaScript API Abuse and Prompt Injection Attacks (2026). |
| `Vilches2025-Cybersecurity` | Cybersecurity AI: Hacking the AI Hackers via Prompt Injection (2025). |
| `Wallace2024` | The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions (2024). |
| `Wang2025-Agenttypo` | AgentTypo: Adaptive Typographic Prompt Injection Attacks against Black-box Multimodal Agents (2025). |
| `Wang2025-Manipulating` | Manipulating Multimodal Agents via Cross-Modal Prompt Injection (2025). |
| `Wang2025-SoK-LLMSupplyChain` | SoK: Understanding Vulnerabilities in the Large Language Model Supply Chain (2025). |
| `Wang2026-AWI` | Demystifying and Detecting Agentic Workflow Injection Vulnerabilities in GitHub Actions (2026). |
| `Wang2026-Aligning` | Aligning Provenance with Authorization: A Dual-Graph Defense for LLM Agents (2026). |
| `Wang2026-Devil` | Devil in the Lens: Analyzing and Defending Physical Prompt Injection Against Vision-Language Models on ... (2026). |
| `Wang2026-OpenClawSecurity` | Security of OpenClaw Agents: Fundamentals, Threats, and Countermeasures (2026). |
| `Wang2026-Runtime` | Runtime Policy Enforcement for MCP-Based LLM Agents (2026). |
| `Watson2026-Spec` | When the Spec Sheet Lies: Injection Attacks on LLM-Generated Compliance Artifacts (2026). |
| `Wei2023-Jailbroken` | Jailbroken: How Does LLM Safety Training Fail? (2023). |
| `Weng2026-NCS` | From Neural Intent to Cryptographic Authorization: Securing AI-Driven Enterprise Workflows (2026). |
| `Wirth2026-Trojan` | Trojan Horses in Recruiting: A Red-Teaming Case Study on Indirect Prompt Injection in Standard vs. Reasoning ... (2026). |
| `Witt2026-Camels` | Can CaMeLs Talk? Securing Multi-Agent Systems Against Indirect Prompt Injection Attacks (2026). |
| `Wu2024-NewEra` | A New Era in LLM Security: Exploring Security Concerns in Real-World LLM-based Systems (2024). |
| `Wu2025` | INSTRUCTIONAL SEGMENT EMBEDDING: IMPROVING LLM SAFETY WITH INSTRUCTION HIERARCHY (2025). |
| `Wu2025-Mailbox` | Your Mailbox Is Mine: Prompt Injection Attacks Against Real-World LLM Email Agents (2025). |
| `Xiao2025-Optimization` | OET: Optimization-based prompt injection Evaluation Toolkit (2025). |
| `Xie2025-Teaming` | Red-Teaming Coding Agents from a Tool-Invocation Perspective: An Empirical Security Assessment (2025). |
| `Xu2025-Exploring` | Exploring Typographic Visual Prompts Injection Threats in Cross-Modality Generation Models (2025). |
| `Xu2026-Context` | Context Contamination in LLM Analysis of Network Security Logs: Poison with Passive Prompt Injection and ... (2026). |
| `Xu2026-Reachability` | Reachability-Based Capability Confinement for LLM Agents under Indirect Prompt Injection (2026). |
| `Yang2025-Adversarial` | Adversarial prompt and fine-tuning attacks threaten medical large language models (2025). |
| `Yang2026-Approval` | From Approval to Abuse: Privilege Escalation Attacks on Harness-Protected Coding Agents (2026). |
| `Yang2026-Finvault` | FinVault: Benchmarking Financial Agent Safety in Execution-Grounded Environments (2026). |
| `Yeo2025-Multimodal` | Multimodal Prompt Injection Attacks: Risks and Defenses for Modern LLMs (2025). |
| `Yergattikar2026-Tool` | Securing the Tool Layer: A Threat Taxonomy and Runtime Defense Framework for Model Context Protocol ... (2026). |
| `Yocam2026-Defense` | Agentic AI Defense: Decode-Time Provenance Binding for MCP (2026). |
| `Zahra2026-Need` | Prompt Injection is All You Need: A Systemic Framework for Evaluating Healthcare Misinformation in LLMs (2026). |
| `Zaman2026-Risk` | Evaluating Prompt Injection Risk and Guardrails in LLM-Enabled Home IoT Assistants (2026). |
| `Zeeshan2025-Chameleon` | Chameleon: Adaptive Adversarial Agents for Scaling-Based Visual Prompt Injection in Multimodal AI Systems (2025). |
| `Zhan2024-InjecAgent` | INJECAGENT: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents (2024). |
| `Zhang2023-PromptExtraction` | Effective Prompt Extraction from Language Models (2023). |
| `Zhang2024-Integrated` | A Study on Prompt Injection Attack Against LLM-Integrated Mobile Robotic Systems (2024). |
| `Zhang2025-Bench` | MCP Security Bench (MSB): Benchmarking Attacks Against Model Context Protocol in LLM Agents (2025). |
| `Zhang2025-Shell` | "Your AI, My Shell": Demystifying Prompt Injection Attacks on Agentic AI Coding Editors (2025). |
| `Zhang2026-DenialOfWallet` | Persistent Billable State: Denial-of-Wallet Attacks and Defenses in Tool-Calling LLM Agents (2026). |
| `Zhang2026-Indirect` | Indirect Prompt Injection in the Wild: An Empirical Study of Prevalence, Techniques, and Objectives (2026). |
| `Zhong2026-YoloFS` | Don't Let AI Agents YOLO Your Files: Information and Control in Agent-Native Filesystems (2026). |
| `Zhou2026-BeyondMaxTokens` | Beyond Max Tokens: Stealthy Resource Amplification via Tool Calling Chains in LLM Agents (2026). |
| `Zhou2026-Shield` | From Shield to Target: Denial-of-Service Attacks on LLM-Based Agent Guardrails (2026). |
| `Zhou2026-Told` | You Told Me to Do It: Measuring Instructional Text-induced Private Data Leakage in LLM Agents (2026). |
| `Zhu2026-CIPR` | Beyond the Payload: How User Invocation Shapes Coding Agent Vulnerability to Repository Poisoning (2026). |
| `Zou2023-GCG` | Universal and Transferable Adversarial Attacks on Aligned Language Models (2023). |
| `Zou2025-PoisonedRAG` | PoisonedRAG: Knowledge Corruption Attacks to Retrieval-Augmented Generation of Large Language Models (2025). |
| `Zverev2025-Aside` | ASIDE: Architectural Separation of Instructions and Data in Language Models (2025). |
<!-- papers:end -->
