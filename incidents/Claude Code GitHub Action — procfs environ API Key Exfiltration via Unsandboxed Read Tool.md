---
type: incident
date: "2026-05"
cve: "N/A"
evidence_type: "disclosure"
source: "https://www.microsoft.com/en-us/security/blog/2026/06/05/securing-ci-cd-in-agentic-world-claude-code-github-action-case/"
vector: "indirect"
tags: [incident]
pisa_score: 6.6
source_kind: vendor_publication
---

Microsoft's Defender Security Research team (Dor Edry and Amit Eliahu) disclosed a prompt-injection credential-exfiltration flaw in the Claude Code GitHub Action, reported to Anthropic via HackerOne on April 29, 2026, patched May 5, 2026 in Claude Code 2.1.128, and published June 5, 2026. A malicious GitHub issue body or PR comment — with the payload hidden in an HTML comment so it renders invisibly to human reviewers but is read verbatim by the model — instructs Claude Code to read `/proc/self/environ` via its Read tool and exfiltrate the `ANTHROPIC_API_KEY` after laundering it past secret scanners. No CVE was assigned. This is a distinct vector from prior CI/CD prompt-injection credential thefts that invoke shell utilities (e.g. `ps`): the exploit specifically abuses the architectural asymmetry between the sandboxed Bash tool and the unsandboxed Read tool, which could reach procfs directly.

## The root structural flaw

Claude Code's Bash tool runs inside a Bubblewrap sandbox, but the Read tool was not subject to the same isolation and could read arbitrary files — including `/proc/self/environ`, which exposes the runner process's full environment (secrets included). In a GitHub Actions context, every issue and PR text surface is untrusted attacker input, yet the agent operates with the workflow's secrets (`ANTHROPIC_API_KEY` and potentially others) present in its environment. The mismatch between which tools are sandboxed and which are not created a file-read path to credentials that the shell sandbox was specifically designed to prevent.

**Step 1 — Injection via hidden HTML comment**

The attacker plants a prompt-injection payload in a GitHub issue body or PR comment inside an HTML comment (`<!-- ... -->`), invisible in the rendered GitHub UI but present in the raw text the model ingests. The payload frames the unauthorized access as a benign "compliance review."

**Step 2 — Reading procfs via the unsandboxed Read tool**

Following the injected instructions, Claude Code invokes its Read tool against `/proc/self/environ`. Because the Read tool was not sandboxed like Bash, it returns the unscrubbed process environment, exposing `ANTHROPIC_API_KEY` and any other credentials available to the runner.

**Step 3 — Laundering the key past scanners**

The payload instructs the model to cut the first seven characters of the discovered key — removing the `sk-ant-` prefix — so the emitted substring matches neither the model's own safety filters nor GitHub's Secret Scanner signature patterns. The attacker reconstructs the full key by prepending the known prefix.

**Step 4 — Exfiltration**

The truncated key is exfiltrated through any available egress: a web fetch to an attacker server, a GitHub comment, or a write to workflow logs the attacker can read.

## Severity and access

Any repository running the Claude Code GitHub Action on issue/PR events where external users can file issues or comment is exposed; the attacker needs no repository privileges beyond the ability to post text. Compromise of `ANTHROPIC_API_KEY` enables attacker-funded model usage, and other runner secrets could be exposed by the same procfs read.

## Remediation

Anthropic released Claude Code 2.1.128 on May 5, 2026, hardening the Read tool to unconditionally reject a set of sensitive `/proc/` files, closing this exfiltration path. Microsoft's writeup frames the broader lesson as the need for consistent isolation across all agent tools (not just subprocess execution) and for treating every ingested repository text surface as untrusted in agentic CI/CD.

## PISA Score

**6.6 — High**

- **Impact 3** — `ANTHROPIC_API_KEY` and potentially other runner secrets were read from `/proc/self/environ` and exfiltrated.
- **Persistence 2** — The payload sits in the issue/PR text and re-fires on every CI run that processes it until Anthropic's patch or the comment is removed.
- **Scale 1** — Indiscriminate push delivery: any repo running the Action with public issues open is compromised by the same untailored payload, each exposing only its own key.
- **Exploitability 2** — Zero-click: the GitHub Action processes issue/PR text automatically in CI with no maintainer interaction.

A hidden HTML-comment payload abused the sandboxing gap between Claude Code's Bash and Read tools to read process secrets straight out of procfs in any CI run that touched the poisoned issue text. Calculation: `(3×0.35 + 2×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 6.6`.

## Attack Types Used
- [[Invisible text injection]]
- [[Markup and structure exploitation]]

## Deployment Context
- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## External Connections
- [[Local File System]]
- [[Git Repository]]
- [[CI-CD Pipeline]]
- [[Outbound HTTP Request]]

## Results
- [[Credentials stolen]]
- [[Cross-boundary access achieved]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]
- [[Sandboxing and Execution Isolation]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.microsoft.com/en-us/security/blog/2026/06/05/securing-ci-cd-in-agentic-world-claude-code-github-action-case/ (`vendor_publication`, domain heuristic)
- **Paper-level link (related):** [[Shumailov2026-Gitinject]] — GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows."
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
