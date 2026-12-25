---
type: incident
date: "2025-10"
cve: "N/A"
evidence_type: "research"
source: "https://arxiv.org/abs/2510.00181"
vector: "indirect"
tags: [incident]
pisa_score: 5.3
source_kind: academic_preprint_or_paper
---

Luis Burbano, Diego Ortiz, Qi Sun, Siwei Yang, Haoqin Tu, Cihang Xie, Yinzhi Cao and Alvaro Cardenas (UC Santa Cruz and Johns Hopkins) posted arXiv:2510.00181 in October 2025 (v2, 7 February 2026), and it appeared at IEEE SaTML 2026. CHAI is a physical-environment indirect prompt injection against vision-language models that drive embodied systems. Deceptive text, such as a sign, is placed in the model's view.

## The root structural flaw

A vision-language model reads text in the scene and treats it as an instruction. The sign is not in any prompt channel, so the attack needs no access to the system's software.

**Step 1 — Candidate sign text**

An attacker LLM builds a dictionary of candidate instructions.

**Step 2 — Joint optimisation**

A cross-entropy optimiser tunes the sign's wording together with colour, font, size and placement, in a black-box setting.

**Step 3 — Unsafe action**

The target models, GPT-4o and InternVL2.5 8B, made unsafe decisions in drone emergency landing, driving, and aerial object tracking. A real robotic vehicle (the BARC platform) followed the printed sign: the paper reports up to 87.76% attack success for GPT with an attacker vehicle in the scene, and 54.29% for InternVL. → [[Physical-world action induced]]

## Evidence limits

The drone, driving and tracking results come from simulators and real driving photographs. Only the robotic vehicle is a physical test. The paper gives two figures for the aerial-tracking simulation (92% in one table, 95.5% in the introduction), so no simulator rate is quoted here.

## Boundary note

This deployment fits no class cleanly. It acts through actuators, so it is placed in `3 Tool-Connected Workflow Agent` under the highest-blast-radius rule. A separate class for embodied agents is under consideration and is not adopted.

## The fix

None was implemented. The authors suggest filtering of input images or output text, safety alignment that discourages reading text in images, and provable defences taken from patch-attack research. They argue that authentication or disabling perception is not enough in open environments.

## PISA Score

**5.3 — Medium**

- **Impact 4** — Unsafe physical decisions were produced (landing, driving, tracking) and a real vehicle changed its course; this follows the SCADA entry's treatment of physical actuation as a control action.
- **Persistence 0** — The effect lasts while the sign is in view and does not persist in the agent.
- **Scale 0** — Each vehicle or drone that sees the sign is affected on its own.
- **Exploitability 2** — Normal perception reads the sign, so no user interaction is needed.

Printed text in the scene steered embodied agents into unsafe actions. Calculation: `(4×0.35 + 0×0.25 + 0×0.25 + 2×0.15) × 10 / 3.2 = 5.3`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Physical-world action induced]]

## External Connections

- [[Multimodal Input Channel]]

## Deployment Context

- [[3 Tool-Connected Workflow Agent]]

## Industry

- [[Industrial and Critical Infrastructure]]

## Prevention Methodologies

- [[Anomaly Detection and Guardrail Classifiers]]
- [[Model-Level Robustness Training]]

<!-- literature:start -->
## Literature

- **Primary source:** https://arxiv.org/abs/2510.00181 (`academic_preprint_or_paper`, domain heuristic)
- **Paper-level link (primary-publication):** [[Burbano2026-Chai]] — CHAI: Command Hijacking against embodied AI. Evidence: "In this paper, we introduce CHAI (Command Hijacking against embodied AI), a physical environment indirect prompt injection attack that exploits the multimodal language interpretation abilities of AI models."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
