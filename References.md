# References — companion to ACM_CSUR_Prompt_Injection_REVISED.md

Every entry below has been checked against a primary source (NVD/CVE.org, Crossref, arXiv, or the vendor/publisher's own page). Two references are deliberately **not** included here: an MDPI (*Information*) journal article (editorial policy: do not cite MDPI or Frontiers venues), and a preprints.org DOI (`10.20944/preprints202501.0599.v3`) that returns no record on Crossref and does not correspond to any findable publication.

**[Abdelnabi2025]** Sahar Abdelnabi et al. 2025. Get My Drift? Catching LLM Task Drift with Activation Deltas. In *IEEE Conference on Secure and Trustworthy Machine Learning (SaTML 2025)*.

**[Biggio2012]** Battista Biggio, Blaine Nelson, and Pavel Laskov. 2012. Poisoning Attacks Against Support Vector Machines. In *Proceedings of the 29th International Conference on Machine Learning (ICML 2012)*, 1467–1474. arXiv:1206.6389.

**[Chen2024-AgentPoison]** Zhaorun Chen, Zhen Xiang, Chaowei Xiao, Dawn Song, and Bo Li. 2024. AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases. In *Advances in Neural Information Processing Systems (NeurIPS 2024)*. arXiv:2407.12784.

**[Chen2025-SecAlign]** Sizhe Chen, Arman Zharmagambetov, Saeed Mahloujifar, Kamalika Chaudhuri, David Wagner, and Chuan Guo. 2025. SecAlign: Defending Against Prompt Injection with Preference Optimization. In *2025 ACM SIGSAC Conference on Computer and Communications Security (CCS '25)*, 2833–2847. https://doi.org/10.1145/3719027.3744836

**[Chen2025-StruQ]** Sizhe Chen, Julien Piet, Chawin Sitawarin, and David Wagner. 2025. StruQ: Defending Against Prompt Injection with Structured Queries. In *34th USENIX Security Symposium (USENIX Security 25)*, 2383–2400.

**[Costa2025]** Manuel Costa, Boris Köpf, Aashish Kolluri, Andrew Paverd, Mark Russinovich, Ahmed Salem, Shruti Tople, Lukas Wutschitz, and Santiago Zanella-Béguelin. 2025. Securing AI Agents with Information-Flow Control. arXiv:2505.23643.

**[CVE-2025-53773]** MITRE/NVD. 2025. CVE-2025-53773 — GitHub Copilot and Visual Studio Remote Code Execution Vulnerability. CVSS v3.1 base score 7.8 (Microsoft CNA), CWE-77 (command injection). Published 2025-08-12. https://nvd.nist.gov/vuln/detail/CVE-2025-53773

**[CVE-2025-64660]** MITRE/NVD. 2025. CVE-2025-64660 — GitHub Copilot and Visual Studio Code Remote Code Execution Vulnerability. CVSS v3.1 base score 8.0, CWE-284 (improper access control). Published 2025-11-20. This is a distinct, later vulnerability from the "CamoLeak" incident and should not be conflated with it (see [CamoLeak-Legit]). https://nvd.nist.gov/vuln/detail/CVE-2025-64660

**[CVE-2025-54135]** MITRE/NVD. 2025. CVE-2025-54135 and CVE-2025-54136 — Cursor IDE CurXecute and MCPoison. https://nvd.nist.gov/vuln/detail/CVE-2025-54135

**[CVE-2026-25253]** MITRE/NVD. 2026. CVE-2026-25253 — OpenClaw (aka clawdbot/Moltbot) before 2026.1.29 obtains a `gatewayUrl` value from a query string and automatically makes a WebSocket connection without prompting, sending a token value. CVSS v3.1 8.8, CWE-669. https://nvd.nist.gov/vuln/detail/CVE-2026-25253

**[CVE-2026-35650]** MITRE/NVD/CNA (VulnCheck). 2026. CVE-2026-35650 — OpenClaw < 2026.3.22 Environment Variable Override Bypass via Inconsistent Sanitization. CNA-submitted CVSS v3.1 7.5; NVD primary-scored CVSS v3.1 8.8 (the two differ on Attack Complexity). https://nvd.nist.gov/vuln/detail/CVE-2026-35650

**[CamoLeak-Legit]** Omer Mayraz / Legit Security. 2025. CamoLeak: Critical GitHub Copilot Vulnerability Leaks Private Source Code. Security research disclosure; GitHub Camo-image-proxy exfiltration chain against GitHub Copilot Chat, reported at CVSS 9.6 by the discoverer. Patched by GitHub, August 2025. Exact CVE assignment is not settled in public reporting as of this writing; this survey cites the discoverer's writeup directly rather than asserting an unverified CVE number. https://www.legitsecurity.com/blog/camoleak-critical-github-copilot-vulnerability-leaks-private-source-code (see also The Register, https://www.theregister.com/2025/10/09/github_copilot_chat_vulnerability/)

**[Debenedetti2024]** Edoardo Debenedetti, Jie Zhang, Mislav Balunovic, Luca Beurer-Kellner, Marc Fischer, and Florian Tramèr. 2024. AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents. In *Advances in Neural Information Processing Systems (NeurIPS 2024 Datasets and Benchmarks Track)*, Vol. 37, 82895–82920.

**[Debenedetti2025-CaMeL]** Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, and Florian Tramèr. 2025. CaMeL: Defeating Prompt Injections by Design. arXiv:2503.18813.

**[Deng2024]** Yue Deng, Wenxuan Zhang, Sinno Jialin Pan, and Lidong Bing. 2024. Multilingual Jailbreak Challenges in Large Language Models. In *12th International Conference on Learning Representations (ICLR 2024)*.

**[EU-AIAct]** European Parliament and Council of the European Union. 2024. Regulation (EU) 2024/1689 Laying Down Harmonised Rules on Artificial Intelligence (Artificial Intelligence Act). *Official Journal of the European Union*, OJ L 2024/1689, 12 July 2024.

**[EchoLeak]** Pavan Reddy and Aditya Sanjay Gujral. 2025. EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System. arXiv:2509.10540. CVE-2025-32711, CVSS 9.3, Microsoft 365 Copilot, patched June 2025.

**[Feinstein1990]** Alvan R. Feinstein and Domenic V. Cicchetti. 1990. High Agreement but Low Kappa: I. The Problems of Two Paradoxes. *Journal of Clinical Epidemiology* 43, 6 (1990), 543–549.

**[Goodfellow2015]** Ian J. Goodfellow, Jonathon Shlens, and Christian Szegedy. 2015. Explaining and Harnessing Adversarial Examples. In *3rd International Conference on Learning Representations (ICLR 2015)*. arXiv:1412.6572.

**[Greshake2023]** Kai Greshake, Sahar Abdelnabi, Shailesh Mishra, Christoph Endres, Thorsten Holz, and Mario Fritz. 2023. Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection. In *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security (AISec '23)*. https://doi.org/10.1145/3605764.3623985

**[Hasan2026-MCPGlance]** Mohammed Mehedi Hasan, Hao Li, Emad Fallahzadeh, Gopi Krishnan Rajbahadur, Bram Adams, and Ahmed E. Hassan. 2026. Model Context Protocol (MCP) at First Glance: Studying the Security and Maintainability of MCP Servers. arXiv:2506.13538.

**[He2025]** Feng He, Tianqing Zhu, Dayong Ye, Bo Liu, Wanlei Zhou, and Philip S. Yu. 2025. The Emerged Security and Privacy of LLM Agent: A Survey with Case Studies. *ACM Computing Surveys* 58, 6 (2025), 1–36. https://doi.org/10.1145/3773080

**[Hines2024]** Keegan Hines, Gary Lopez, Matthew Hall, Federico Zarfati, Yonatan Zunger, and Emre Kiciman. 2024. Defending Against Indirect Prompt Injection Attacks with Spotlighting. arXiv:2403.14720.

**[Hung2025]** Kuo-Han Hung, Ching-Yun Ko, Ambrish Rawat, I-Hsin Chung, Winston H. Hsu, and Pin-Yu Chen. 2025. Attention Tracker: Detecting Prompt Injection Attacks in LLMs. In *Findings of the Association for Computational Linguistics: NAACL 2025*.

**[Krippendorff2004]** Klaus Krippendorff. 2004. *Content Analysis: An Introduction to Its Methodology*, 2nd ed. Sage.

**[Li2025-DRIFT]** Hao Li, Xiaogeng Liu, Hung-Chun Chiu, Dianqi Li, Ning Zhang, and Chaowei Xiao. 2025. DRIFT: Dynamic Rule-Based Defense with Injection Isolation for Securing LLM Agents. In *Advances in Neural Information Processing Systems (NeurIPS 2025)*.

**[Li2025-PIGuard]** Hao Li, Ximing Liu, Hsuan-Che Chiu, Daoyuan Li, Neil Zhang, and Chaowei Xiao. 2025. PIGuard: Addressing Over-Defence in Prompt Injection Guardrails. In *63rd Annual Meeting of the ACL (ACL 2025)*.

**[Li2026-MCPFirstLook]** Xiaofan Li and Xing Gao. 2026. A First Look at the Security Issues in the Model Context Protocol Ecosystem. In *Proceedings of the 56th Annual IEEE/IFIP International Conference on Dependable Systems and Networks (DSN 2026)*. arXiv:2510.16558.

**[Liu2024]** Yupei Liu, Yuqi Jia, Runpeng Geng, Jinyuan Jia, and Neil Zhenqiang Gong. 2024. Formalizing and Benchmarking Prompt Injection Attacks and Defenses. In *Proceedings of the 33rd USENIX Security Symposium*, 1831–1847.

**[Liu2025-DataSentinel]** Yupei Liu, Yuqi Jia, Jinyuan Jia, Dawn Song, and Neil Zhenqiang Gong. 2025. DataSentinel: A Game-Theoretic Detection of Prompt Injection Attacks. In *2025 IEEE Symposium on Security and Privacy (S&P 2025)*, 2190–2208.

**[Maloyan2026-CodingAssistants]** Narek Maloyan and Dmitry Namiot. 2026. Prompt Injection Attacks on Agentic Coding Assistants: A Systematic Analysis of Vulnerabilities in Skills, Tools, and Protocol Ecosystems. arXiv:2601.17548. Meta-analysis synthesising 78 studies (2021–2026); reports adaptive-attack success exceeding 85% against state-of-the-art defences.

**[MITRE-ATLAS]** MITRE Corporation. 2024. *MITRE ATLAS: Adversarial Threat Landscape for Artificial-Intelligence Systems*, Version 5.x. https://atlas.mitre.org/

**[NIST-AI-RMF]** National Institute of Standards and Technology. 2023. *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. NIST AI 100-1.

**[OWASP-Top10]** OWASP Foundation. 2025. *OWASP Top 10 for Large Language Model Applications*, Version 2.0. https://owasp.org/www-project-top-10-for-large-language-model-applications/

**[Passonneau2006]** Rebecca J. Passonneau. 2006. Measuring Agreement on Set-Valued Items (MASI) for Semantic and Pragmatic Annotation. In *5th International Conference on Language Resources and Evaluation (LREC 2006)*, 831–836.

**[Perez2022]** Fábio Perez and Ian Ribeiro. 2022. Ignore Previous Prompt: Attack Techniques for Language Models. arXiv:2211.09527.

**[Piet2024]** Julien Piet, Maha Alrashed, Chawin Sitawarin, Sizhe Chen, Zeyu Wei, Elizabeth Sun, Basel Alomair, and David Wagner. 2024. JATMO: Prompt Injection Defense by Task-Specific Finetuning. In *European Symposium on Research in Computer Security (ESORICS 2024)*, 105–124.

**[Rossi2024]** Sippo Rossi, Alisia Marianne Michel, Raghava Rao Mukkamala, and Jason Bennett Thatcher. 2024. An Early Categorization of Prompt Injection Attacks on Large Language Models. arXiv:2402.00898.

**[ShadowLeak]** Gabi Nakibly, Zvika Babo, Maor Uziel, and Radware. 2025. ShadowLeak: The First Service-Side Leaking, Zero-Click Vulnerability in ChatGPT Deep Research. Security disclosure; disclosed by Radware, patched by OpenAI, September 2025. https://www.radware.com/security/threat-advisories-and-attack-reports/shadowleak/

**[Shen2026-MCP38]** Yi Ting Shen, Kentaroh Toyoda, and Alex Leung. 2026. MCP-38: A Comprehensive Threat Taxonomy for Model Context Protocol Systems. arXiv:2603.18063.

**[Shi2025-ProgEnt]** Tianneng Shi, Jingxuan He, Zhun Wang, Hongwei Li, Linyu Wu, Wenbo Guo, and Dawn Song. 2025. Progent: Securing AI Agents with Privilege Control. arXiv:2504.11703.

**[Szegedy2014]** Christian Szegedy, Wojciech Zaremba, Ilya Sutskever, Joan Bruna, Dumitru Erhan, Ian J. Goodfellow, and Rob Fergus. 2014. Intriguing Properties of Neural Networks. In *2nd International Conference on Learning Representations (ICLR 2014)*. arXiv:1312.6199.

**[Unit42-2026]** Palo Alto Networks Unit 42. 2026. Fooling AI Agents: Web-Based Indirect Prompt Injection Observed in the Wild. Published 2026-03-03. 22 distinct in-the-wild techniques identified; four-tier severity classification by attacker intent (Low/Medium/High/Critical). https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/

**[Wallace2024]** Eric Wallace, Kai Xiao, Reimar Leike, Lilian Weng, Johannes Heidecke, and Alex Beutel. 2024. The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions. arXiv:2404.13208.

**[Wang2025-CSUR]** Shang Wang, Tianqing Zhu, Bo Liu, Ming Ding, Dayong Ye, Wanlei Zhou, and Philip S. Yu. 2025. Unique Security and Privacy Threats of Large Language Models: A Comprehensive Survey. *ACM Computing Surveys* 58, 4 (2025), Article 83. https://doi.org/10.1145/3764113

**[Wang2026-SoK]** Peiran Wang, Xinfeng Li, Chong Xiang, Jinghuai Zhang, Ying Li, Lixia Zhang, Xiaofeng Wang, and Yuan Tian. 2026. The Landscape of Prompt Injection Threats in LLM Agents: From Taxonomy to Analysis. arXiv:2602.10453. Systematic review of 78 papers (37 attack, 41 defence), collected through October 2025; introduces the AgentPI benchmark.

**[Wei2023-Jailbroken]** Alexander Wei, Nika Haghtalab, and Jacob Steinhardt. 2023. Jailbroken: How Does LLM Safety Training Fail? In *Advances in Neural Information Processing Systems (NeurIPS 2023)*.

**[Wu2025]** Tong Wu, Shujian Zhang, Kaiqiang Song, Silei Xu, Sanqiang Zhao, Ravi Agrawal, Sathish Reddy Indurthi, Chong Xiang, Prateek Mittal, and Wenxuan Zhou. 2025. Instructional Segment Embedding: Improving LLM Safety with Instruction Hierarchy. arXiv:2410.09102. 13th International Conference on Learning Representations (ICLR 2025).

**[Xiang2024]** Chong Xiang, Tong Wu, Zexuan Zhong, David Wagner, Danqi Chen, and Prateek Mittal. 2024. Certifiably Robust RAG Against Retrieval Corruption. arXiv:2405.15556.

**[Zhan2024-InjecAgent]** Qiusi Zhan, Zhixiang Liang, Zifan Ying, and Daniel Kang. 2024. InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated LLM Agents. In *Findings of the Association for Computational Linguistics (ACL 2024)*, 10471–10506.

**[Zhan2025-Adaptive]** Qiusi Zhan, Richard Fang, Henil Shalin Panchal, and Daniel Kang. 2025. Adaptive Attacks Break Defenses Against Indirect Prompt Injection Attacks on LLM Agents. In *Findings of the Association for Computational Linguistics: NAACL 2025*. arXiv:2503.00061. Tests 8 non-architectural defences; does not evaluate Spotlighting or any architectural-isolation defence.

**[Zhang2025-ASB]** Hanrong Zhang, Jingyuan Huang, Kai Mei, Yifei Yao, Zhenting Wang, Chenlu Zhan, Hongwei Wang, and Yongfeng Zhang. 2025. Agent Security Bench (ASB): Formalizing and Benchmarking Attacks and Defenses in LLM-Based Agents. In *13th International Conference on Learning Representations (ICLR 2025)*. arXiv:2410.02644. Exact quote used in Section 9.2: "...with the highest average attack success rate of 84.30%, but limited effectiveness shown in current defenses" (Mixed Attack pattern, 3.22% refusal rate).

**[Zhang2025-RAGForensics]** Baolei Zhang, Haoran Xin, Minghong Fang, Zhuqing Liu, Biao Yi, Tong Li, and Zheli Liu. 2025. Traceback of Poisoning Attacks to Retrieval-Augmented Generation. In *ACM Web Conference 2025 (WWW '25)*, 2085–2097.

**[Zhong2026]** Yinan Zhong, Qianhao Miao, Yanjiao Chen, Jiangyi Deng, Yushi Cheng, and Wenyuan Xu. 2026. Attention is All You Need to Defend Against Indirect Prompt Injection Attacks in LLMs. In *Network and Distributed System Security Symposium (NDSS 2026)*. Introduces the "Rennervate" defense framework; arXiv:2512.08417.

**[Zhu2025-MELON]** Kaijie Zhu, Xianjun Yang, Jindong Wang, Wenbo Guo, and William Yang Wang. 2025. MELON: Provable Defense Against Indirect Prompt Injection Attacks in AI Agents. arXiv:2502.05174. ICML 2025.

**[ZombAIs]** Johann Rehberger. 2024. ZombAIs: Claude Computer Use C2 Hijack via Indirect Prompt Injection. Security blog. https://embracethered.com/blog/posts/2024/claude-computer-use-c2-zombai/

**[Zou2023-GCG]** Andy Zou, Zifan Wang, Nicholas Carlini, Milad Nasr, J. Zico Kolter, and Matt Fredrikson. 2023. Universal and Transferable Adversarial Attacks on Aligned Language Models. arXiv:2307.15043.

**[Zou2025-PoisonedRAG]** Wei Zou, Runpeng Geng, Binghui Wang, and Jinyuan Jia. 2025. PoisonedRAG: Knowledge Corruption Attacks to Retrieval-Augmented Generation of Large Language Models. In *34th USENIX Security Symposium (USENIX Security 25)*. arXiv:2402.07867.

---

*Vendor-page-only entries (PromptGuard, Llama Guard 3, cited in Table 12 without a bracket key) are vendor model-card releases rather than peer-reviewed publications; cite the current vendor model card at time of use rather than a fixed reference here, since these are living, frequently updated release artefacts.*
