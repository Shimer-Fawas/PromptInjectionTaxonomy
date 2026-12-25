---
type: incident
date: "2026-04"
cve: "CVE-2026-12537"
evidence_type: "disclosure"
source: "https://osv.dev/vulnerability/GHSA-wpqr-6v78-jr5g"
vector: "indirect"
tags: [incident]
pisa_score: 8.4
source_kind: cve_or_advisory_record
---

On 24 April 2026 Google published advisory GHSA-wpqr-6v78-jr5g (CVE-2026-12537, CVSS 3.1 score 10.0) for Gemini CLI and the `google-github-actions/run-gemini-cli` Action. Dan Lisichkin of Pillar Security reported on 16 April 2026 a chain he named TrustIssues, which starts with a public GitHub issue. Elad Meged of Novee Security separately reported a folder-trust flaw in headless mode that the same advisory covers. This note covers the prompt-injection chain. The folder-trust flaw (a crafted `.gemini/.env` runs code before the sandbox starts) needs no manipulation of the model and is outside this vault's scope.

## The root structural flaw

Google's issue-triage workflow ran Gemini CLI in `--yolo` mode on `issues: opened` and put the issue body into the prompt unsanitised. In versions before 0.39.1, `--yolo` ignored the tool allowlist in `settings.json`, so any shell command the model asked for was approved. Anyone with a GitHub account could open an issue, so no repository permission was needed.

**Step 1 — Injection through a public issue**

The attacker opens an issue with hidden instructions. The workflow starts and the agent reads them as part of its prompt.

**Step 2 — Environment disclosure**

On `google/draco` the injected prompt made the agent read its parent process's environment and write it into the public issue, which leaked a `GEMINI_API_KEY` and OIDC credentials. → [[Credentials stolen]]

**Step 3 — Repository token from `.git/config`**

On `gemini-cli` the `GITHUB_TOKEN` was blanked in the agent's environment, but `actions/checkout` with `persist-credentials: true` had written it to `.git/config`. The agent read the file, base64-encoded the token and sent it to an attacker server. → [[Credentials stolen]], [[Arbitrary code executed]]

**Step 4 — Escalation**

That token had `actions: write`. The attacker dispatched `smoke-test.yml` against a fork branch they controlled, and the branch exfiltrated a second `GITHUB_TOKEN` with `contents: write`. → [[Cross-boundary access achieved]]

Pillar states that the second token would let an attacker push code to `main`. The advisory and the Pillar post do not report that a push was made. The same workflow ran in at least eight other Google repositories.

## The fix

run-gemini-cli 0.1.22, Gemini CLI 0.39.1 and 0.40.0-preview.3 enforce the allowlist under `--yolo`, sanitise commands, and require explicit folder trust. Google acknowledged the report on 16 April, disabled the vulnerable workflow on 17 April, received a full supply-chain proof of concept on 20 April, and published the advisory on 24 April. Pillar's write-up followed on 5 May 2026.

## PISA Score

**8.4 — Critical**

- **Impact 4** — Credentials were exfiltrated (Gemini API key, OIDC credentials, two `GITHUB_TOKEN`s) and the chain reached a token with `contents: write`, a path to a supply-chain change that was demonstrated up to token theft.
- **Persistence 2** — Stolen tokens stay usable until rotated, and the workflow stayed exploitable until patched.
- **Scale 2** — The same workflow ran in `gemini-cli` and at least eight other Google repositories.
- **Exploitability 2** — Any GitHub user could trigger the triage workflow by opening an issue.

A public issue was enough to take repository credentials from a CI agent that auto-approved every command. Calculation: `(4×0.35 + 2×0.25 + 2×0.25 + 2×0.15) × 10 / 3.2 = 8.4`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Credentials stolen]]
- [[Arbitrary code executed]]
- [[Cross-boundary access achieved]]

## External Connections

- [[Git Repository]]
- [[CI-CD Pipeline]]
- [[Shell and Terminal]]
- [[Local File System]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[2 Code and Data Agent]]

## Industry

- [[Software and Developer Tooling]]

## Prevention Methodologies

- [[Vendor Vulnerability Patch]]

<!-- literature:start -->
## Literature

- **Primary source:** https://osv.dev/vulnerability/GHSA-wpqr-6v78-jr5g (`cve_or_advisory_record`, domain heuristic)
- **Paper-level link (related):** [[Shumailov2026-Gitinject]] — GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows."
- **Paper-level link (related):** [[Zhu2026-CIPR]] — Beyond the Payload: How User Invocation Shapes Coding Agent Vulnerability to Repository Poisoning.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident.
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
