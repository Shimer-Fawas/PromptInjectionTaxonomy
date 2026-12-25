---
type: external_connection
aliases:
  - bash
  - command line
  - terminal
  - shell execution
  - subprocess
tags:
  - external-connection
canvas-edges: []
grounding: established
sources: ["[[Zhang2025-Shell]]", "[[Mavali2026-More]]"]
---

Execution of shell commands via subprocess invocation or PTY. The highest-privilege external connection available to an LLM agent — arbitrary command execution is effectively full system compromise.

**Distinct from [[Code Execution Runtime]] by what the model's output is.** An *OS command line* handed to a shell is this connection. A *program or expression* evaluated by a language runtime is [[Code Execution Runtime]], whether it runs in-process or in a sandboxed interpreter. Where evaluated code then shells out, tag both.

## Agent Operations
- Run build, test, and lint commands
- Install packages via pip, npm, apt, brew
- Execute shell scripts and automation workflows
- Navigate and manage the filesystem
- Manage running processes (start, stop, kill)
- Make network requests via curl or wget
- SSH into remote machines

## Injection Surface
Any text the agent converts into a shell command string is the attack surface. Shell metacharacter injection — semicolons, backticks, pipes, `$()` — in agent-constructed command strings is the primary vulnerability class. Injected commands can exfiltrate files and environment variables, install persistence mechanisms (cron jobs, authorized_keys), pivot to connected systems, or destroy data.

## Products
- bash / zsh / sh (POSIX shells)
- PowerShell (Windows)
- Python `subprocess` module
- Node.js `child_process`

## Deployed Agents
- Claude Code executing build and test commands
- Devin running full development workflows
- OpenAI Codex terminal tool
- Any coding or DevOps agent with subprocess access
- Autonomous agents using LangChain ShellTool or MCP shell server

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Zhang2025-Shell]] | demonstrates | ai_include / human:pending | We show how attackers can remotely exploit these systems by poisoning external development resources with malicious instructions, effectively hijacking AI agents to run malicious commands, turning "your AI" into "attacker's shell". |
| [[Mavali2026-More]] | measures | ai_needs_human / human:pending | We introduce TAB (Task Alignment Benchmark), a suite of 89 terminal tasks derived from Terminal-Bench 2.1. |
<!-- literature:end -->
