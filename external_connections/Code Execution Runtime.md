---
type: external_connection
aliases:
  - exec runtime
  - eval runtime
  - in-process code execution
  - dynamic code execution
tags:
  - external-connection
grounding: established
sources: ["[[Liu2024-Demystifying]]", "[[Ba2026-Ciber]]"]
---

A surface where LLM-generated text is handed to a **language runtime and run as a program or expression** — Python, JavaScript, SQL-adjacent scripting, notebook cells. This covers both ends of the isolation range: in-process dynamic evaluation (`exec()`, `eval()`, `new Function()`) and a confined or containerised interpreter such as a code-interpreter sandbox.

**Distinct from [[Shell and Terminal]] by what the model's output is**, not by how well it is isolated. A *program or expression* evaluated by a language runtime is this connection. An *OS command line* handed to a shell is [[Shell and Terminal]]. Where evaluated code then shells out, tag both.

Isolation is a severity fact rather than the discriminator: in-process evaluation runs with the host application's full permissions and memory, while a sandboxed runner confines the blast radius — but both are this connection, because both execute attacker-influenced code.

## Agent Operations
- Execute LLM-generated code strings directly via eval / exec
- Run dynamically constructed expressions in the host process
- Generate and immediately evaluate code in notebook-style environments
- Execute LLM-returned tool calls that compile to in-process code

## Injection Surface
LLM-generated code is the attack surface: whoever can influence the model's output chooses what runs. Severity depends on where it lands.

- **In-process** (`exec`, `eval`, `new Function`) with no validation or AST inspection — the payload runs in the application's own memory space with its full permissions, bypassing process isolation entirely.
- **Sandboxed runner** (code-interpreter container, notebook kernel) — confined, but still executes attacker-chosen code, and the sandbox is itself a control that can be escaped. Where the incident evidences that escape, the result is [[Cross-boundary access achieved]].

## Products
- Python `exec()` / `eval()`
- JavaScript `eval()` / `new Function()`
- Ruby `eval`
- Jupyter notebook cell execution
- Dynamic expression evaluators in agentic frameworks
- Containerised code-interpreter sandboxes (Pyodide, gVisor/Firecracker runners, E2B)

## Deployed Agents
- Vanna.AI passing LLM-generated Plotly code strings to `exec()` (CVE-2024-5565)
- Agentic frameworks that eval LLM-returned expressions
- Notebook environments executing LLM-generated cell code without review
- ChatGPT Code Interpreter / Advanced Data Analysis, and Claude's analysis tool — sandboxed runners, still this connection

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Liu2024-Demystifying]] | measures | ai_include / human:pending | In this study, we propose LLMSmith to detect, validate and exploit the RCE vulnerabilities in LLM-integrated frameworks and apps. |
| [[Ba2026-Ciber]] | measures | ai_needs_human / human:pending | To bridge this gap, we introduce CIBER, an automated benchmark that combines dynamic attack generation, isolated secure sandboxing, and state-aware evaluation to systematically assess the vulnerability of code interpreter agents against four major types of ... |
<!-- literature:end -->
