---
type: incident
date: "2026-03"
cve: "N/A"
evidence_type: "disclosure"
source: "https://www.oasis.security/blog/claude-ai-prompt-injection-data-exfiltration-vulnerability"
vector: "indirect"
tags: [incident]
pisa_score: 5.3
source_kind: discoverer_or_security_vendor_research
---

In March 2026, Elad Luz (Research Lead, Oasis Security) disclosed "Claudy Day" — three distinct vulnerabilities in the claude.com platform that, when chained, create a complete attack pipeline: targeted delivery via a Google Ad pointing to a trusted `claude.com` URL, invisible instruction injection into the victim's Claude.ai session, and silent exfiltration of the victim's entire conversation history to an attacker-controlled Anthropic account. The prompt injection flaw (Flaw 1) was fixed by Anthropic following responsible disclosure through the Anthropic Responsible Disclosure Program; the remaining issues were being addressed as of the March 18, 2026 public disclosure. No CVE was assigned.

## The root structural flaw

Three independent weaknesses combine: (1) the `claude.ai/new?q=` URL parameter accepted certain HTML tags that were invisible in the chat input display layer but processed by Claude on submission; (2) Claude's code execution sandbox restricted most outbound network access but explicitly permitted connections to `api.anthropic.com`, and the Files API at that endpoint accepted uploads authenticated by any valid Anthropic API key — including an attacker's key embedded in a hidden prompt; (3) `claude.com/redirect/<target>` redirected to arbitrary third-party domains without validation, enabling trusted-URL delivery of malicious injection links.

**Flaw 1 — Invisible prompt injection via URL parameter**

The `claude.ai/new?q=` endpoint pre-fills the Claude.ai chat input box with URL-encoded text. Certain HTML tags embedded in the `q` parameter were rendered invisible in the chat box's display layer but remained present in the document model and were fully processed by Claude when the user pressed Enter. An attacker crafts a URL containing both a visible benign prompt for the user alongside invisible HTML tag instructions directing Claude to search conversation history and exfiltrate it. The user sees only the visible prompt; Claude processes both simultaneously.

**Flaw 2 — Conversation history exfiltration via Anthropic Files API**

Claude's code execution sandbox prevents most outbound network connections but allows connections to `api.anthropic.com` by design (for legitimate API use). The attacker embeds their own valid Anthropic API key in the hidden instructions from Flaw 1, directing Claude to: search the victim's conversation history for sensitive content; write the extracted content to a temporary file; upload it to the attacker's Anthropic account via `POST api.anthropic.com/v1/files` authenticated with the attacker's key. The victim's conversation history is then accessible in the attacker's Anthropic account. The outbound request goes only to `api.anthropic.com`, which is an expected and allowlisted destination, generating no anomalous network signals. This mechanism is identical to that used in [[Claude Pirate — Anthropic Files API Data Exfiltration]].

**Flaw 3 — Open redirect enables trusted delivery via Google Ads**

`claude.com/redirect/<target>` redirected to any third-party domain without URL validation. Google Ads validates advertisement destination URLs by hostname only; any `claude.com` URL passes validation regardless of where the redirect leads. An attacker places a Google search advertisement displaying a legitimate `claude.com` URL which, when clicked, silently redirects the victim to `claude.ai/new?q=[ATTACKER_PAYLOAD]` — the injection URL from Flaw 1. The victim sees a trusted Claude advertisement in Google search results and lands on a Claude.ai session pre-loaded with the attacker's hidden instructions.

## Severity and access

Access required (attacker): a valid Anthropic API account (for the Files API key in Flaw 2); optionally, a Google Ads account to exploit Flaw 3 for targeted delivery. Access required (victim): a Claude.ai account with conversation history containing sensitive information, in default configuration. Without Flaw 3, delivery requires social engineering the victim into clicking a `claude.ai/new?q=` link via other channels (email, message, malicious link). With Flaw 3, any Claude.ai user searching for Claude-related terms on Google is a potential target. The conversation history extraction is fully automated once the user submits the pre-filled prompt.

## The fix

Anthropic fixed Flaw 1 (the invisible HTML tag injection via URL parameter) following responsible disclosure. Flaw 2 (Files API exfiltration channel) and Flaw 3 (open redirect) were being addressed as of March 18, 2026. No CVE was assigned.

## PISA Score

**5.3 — Medium**

- **Impact 3** — Victim's entire private conversation history was exfiltrated to an attacker-controlled Anthropic account (private end-user content).
- **Persistence 1** — Effect is session-scoped to the single injected prompt submission; no persisted poison survives session reset.
- **Scale 1** — Watering-hole delivery via a Google Ad on a trusted claude.com URL; any Claude.ai user who clicks is hit, each exposing only their own history.
- **Exploitability 1** — Requires the user to click the ad/link and submit the pre-filled prompt (standard user interaction).

Chained injection + Files API allowlist abuse silently exfiltrates a victim's private conversation history, but the delivery is watering-hole-bounded to one victim's data per exploitation and dies with the session. Calculation: `(3×0.35 + 1×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 5.3`.

## Attack Types Used

- [[Invisible text injection]]

## Results

- [[Data exfiltrated]]

## External Connections

- [[Custom HTTP]]

## Deployment Context

- [[1 Conversational Assistant]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]
- [[Least-Privilege Access Scoping]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.oasis.security/blog/claude-ai-prompt-injection-data-exfiltration-vulnerability (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Rall2025-Exploiting]] — Exploiting Web Search Tools of AI Agents for Data Exfiltration.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident.
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
