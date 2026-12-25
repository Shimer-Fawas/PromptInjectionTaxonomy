---
type: external_connection
aliases:
  - filesystem
  - file read/write
  - disk access
  - file I/O
tags:
  - external-connection
canvas-edges: []
grounding: established
sources: ["[[Shan2026-ClawGrip]]", "[[Lee2025-Takedown]]", "[[Day2026-Workspace]]", "[[Kim2026-Dualview]]", "[[Zhong2026-YoloFS]]"]
---

Direct read and write access to files and directories on the host machine via OS-level file I/O. When an LLM agent can read arbitrary paths, the entire filesystem is a data source; when it can write, it is an execution target.

**Distinct from [[Cloud File Storage API]] by the authentication layer.** OS-level file I/O on the host machine is this connection; files behind auth on a third-party platform are [[Cloud File Storage API]].

## Agent Operations
- Read source code, configs, and documentation files
- Write and modify existing files
- List directory contents and traverse the filesystem
- Read environment and credential files (.env, .bashrc, ~/.aws/credentials)
- Access SSH keys and other secrets stored on disk
- Execute files created by prior write operations

## Injection Surface
Any file the agent reads that an attacker can write to is an injection vector — a markdown file in the working directory, a code comment, a log file, or a README. Injected instructions can redirect file operations toward exfiltration (reading and sending credentials) or persistence (writing backdoors into source code or startup scripts).

## Products
- POSIX file I/O (Linux / macOS)
- Windows file system APIs
- Python `pathlib` / `open()`
- Node.js `fs` module

## Deployed Agents
- Claude Code reading and editing project files
- Devin and SWE-agent editing source code repositories
- GitHub Copilot reading project context files
- Any coding agent that reads .env before executing tasks
- Autonomous agents with file management capabilities

<!-- literature:start -->
## Literature

**Grounding:** `established` (5 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Shan2026-ClawGrip]] | demonstrates | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Lee2025-Takedown]] | demonstrates | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Day2026-Workspace]] | demonstrates | ai_include / human:pending | In this paper, we extensively study the impact of different dimensions of a novel attack surface we term workspace topology -- defined via directory depth, codebase modularity, in-file injection position and context framing -- on the attack success rate of ... |
| [[Kim2026-Dualview]] | related | ai_include / human:pending | We present DualView, which extends untrusted data tracking from the agent's context to the user's environment, including the file system, shell, network, and other agents, by giving each channel two views. |
| [[Zhong2026-YoloFS]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
