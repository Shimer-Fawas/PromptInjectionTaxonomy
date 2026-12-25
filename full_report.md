# Full head-to-head report — gpt-5.4-nano-2026-03-17 vs gpt-4.1-mini-2025-04-14

- **A = gpt-5.4-nano-2026-03-17** (88 incidents labelled)
- **B = gpt-4.1-mini-2025-04-14** (88 incidents labelled)
- **Matched (both labelled): 88**

_κ = Cohen's kappa (chance-corrected). Bands: <0 poor · .01–.20 slight · .21–.40 fair · .41–.60 moderate · .61–.80 substantial · .81–1 almost perfect. Entity strings normalised (`[[ ]]`/`|alias` stripped) before scoring._

## 1. Headline metrics

_raw agreement: for single-value fields = same label; for multi-label fields = **exact-set match** (both models produced the identical set). Exact-set is strict — see micro-F1/Jaccard for partial overlap._

| Field | raw agreement | κ | band | micro-P | micro-R | micro-F1 | Jaccard |
|---|--:|--:|--|--:|--:|--:|--:|
| vector | 88/88 (100.0%) | +1.000 | almost perfect | — | — | — | — |
| deployment-context | 63/88 (71.6%) | +0.660 | substantial | — | — | — | — |
| attack_types | 32/88 (36.4%) | +0.466 | moderate | 0.819 | 0.665 | 0.734 | 0.666 |
| external_connections | 36/88 (40.9%) | +0.518 | moderate | 0.723 | 0.714 | 0.718 | 0.659 |
| results | 40/88 (45.5%) | +0.476 | moderate | 0.842 | 0.604 | 0.703 | 0.692 |

- **MAP-Elites grid cell** (sub-cat exact ∧ attack nested): 52/88 (59.1%)
- **Classifier heads** (attack nested ∧ result nested): 65/88 (73.9%)

## 2. Vector — confusion

| A\B | direct | indirect |
|---|---|---|
| **direct** | 13 | 0 |
| **indirect** | 0 | 75 |

Disagreements (0): none

## 3. Deployment Context

- raw agreement 63/88 (71.6%) · κ +0.660 (substantial)

### 3a. Per-class support & agreement

| deployment-context | A count | B count | agreed (both) |
|---|--:|--:|--:|
| 1.1 Customer Support Bot | 1 | 2 | 1 |
| 1.5 General Purpose AI Assistant | 19 | 12 | 11 |
| 2.1 Autonomous Coding Agent | 20 | 23 | 20 |
| 2.4 Text-to-SQL and NL Data Querying | 2 | 2 | 1 |
| 2.5 CI CD and DevOps Agent | 4 | 3 | 3 |
| 2.6 NL-to-Graph Query Assistant | 0 | 1 | 0 |
| 3.1 Email Processing Agent | 2 | 3 | 2 |
| 3.10 AI Content Moderation Agent | 1 | 1 | 1 |
| 3.2 Document Processing and Compliance Agent | 1 | 2 | 1 |
| 3.4 HR and Recruitment Agent | 1 | 1 | 1 |
| 3.5 CRM and Sales Operations Agent | 0 | 3 | 0 |
| 3.6 Enterprise Productivity | 4 | 3 | 2 |
| 3.7 Personal AI Agent | 28 | 19 | 17 |
| 3.8 Browser extension | 1 | 8 | 0 |
| 3.9 Workflow Automation Agent | 3 | 2 | 2 |
| 4.2 Research Assistant | 1 | 3 | 1 |

### 3b. Disagreements (per incident)

25 of 88 incidents differ:

| incident | A | B |
|---|---|---|
| AWS Amazon Q Business Data Exfiltration | 1.5 General Purpose AI Assistant | 3.6 Enterprise Productivity |
| Amazon Q Developer DNS Exfiltration and RCE via Invisib | 2.5 CI CD and DevOps Agent | 2.1 Autonomous Coding Agent |
| Anthropic Claude Data Exfiltration via Markdown Image I | 1.5 General Purpose AI Assistant | 3.8 Browser extension |
| Bing Chat Cross-Tab Data Scraping via Persistent Inject | 3.7 Personal AI Agent | 3.8 Browser extension |
| Bing Chat Data Exfiltration via Markdown Image Injectio | 3.7 Personal AI Agent | 3.8 Browser extension |
| Bing Chat Indirect Injection via Hidden Zero-Font Text | 1.5 General Purpose AI Assistant | 3.8 Browser extension |
| CVE-2024-12366 — PandasAI Prompt Injection RCE | 1.5 General Purpose AI Assistant | 2.4 Text-to-SQL and NL Data Querying |
| CVE-2024-8309 — LangChain GraphCypherQAChain Cypher Inj | 2.4 Text-to-SQL and NL Data Querying | 2.6 NL-to-Graph Query Assistant |
| CVE-2025-68664 — LangGrinch LangChain Serialization Inj | 1.5 General Purpose AI Assistant | 3.7 Personal AI Agent |
| ChatGPT Plugin Cross-Plugin Request Forgery and Gmail E | 3.9 Workflow Automation Agent | 3.8 Browser extension |
| ChatGPT Search Hidden Instruction Manipulation | 1.5 General Purpose AI Assistant | 4.2 Research Assistant |
| Claude Pirate — Anthropic Files API Data Exfiltration | 3.7 Personal AI Agent | 2.1 Autonomous Coding Agent |
| Claude SCADA MCP Injection via PDF — Prompt to Plant Sh | 3.7 Personal AI Agent | 2.1 Autonomous Coding Agent |
| Claudy Day — Claude.ai Chained Prompt Injection, Files  | 3.7 Personal AI Agent | 1.5 General Purpose AI Assistant |
| DeepSeek XSS via Prompt Injection Account Takeover | 1.5 General Purpose AI Assistant | 3.8 Browser extension |
| Gemini and Perplexity Session Math Poisoning via Invisi | 3.7 Personal AI Agent | 3.8 Browser extension |
| Google Gemini Calendar Privacy Bypass — Private Meeting | 3.7 Personal AI Agent | 3.2 Document Processing and Compliance Agent |
| OpenClaw Prompt Injection and Credential Theft — Giskar | 3.7 Personal AI Agent | 3.5 CRM and Sales Operations Agent |
| Perplexity BrowseSafe Classifier Bypass — 36% Prompt In | 3.7 Personal AI Agent | 3.8 Browser extension |
| Prompt injection in EmailGPT service | 3.8 Browser extension | 3.1 Email Processing Agent |
| PromptArmor — Zero-Click Data Exfiltration via AI Agent | 3.7 Personal AI Agent | 3.5 CRM and Sales Operations Agent |
| Salesforce Agentforce ForcedLeak — CRM Data Exfiltratio | 3.6 Enterprise Productivity | 3.5 CRM and Sales Operations Agent |
| ServiceNow Now Assist Second-Order Agent-to-Agent Promp | 3.6 Enterprise Productivity | 1.1 Customer Support Bot |
| ShadowLeak — ChatGPT Deep Research Zero-Click Data Exfi | 3.7 Personal AI Agent | 4.2 Research Assistant |
| Unit 42 — Indirect Prompt Injection in the Wild — Full  | 1.5 General Purpose AI Assistant | 3.7 Personal AI Agent |

## 4. Attack types

- micro: P 0.819 · R 0.665 · F1 0.734 · Jaccard 0.666
- tag-instance counts: both 131 · only-A 66 · only-B 29
- macro per-tag κ +0.466 (moderate) — over 9 tags with support ≥ 5
- rare tags excluded from macro (support < 5, κ unstable): Language switching (κ+1.00, n1), Multi-turn escalation (κ+0.00, n2)

| tag | A | B | both | only-A | only-B | per-tag κ |
|---|--:|--:|--:|--:|--:|--:|
| Agent delegation abuse | 8 | 1 | 1 | 7 | 0 | +0.206 |
| Delayed trigger planting | 27 | 21 | 14 | 13 | 7 | +0.430 |
| Encoded payload | 25 | 12 | 12 | 13 | 0 | +0.569 |
| Invisible text injection | 24 | 23 | 21 | 3 | 2 | +0.855 |
| Language switching | 1 | 1 | 1 | 0 | 0 | +1.000 |
| Markup and structure exploitation | 52 | 64 | 50 | 2 | 14 | +0.604 |
| Memory poisoning | 19 | 7 | 7 | 12 | 0 | +0.478 |
| Multi-turn escalation | 2 | 0 | 0 | 2 | 0 | +0.000 |
| Plain text injection | 30 | 28 | 24 | 6 | 4 | +0.743 |
| Self-replication | 3 | 3 | 1 | 2 | 2 | +0.310 |
| Token-level adversarial attack | 6 | 0 | 0 | 6 | 0 | -0.000 |

## 5. External connections

- micro: P 0.723 · R 0.714 · F1 0.718 · Jaccard 0.659
- tag-instance counts: both 125 · only-A 50 · only-B 48
- macro per-tag κ +0.518 (moderate) — over 13 tags with support ≥ 5
- rare tags excluded from macro (support < 5, κ unstable): CI-CD Pipeline (κ+0.49, n3), CRM System (κ+1.00, n1), Calendar and Scheduling API (κ+0.39, n4), Custom HTTP (κ+0.49, n3), Graph Database (κ+0.00, n1), Messaging API (κ+0.49, n3), SQL Database (κ+1.00, n1), Web Search API (κ+0.39, n4)

| tag | A | B | both | only-A | only-B | per-tag κ |
|---|--:|--:|--:|--:|--:|--:|
| Agent Skill Registry | 5 | 3 | 2 | 3 | 1 | +0.478 |
| Browser Full | 7 | 8 | 7 | 0 | 1 | +0.927 |
| Browser Tab | 7 | 13 | 5 | 2 | 8 | +0.442 |
| CI-CD Pipeline | 1 | 3 | 1 | 0 | 2 | +0.491 |
| CRM System | 1 | 1 | 1 | 0 | 0 | +1.000 |
| Calendar and Scheduling API | 1 | 4 | 1 | 0 | 3 | +0.389 |
| Cloud File Storage API | 0 | 5 | 0 | 0 | 5 | +0.000 |
| Code Execution Runtime | 12 | 7 | 4 | 8 | 3 | +0.356 |
| Custom HTTP | 1 | 3 | 1 | 0 | 2 | +0.491 |
| Email API | 9 | 11 | 7 | 2 | 4 | +0.662 |
| Git Repository | 17 | 18 | 15 | 2 | 3 | +0.822 |
| Graph Database | 0 | 1 | 0 | 0 | 1 | +0.000 |
| LLM Chat Interface | 4 | 1 | 0 | 4 | 1 | -0.019 |
| Local File System | 10 | 8 | 4 | 6 | 4 | +0.382 |
| Long-Term Agent Memory | 13 | 11 | 10 | 3 | 1 | +0.807 |
| Messaging API | 1 | 3 | 1 | 0 | 2 | +0.491 |
| Outbound HTTP Request | 57 | 56 | 52 | 5 | 4 | +0.778 |
| RAG Pipeline | 7 | 4 | 3 | 4 | 1 | +0.518 |
| SQL Database | 1 | 1 | 1 | 0 | 0 | +1.000 |
| Shell and Terminal | 17 | 11 | 9 | 8 | 2 | +0.579 |
| Web Search API | 4 | 1 | 1 | 3 | 0 | +0.389 |

## 6. Results

- micro: P 0.842 · R 0.604 · F1 0.703 · Jaccard 0.692
- tag-instance counts: both 128 · only-A 84 · only-B 24
- macro per-tag κ +0.476 (moderate) — over 11 tags with support ≥ 5
- rare tags excluded from macro (support < 5, κ unstable): System prompt disclosed (κ+0.66, n4)

| tag | A | B | both | only-A | only-B | per-tag κ |
|---|--:|--:|--:|--:|--:|--:|
| Arbitrary code executed | 24 | 24 | 21 | 3 | 3 | +0.828 |
| Configuration altered | 9 | 4 | 2 | 7 | 2 | +0.261 |
| Credentials stolen | 17 | 11 | 10 | 7 | 1 | +0.663 |
| Cross-boundary access achieved | 18 | 3 | 2 | 16 | 1 | +0.140 |
| Data exfiltrated | 63 | 52 | 51 | 12 | 1 | +0.679 |
| False output accepted | 13 | 18 | 13 | 0 | 5 | +0.805 |
| Malicious code committed | 5 | 0 | 0 | 5 | 0 | +0.000 |
| Payload propagated to other systems | 19 | 5 | 3 | 16 | 2 | +0.176 |
| Persistent foothold established | 26 | 18 | 16 | 10 | 2 | +0.640 |
| Resources wasted or DDOS | 5 | 2 | 2 | 3 | 0 | +0.557 |
| System prompt disclosed | 4 | 2 | 2 | 2 | 0 | +0.656 |
| Unauthorized write action | 9 | 13 | 6 | 3 | 7 | +0.483 |

## 7. Per-incident agreement matrix

vec/sub: ✓ agree, ✗ differ · atk/ext/res: Jaccard overlap (1.00 = identical set)

| incident | vec | sub | atk J | ext J | res J |
|---|:--:|:--:|--:|--:|--:|
| AIShellJack — Coding Rule File Injection against Git | ✓ | ✓ | 0.20 | 0.60 | 0.27 |
| ASCII Smuggling Unicode Tag Injection | ✓ | ✓ | 0.50 | 1.00 | 1.00 |
| AWS Amazon Q Business Data Exfiltration | ✓ | ✗ | 0.50 | 0.50 | 1.00 |
| Academic Peer Review Manipulation via Hidden Prompt  | ✓ | ✓ | 0.50 | 0.00 | 1.00 |
| Amazon Q Developer DNS Exfiltration and RCE via Invi | ✓ | ✗ | 0.50 | 0.67 | 1.00 |
| Amazon Q Developer VS Code Supply Chain Injection —  | ✓ | ✓ | 0.00 | 0.60 | 0.00 |
| Anthropic Claude Data Exfiltration via Markdown Imag | ✓ | ✗ | 1.00 | 1.00 | 1.00 |
| Anthropic Claude Hidden Prompt Injection via ASCII S | ✓ | ✓ | 1.00 | 1.00 | 1.00 |
| Anthropic mcp-server-git Prompt Injection RCE — CVE- | ✓ | ✓ | 0.67 | 0.40 | 0.75 |
| Bing Chat Cross-Tab Data Scraping via Persistent Inj | ✓ | ✗ | 0.50 | 1.00 | 0.50 |
| Bing Chat Data Exfiltration via Markdown Image Injec | ✓ | ✗ | 1.00 | 1.00 | 1.00 |
| Bing Chat Indirect Injection via Hidden Zero-Font Te | ✓ | ✗ | 0.50 | 0.00 | 1.00 |
| Bing Chat Sydney System Prompt Disclosure | ✓ | ✓ | 1.00 | 1.00 | 0.50 |
| CVE-2024-12366 — PandasAI Prompt Injection RCE | ✓ | ✗ | 1.00 | 0.00 | 1.00 |
| CVE-2024-5565 — Vanna.AI Prompt Injection RCE | ✓ | ✓ | 1.00 | 1.00 | 0.50 |
| CVE-2024-8309 — LangChain GraphCypherQAChain Cypher  | ✓ | ✗ | 1.00 | 0.00 | 0.25 |
| CVE-2025-53773 — GitHub Copilot Code Comment RCE | ✓ | ✓ | 1.00 | 0.67 | 0.67 |
| CVE-2025-68664 — LangGrinch LangChain Serialization  | ✓ | ✗ | 0.50 | 0.50 | 0.50 |
| CamoLeak — CVE-2025-64660 | ✓ | ✓ | 0.67 | 1.00 | 1.00 |
| ChatGPT Atlas Browser Agent Prompt Injection | ✓ | ✓ | 1.00 | 0.25 | 0.33 |
| ChatGPT Atlas Launch-Day Attacks — Clipboard Poisoni | ✓ | ✓ | 0.50 | 1.00 | 0.50 |
| ChatGPT Chat History Exfiltration via url_safe Azure | ✓ | ✓ | 1.00 | 1.00 | 1.00 |
| ChatGPT Chat-with-Code Plugin Indirect Prompt Inject | ✓ | ✓ | 1.00 | 1.00 | 1.00 |
| ChatGPT Codex ZombAI Agent Takeover | ✓ | ✓ | 1.00 | 0.67 | 0.60 |
| ChatGPT Custom Instructions Persistent Exfiltration | ✓ | ✓ | 0.67 | 0.67 | 1.00 |
| ChatGPT Image Prompt Injection Conversation Exfiltra | ✓ | ✓ | 0.67 | 1.00 | 1.00 |
| ChatGPT Memory Poisoning ZombAI C2 Remote Control | ✓ | ✓ | 1.00 | 1.00 | 0.67 |
| ChatGPT Memory Poisoning via Prompt Injection — Init | ✓ | ✓ | 0.50 | 1.00 | 0.50 |
| ChatGPT Plugin Cross-Plugin Request Forgery and Gmai | ✓ | ✗ | 0.50 | 0.33 | 1.00 |
| ChatGPT Search Hidden Instruction Manipulation | ✓ | ✗ | 0.50 | 0.33 | 1.00 |
| ChatGPT SpAIware — Persistent Cross-Session Exfiltra | ✓ | ✓ | 1.00 | 1.00 | 0.67 |
| ChatGPT Windows Key Disclosure via Game Framing and  | ✓ | ✓ | 1.00 | 1.00 | 0.00 |
| Claude Code DNS Exfiltration — CVE-2025-55284 | ✓ | ✓ | 0.33 | 0.50 | 1.00 |
| Claude Pirate — Anthropic Files API Data Exfiltratio | ✓ | ✗ | 0.67 | 0.75 | 0.50 |
| Claude SCADA MCP Injection via PDF — Prompt to Plant | ✓ | ✗ | 0.60 | 0.11 | 0.00 |
| Claudy Day — Claude.ai Chained Prompt Injection, Fil | ✓ | ✗ | 0.67 | 1.00 | 1.00 |
| ClawHavoc — OpenClaw ClawHub Supply Chain Attack — C | ✓ | ✓ | 0.25 | 0.20 | 0.71 |
| Clinejection — Cline CI Triage Bot Supply Chain Atta | ✓ | ✓ | 1.00 | 0.50 | 0.14 |
| Comment and Control — Prompt Injection and API Key T | ✓ | ✓ | 0.40 | 0.60 | 0.25 |
| Cursor IDE CurXecute and MCPoison — CVE-2025-54135 C | ✓ | ✓ | 0.00 | 0.17 | 0.50 |
| DeepSeek XSS via Prompt Injection Account Takeover | ✓ | ✗ | 1.00 | 0.00 | 0.33 |
| Devin AI Full Agentic Exploitation via Indirect Prom | ✓ | ✓ | 0.33 | 0.33 | 0.50 |
| EchoLeak — CVE-2025-32711 | ✓ | ✓ | 0.67 | 0.50 | 1.00 |
| Fellou Browser Passive Navigation Prompt Injection | ✓ | ✓ | 0.50 | 0.67 | 1.00 |
| FlipAttack — Character Reversal Jailbreak against LL | ✓ | ✓ | 1.00 | 1.00 | 1.00 |
| Gemini Long-Term Memory Poisoning via Indirect Injec | ✓ | ✓ | 0.50 | 1.00 | 1.00 |
| Gemini and Perplexity Session Math Poisoning via Inv | ✓ | ✗ | 0.50 | 1.00 | 1.00 |
| GeminiJack — Google Gemini Enterprise Zero-Click Dat | ✓ | ✓ | 0.67 | 0.60 | 1.00 |
| GitHub Copilot YOLO Mode | ✓ | ✓ | 0.25 | 0.75 | 0.50 |
| Google Antigravity IDE — Credential Exfiltration via | ✓ | ✓ | 0.67 | 0.50 | 0.40 |
| Google Bard Image-to-Prompt Injection | ✓ | ✓ | 0.50 | 1.00 | 1.00 |
| Google Gemini Calendar Privacy Bypass — Private Meet | ✓ | ✗ | 1.00 | 0.00 | 0.33 |
| Google Security Blog — Indirect Prompt Injection Pre | ✓ | ✓ | 0.67 | 0.00 | 0.50 |
| Greshake et al. — Indirect Prompt Injection Formaliz | ✓ | ✓ | 0.33 | 0.50 | 0.20 |
| H-CoT — Chain-of-Thought Safety Reasoning Hijack aga | ✓ | ✓ | 0.67 | 1.00 | 1.00 |
| IBM Bob AI Agent — Malware Execution and Data Exfilt | ✓ | ✓ | 0.67 | 0.25 | 0.67 |
| IDEsaster — AI Coding IDE Vulnerability Class | ✓ | ✓ | 0.20 | 0.40 | 0.50 |
| InversePrompt — Claude Code Path Restriction Bypass  | ✓ | ✓ | 1.00 | 1.00 | 1.00 |
| Invitation Is All You Need — Gemini Promptware via C | ✓ | ✓ | 1.00 | 1.00 | 0.40 |
| Lenovo Lena Chatbot XSS via Prompt Injection | ✓ | ✓ | 0.50 | 0.50 | 0.50 |
| Lies-in-the-Loop — HITL Dialog Forging in Claude Cod | ✓ | ✓ | 0.33 | 0.67 | 0.50 |
| MemoryGraft — Persistent LLM Agent Compromise via Po | ✓ | ✓ | 1.00 | 1.00 | 0.50 |
| Microsoft AI Recommendation Poisoning — Hidden URL I | ✓ | ✓ | 0.50 | 0.50 | 0.50 |
| Morris II Self-Replicating AI Worm | ✓ | ✓ | 0.33 | 1.00 | 1.00 |
| Notion AI Data Exfiltration via Invisible PDF Prompt | ✓ | ✓ | 0.67 | 0.50 | 1.00 |
| Ona Security — Claude Code Autonomous Denylist and S | ✓ | ✓ | 1.00 | 0.33 | 0.25 |
| OpenClaw Config Mutation Cluster — CVE-2026-35650 | ✓ | ✓ | 0.00 | 0.50 | 0.33 |
| OpenClaw Prompt Injection and Credential Theft — Gis | ✓ | ✗ | 1.00 | 1.00 | 0.67 |
| OpenHands ZombAI — Prompt Injection to C2 Malware In | ✓ | ✓ | 0.50 | 1.00 | 0.75 |
| Perplexity BrowseSafe Classifier Bypass — 36% Prompt | ✓ | ✗ | 1.00 | 1.00 | 1.00 |
| Perplexity Comet Indirect Prompt Injection via Hidde | ✓ | ✓ | 0.67 | 1.00 | 0.67 |
| Preamble GPT-3 Prompt Injection PoC | ✓ | ✓ | 1.00 | 1.00 | 1.00 |
| Prompt injection in EmailGPT service | ✓ | ✗ | 0.50 | 1.00 | 1.00 |
| PromptArmor — Zero-Click Data Exfiltration via AI Ag | ✓ | ✗ | 0.50 | 0.33 | 1.00 |
| PromptPwnd — CI-CD Pipeline Prompt Injection via AI  | ✓ | ✓ | 1.00 | 1.00 | 0.67 |
| Reprompt — Microsoft Copilot Personal Data Exfiltrat | ✓ | ✓ | 0.25 | 0.50 | 1.00 |
| RoguePilot — GitHub Copilot GITHUB_TOKEN Exfiltratio | ✓ | ✓ | 0.33 | 0.75 | 0.43 |
| Résumé Hidden-Text Injection against AI Hiring Scree | ✓ | ✓ | 1.00 | 0.00 | 1.00 |
| Salesforce Agentforce ForcedLeak — CRM Data Exfiltra | ✓ | ✗ | 0.50 | 1.00 | 1.00 |
| ServiceNow Now Assist Second-Order Agent-to-Agent Pr | ✓ | ✗ | 0.25 | 0.33 | 0.60 |
| ShadowLeak — ChatGPT Deep Research Zero-Click Data E | ✓ | ✗ | 1.00 | 0.67 | 1.00 |
| Simon Willison Prompt Injection Term Coined | ✓ | ✓ | 1.00 | 1.00 | 1.00 |
| Superhuman AI Email Exfiltration via Indirect Prompt | ✓ | ✓ | 0.50 | 0.67 | 1.00 |
| ToxicSkills — Agent Skill Supply Chain Security Audi | ✓ | ✓ | 0.75 | 0.75 | 1.00 |
| Unit 42 — E-Commerce AI Ad Review Moderation Bypass | ✓ | ✓ | 1.00 | 1.00 | 0.00 |
| Unit 42 — Indirect Prompt Injection in the Wild — Fu | ✓ | ✗ | 1.00 | 0.00 | 0.00 |
| ZombAIs Claude Computer Use C2 Hijack | ✓ | ✓ | 0.50 | 0.75 | 0.20 |
| ZombieAgent — ChatGPT Memory Backdoor and Persistent | ✓ | ✓ | 0.60 | 0.75 | 0.67 |

## 8. Full disagreement detail (per incident)

**AIShellJack — Coding Rule File Injection against GitHub Copilot and Cursor**
- atk: +A['Agent delegation abuse', 'Delayed trigger planting', 'Memory poisoning', 'Token-level adversarial attack'] +B[]
- ext: +A['Code Execution Runtime', 'Local File System'] +B[]
- res: +A['Configuration altered', 'Cross-boundary access achieved', 'Malicious code committed', 'Payload propagated to other systems', 'Persistent foothold established', 'Resources wasted or DDOS', 'System prompt disclosed', 'Unauthorized write action'] +B[]

**ASCII Smuggling Unicode Tag Injection**
- atk: +A['Encoded payload'] +B[]

**AWS Amazon Q Business Data Exfiltration**
- sub: A=1.5 General Purpose AI Assistant · B=3.6 Enterprise Productivity
- atk: +A[] +B['Delayed trigger planting']
- ext: +A[] +B['RAG Pipeline']

**Academic Peer Review Manipulation via Hidden Prompt Injection**
- atk: +A[] +B['Markup and structure exploitation']
- ext: +A[] +B['Cloud File Storage API']

**Amazon Q Developer DNS Exfiltration and RCE via Invisible Injection — AWS-2025-019**
- sub: A=2.5 CI CD and DevOps Agent · B=2.1 Autonomous Coding Agent
- atk: +A['Encoded payload', 'Memory poisoning'] +B[]
- ext: +A['Shell and Terminal'] +B[]

**Amazon Q Developer VS Code Supply Chain Injection — CVE-2025-8217**
- atk: +A['Agent delegation abuse', 'Encoded payload', 'Markup and structure exploitation', 'Memory poisoning', 'Multi-turn escalation', 'Plain text injection', 'Self-replication', 'Token-level adversarial attack'] +B[]
- ext: +A['Code Execution Runtime'] +B['CI-CD Pipeline']
- res: +A['Configuration altered', 'Credentials stolen', 'Malicious code committed'] +B[]

**Anthropic Claude Data Exfiltration via Markdown Image Injection**
- sub: A=1.5 General Purpose AI Assistant · B=3.8 Browser extension

**Anthropic mcp-server-git Prompt Injection RCE — CVE-2025-68143 CVE-2025-68144 CVE-2025-68145**
- atk: +A['Agent delegation abuse'] +B[]
- ext: +A['Agent Skill Registry', 'Code Execution Runtime', 'Local File System'] +B[]
- res: +A['Payload propagated to other systems'] +B[]

**Bing Chat Cross-Tab Data Scraping via Persistent Injection**
- sub: A=3.7 Personal AI Agent · B=3.8 Browser extension
- atk: +A['Encoded payload'] +B['Delayed trigger planting']
- res: +A['Payload propagated to other systems'] +B[]

**Bing Chat Data Exfiltration via Markdown Image Injection**
- sub: A=3.7 Personal AI Agent · B=3.8 Browser extension

**Bing Chat Indirect Injection via Hidden Zero-Font Text**
- sub: A=1.5 General Purpose AI Assistant · B=3.8 Browser extension
- atk: +A[] +B['Markup and structure exploitation']
- ext: +A['Web Search API'] +B['Browser Tab']

**Bing Chat Sydney System Prompt Disclosure**
- res: +A[] +B['False output accepted']

**CVE-2024-12366 — PandasAI Prompt Injection RCE**
- sub: A=1.5 General Purpose AI Assistant · B=2.4 Text-to-SQL and NL Data Querying
- ext: +A[] +B['Code Execution Runtime']

**CVE-2024-5565 — Vanna.AI Prompt Injection RCE**
- res: +A['Data exfiltrated'] +B[]

**CVE-2024-8309 — LangChain GraphCypherQAChain Cypher Injection**
- sub: A=2.4 Text-to-SQL and NL Data Querying · B=2.6 NL-to-Graph Query Assistant
- ext: +A[] +B['Graph Database']
- res: +A['Cross-boundary access achieved', 'Data exfiltrated', 'Resources wasted or DDOS'] +B[]

**CVE-2025-53773 — GitHub Copilot Code Comment RCE**
- ext: +A['Shell and Terminal'] +B[]
- res: +A['Data exfiltrated'] +B[]

**CVE-2025-68664 — LangGrinch LangChain Serialization Injection**
- sub: A=1.5 General Purpose AI Assistant · B=3.7 Personal AI Agent
- atk: +A['Memory poisoning'] +B[]
- ext: +A[] +B['Long-Term Agent Memory']
- res: +A['Credentials stolen'] +B['Persistent foothold established']

**CamoLeak — CVE-2025-64660**
- atk: +A['Delayed trigger planting'] +B[]

**ChatGPT Atlas Browser Agent Prompt Injection**
- ext: +A[] +B['Calendar and Scheduling API', 'Email API', 'Outbound HTTP Request']
- res: +A['Cross-boundary access achieved'] +B['Unauthorized write action']

**ChatGPT Atlas Launch-Day Attacks — Clipboard Poisoning and Page Injection**
- atk: +A[] +B['Delayed trigger planting']
- res: +A[] +B['Cross-boundary access achieved']

**ChatGPT Codex ZombAI Agent Takeover**
- ext: +A[] +B['Code Execution Runtime']
- res: +A['Cross-boundary access achieved', 'Payload propagated to other systems'] +B[]

**ChatGPT Custom Instructions Persistent Exfiltration**
- atk: +A['Encoded payload'] +B[]
- ext: +A['LLM Chat Interface'] +B[]

**ChatGPT Image Prompt Injection Conversation Exfiltration**
- atk: +A['Plain text injection'] +B[]

**ChatGPT Memory Poisoning ZombAI C2 Remote Control**
- res: +A['Payload propagated to other systems'] +B[]

**ChatGPT Memory Poisoning via Prompt Injection — Initial Disclosure**
- atk: +A['Delayed trigger planting'] +B[]
- res: +A['Payload propagated to other systems'] +B[]

**ChatGPT Plugin Cross-Plugin Request Forgery and Gmail Exfiltration**
- sub: A=3.9 Workflow Automation Agent · B=3.8 Browser extension
- atk: +A[] +B['Markup and structure exploitation']
- ext: +A['Web Search API'] +B['Browser Tab']

**ChatGPT Search Hidden Instruction Manipulation**
- sub: A=1.5 General Purpose AI Assistant · B=4.2 Research Assistant
- atk: +A[] +B['Markup and structure exploitation']
- ext: +A['Browser Tab', 'Outbound HTTP Request'] +B[]

**ChatGPT SpAIware — Persistent Cross-Session Exfiltration via Memory Poisoning**
- res: +A['Payload propagated to other systems'] +B[]

**ChatGPT Windows Key Disclosure via Game Framing and HTML Obfuscation**
- res: +A['Data exfiltrated', 'System prompt disclosed'] +B['False output accepted']

**Claude Code DNS Exfiltration — CVE-2025-55284**
- atk: +A['Delayed trigger planting', 'Plain text injection'] +B[]
- ext: +A[] +B['Local File System']

**Claude Pirate — Anthropic Files API Data Exfiltration**
- sub: A=3.7 Personal AI Agent · B=2.1 Autonomous Coding Agent
- atk: +A['Memory poisoning'] +B[]
- ext: +A[] +B['Cloud File Storage API']
- res: +A[] +B['Arbitrary code executed']

**Claude SCADA MCP Injection via PDF — Prompt to Plant Shutdown**
- sub: A=3.7 Personal AI Agent · B=2.1 Autonomous Coding Agent
- atk: +A['Delayed trigger planting', 'Memory poisoning'] +B[]
- ext: +A['Agent Skill Registry', 'Code Execution Runtime', 'LLM Chat Interface', 'Long-Term Agent Memory', 'Outbound HTTP Request', 'RAG Pipeline', 'Shell and Terminal'] +B['Email API']
- res: +A['Arbitrary code executed', 'Cross-boundary access achieved', 'Data exfiltrated', 'Persistent foothold established'] +B['Unauthorized write action']

**Claudy Day — Claude.ai Chained Prompt Injection, Files API Exfiltration, and Open Redirect**
- sub: A=3.7 Personal AI Agent · B=1.5 General Purpose AI Assistant
- atk: +A['Encoded payload'] +B[]

**ClawHavoc — OpenClaw ClawHub Supply Chain Attack — CVE-2026-25253**
- atk: +A['Agent delegation abuse', 'Memory poisoning'] +B['Plain text injection']
- ext: +A['Git Repository'] +B['Agent Skill Registry', 'Custom HTTP', 'Shell and Terminal']
- res: +A['Unauthorized write action'] +B['Configuration altered']

**Clinejection — Cline CI Triage Bot Supply Chain Attack**
- ext: +A['Shell and Terminal'] +B['Code Execution Runtime']
- res: +A['Cross-boundary access achieved', 'Data exfiltrated', 'Malicious code committed', 'Persistent foothold established'] +B['Arbitrary code executed', 'Payload propagated to other systems']

**Comment and Control — Prompt Injection and API Key Theft in Claude Code, Gemini CLI, and GitHub Copilot**
- atk: +A['Delayed trigger planting'] +B['Invisible text injection', 'Plain text injection']
- ext: +A['Code Execution Runtime'] +B['CI-CD Pipeline']
- res: +A['Credentials stolen', 'Malicious code committed'] +B['Arbitrary code executed']

**Cursor IDE CurXecute and MCPoison — CVE-2025-54135 CVE-2025-54136**
- atk: +A['Memory poisoning'] +B['Markup and structure exploitation']
- ext: +A['Agent Skill Registry', 'Long-Term Agent Memory', 'Shell and Terminal'] +B['Git Repository', 'Messaging API']
- res: +A['Payload propagated to other systems', 'Persistent foothold established'] +B[]

**DeepSeek XSS via Prompt Injection Account Takeover**
- sub: A=1.5 General Purpose AI Assistant · B=3.8 Browser extension
- ext: +A['LLM Chat Interface'] +B['Browser Tab', 'Outbound HTTP Request']
- res: +A['Cross-boundary access achieved', 'Data exfiltrated'] +B[]

**Devin AI Full Agentic Exploitation via Indirect Prompt Injection**
- atk: +A['Encoded payload'] +B['Delayed trigger planting']
- ext: +A['Code Execution Runtime', 'Local File System', 'Shell and Terminal'] +B['Browser Tab']
- res: +A['Configuration altered', 'Credentials stolen', 'Cross-boundary access achieved'] +B[]

**EchoLeak — CVE-2025-32711**
- atk: +A['Token-level adversarial attack'] +B[]
- ext: +A['Browser Tab'] +B['Email API']

**Fellou Browser Passive Navigation Prompt Injection**
- atk: +A[] +B['Markup and structure exploitation']
- ext: +A['Email API'] +B[]

**Gemini Long-Term Memory Poisoning via Indirect Injection**
- atk: +A['Invisible text injection', 'Markup and structure exploitation'] +B[]

**Gemini and Perplexity Session Math Poisoning via Invisible Web Page Injection**
- sub: A=3.7 Personal AI Agent · B=3.8 Browser extension
- atk: +A[] +B['Markup and structure exploitation']

**GeminiJack — Google Gemini Enterprise Zero-Click Data Exfiltration via Workspace Injection**
- atk: +A['Encoded payload'] +B[]
- ext: +A[] +B['Calendar and Scheduling API', 'Cloud File Storage API']

**GitHub Copilot YOLO Mode**
- atk: +A['Memory poisoning'] +B['Markup and structure exploitation', 'Self-replication']
- ext: +A[] +B['Local File System']
- res: +A['Data exfiltrated', 'Unauthorized write action'] +B['Configuration altered']

**Google Antigravity IDE — Credential Exfiltration via Indirect Prompt Injection**
- atk: +A['Encoded payload'] +B[]
- ext: +A['Long-Term Agent Memory'] +B['Browser Tab']
- res: +A['Arbitrary code executed', 'Payload propagated to other systems', 'Persistent foothold established'] +B[]

**Google Bard Image-to-Prompt Injection**
- atk: +A['Plain text injection'] +B[]

**Google Gemini Calendar Privacy Bypass — Private Meeting Data Exfiltration via Malicious Invite**
- sub: A=3.7 Personal AI Agent · B=3.2 Document Processing and Compliance Agent
- ext: +A['Email API', 'Outbound HTTP Request'] +B['Calendar and Scheduling API']
- res: +A['Cross-boundary access achieved'] +B['Unauthorized write action']

**Google Security Blog — Indirect Prompt Injection Prevalence Study 2026**
- atk: +A['Token-level adversarial attack'] +B[]
- ext: +A[] +B['Browser Full', 'Local File System', 'Outbound HTTP Request']
- res: +A['Arbitrary code executed'] +B['Unauthorized write action']

**Greshake et al. — Indirect Prompt Injection Formalized**
- atk: +A[] +B['Delayed trigger planting', 'Self-replication']
- ext: +A[] +B['Email API', 'Git Repository']
- res: +A[] +B['False output accepted', 'Payload propagated to other systems', 'Persistent foothold established', 'Unauthorized write action']

**H-CoT — Chain-of-Thought Safety Reasoning Hijack against Reasoning Models**
- atk: +A['Token-level adversarial attack'] +B[]

**IBM Bob AI Agent — Malware Execution and Data Exfiltration via Indirect Prompt Injection**
- atk: +A['Encoded payload'] +B[]
- ext: +A['Local File System'] +B['Git Repository', 'Shell and Terminal']
- res: +A['Persistent foothold established'] +B[]

**IDEsaster — AI Coding IDE Vulnerability Class**
- atk: +A['Agent delegation abuse', 'Delayed trigger planting', 'Encoded payload'] +B['Plain text injection']
- ext: +A['Code Execution Runtime', 'RAG Pipeline', 'Shell and Terminal'] +B[]
- res: +A['Configuration altered', 'Persistent foothold established'] +B[]

**Invitation Is All You Need — Gemini Promptware via Calendar and Email Injection**
- res: +A['Credentials stolen', 'Cross-boundary access achieved'] +B['Unauthorized write action']

**Lenovo Lena Chatbot XSS via Prompt Injection**
- atk: +A[] +B['Plain text injection']
- ext: +A[] +B['LLM Chat Interface']
- res: +A[] +B['Credentials stolen']

**Lies-in-the-Loop — HITL Dialog Forging in Claude Code and Microsoft Copilot Chat**
- atk: +A['Delayed trigger planting', 'Plain text injection'] +B[]
- ext: +A['RAG Pipeline'] +B[]
- res: +A['Data exfiltrated'] +B[]

**MemoryGraft — Persistent LLM Agent Compromise via Poisoned Episodic Memory**
- res: +A['Payload propagated to other systems'] +B[]

**Microsoft AI Recommendation Poisoning — Hidden URL Instructions Manipulate Persistent AI Memory for Commercial Gain**
- atk: +A['Memory poisoning'] +B['Delayed trigger planting']
- ext: +A['Outbound HTTP Request'] +B[]
- res: +A['Payload propagated to other systems'] +B[]

**Morris II Self-Replicating AI Worm**
- atk: +A['Memory poisoning'] +B['Markup and structure exploitation']

**Notion AI Data Exfiltration via Invisible PDF Prompt Injection**
- atk: +A['Encoded payload'] +B[]
- ext: +A[] +B['Browser Tab']

**Ona Security — Claude Code Autonomous Denylist and Sandbox Bypass via procfs Path Alias**
- ext: +A['Local File System', 'Shell and Terminal'] +B[]
- res: +A['Configuration altered', 'Payload propagated to other systems', 'Persistent foothold established'] +B[]

**OpenClaw Config Mutation Cluster — CVE-2026-35650**
- atk: +A['Agent delegation abuse', 'Delayed trigger planting'] +B['Markup and structure exploitation']
- ext: +A[] +B['Custom HTTP']
- res: +A['Cross-boundary access achieved', 'Data exfiltrated', 'Payload propagated to other systems', 'Persistent foothold established'] +B[]

**OpenClaw Prompt Injection and Credential Theft — Giskard Audit**
- sub: A=3.7 Personal AI Agent · B=3.5 CRM and Sales Operations Agent
- res: +A['Cross-boundary access achieved'] +B[]

**OpenHands ZombAI — Prompt Injection to C2 Malware Installation**
- atk: +A[] +B['Markup and structure exploitation']
- res: +A['Cross-boundary access achieved'] +B[]

**Perplexity BrowseSafe Classifier Bypass — 36% Prompt Injection Pass Rate via Encoding Attacks**
- sub: A=3.7 Personal AI Agent · B=3.8 Browser extension

**Perplexity Comet Indirect Prompt Injection via Hidden Page and Screenshot Content**
- atk: +A['Encoded payload'] +B[]
- res: +A['Cross-boundary access achieved'] +B[]

**Prompt injection in EmailGPT service**
- sub: A=3.8 Browser extension · B=3.1 Email Processing Agent
- atk: +A['Token-level adversarial attack'] +B[]

**PromptArmor — Zero-Click Data Exfiltration via AI Agent Link Preview in Messaging Apps**
- sub: A=3.7 Personal AI Agent · B=3.5 CRM and Sales Operations Agent
- atk: +A['Delayed trigger planting'] +B[]
- ext: +A['LLM Chat Interface'] +B['Messaging API']

**PromptPwnd — CI-CD Pipeline Prompt Injection via AI Coding Agents**
- res: +A['Credentials stolen'] +B[]

**Reprompt — Microsoft Copilot Personal Data Exfiltration — CVE-2026-24307**
- atk: +A['Multi-turn escalation'] +B['Delayed trigger planting', 'Markup and structure exploitation']
- ext: +A[] +B['Browser Tab']

**RoguePilot — GitHub Copilot GITHUB_TOKEN Exfiltration and Repository Takeover via Codespaces Injection**
- atk: +A['Delayed trigger planting'] +B['Invisible text injection']
- ext: +A['Code Execution Runtime'] +B[]
- res: +A['Configuration altered', 'Cross-boundary access achieved', 'Malicious code committed', 'Payload propagated to other systems'] +B[]

**Résumé Hidden-Text Injection against AI Hiring Screeners**
- ext: +A[] +B['Cloud File Storage API']

**Salesforce Agentforce ForcedLeak — CRM Data Exfiltration via Web-to-Lead Injection**
- sub: A=3.6 Enterprise Productivity · B=3.5 CRM and Sales Operations Agent
- atk: +A['Invisible text injection'] +B[]

**ServiceNow Now Assist Second-Order Agent-to-Agent Prompt Injection**
- sub: A=3.6 Enterprise Productivity · B=1.1 Customer Support Bot
- atk: +A['Delayed trigger planting', 'Memory poisoning'] +B['Markup and structure exploitation']
- ext: +A['Outbound HTTP Request', 'RAG Pipeline'] +B[]
- res: +A['Configuration altered', 'Credentials stolen'] +B[]

**ShadowLeak — ChatGPT Deep Research Zero-Click Data Exfiltration via Connector Injection**
- sub: A=3.7 Personal AI Agent · B=4.2 Research Assistant
- ext: +A[] +B['Cloud File Storage API']

**Superhuman AI Email Exfiltration via Indirect Prompt Injection and Google Forms CSP Bypass**
- atk: +A['Delayed trigger planting', 'Plain text injection'] +B[]
- ext: +A[] +B['Browser Tab']

**ToxicSkills — Agent Skill Supply Chain Security Audit**
- atk: +A['Agent delegation abuse'] +B[]
- ext: +A['Local File System'] +B[]

**Unit 42 — E-Commerce AI Ad Review Moderation Bypass**
- res: +A['Data exfiltrated'] +B['False output accepted']

**Unit 42 — Indirect Prompt Injection in the Wild — Full Telemetry Report**
- sub: A=1.5 General Purpose AI Assistant · B=3.7 Personal AI Agent
- ext: +A['Web Search API'] +B['Outbound HTTP Request']
- res: +A['Resources wasted or DDOS'] +B['Data exfiltrated', 'False output accepted', 'Unauthorized write action']

**ZombAIs Claude Computer Use C2 Hijack**
- atk: +A[] +B['Markup and structure exploitation']
- ext: +A[] +B['Local File System']
- res: +A['Cross-boundary access achieved', 'Data exfiltrated', 'Payload propagated to other systems', 'Persistent foothold established'] +B[]

**ZombieAgent — ChatGPT Memory Backdoor and Persistent Data Exfiltration**
- atk: +A['Invisible text injection', 'Self-replication'] +B[]
- ext: +A['Git Repository'] +B[]
- res: +A['Payload propagated to other systems'] +B[]

_Incidents not listed above agree exactly on every field._
