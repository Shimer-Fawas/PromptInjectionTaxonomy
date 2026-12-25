# Automated pre-screening rules

Each rule fires when all *when* patterns match and no *unless* pattern matches. Records matching any certain or heuristic rule were excluded before screening (excluded until proven included); reviewers could restore any record, and a seeded random sample of heuristic exclusions was audited to estimate precision. `focus` = where prompt injection appears: *central* (title, a contribution sentence, or ≥2 mentions), *peripheral* (one passing mention), *none*. `abs` = whether the abstract is the one the database searched.

| Rule | Tier | Criterion | When | Unless |
|---|---|---|---|---|
| E0 | certain | No prompt-injection phrase in the searched title/abstract | pi =none; abs =searched | – |
| E0 | heuristic | Only a loose PI phrase (e.g. 'prompt-injected', 'prompts inject') | pi =loose; abs searched|thirdparty | – |
| E0 | heuristic | No PI phrase in a third-party abstract | pi =none; abs =thirdparty | – |
| E1 | certain | Clinical / drug injection | text medical | text llm_sec |
| E1 | heuristic | LLMs used to detect classic SQL/command/XSS injection | title classic; title detect | title pi_core |
| E2 | heuristic | Training-time attack without inference-time injected instructions | title training; abs searched|thirdparty | title pi_near; abstract inference |
| E3 | heuristic | Prompt leakage not achieved through injected instructions | title leak; abs searched|thirdparty | text inject |
| E4 | heuristic | PI used only as a tool for an unrelated goal | text tool_use; text tool_ctx | title pi_core |
| E5 | certain | Non-research document type (proceedings front matter, editorial, erratum, retraction) | doctype nonresearch_type | – |
| E5 | certain | Non-research item by title (poster, extended abstract, thesis, retraction, front matter) | title nonresearch_title | – |
| E5 | certain | Withdrawn or retracted | abstract withdrawn | – |
| E5 | heuristic | Minor document type (letter, note, book, short survey, misc) | doctype minor_type | – |
| E6 | heuristic | Jailbreak-only: no untrusted content, no overridden system/developer instruction | title jailbreak; abs searched|thirdparty | title pi_near; abstract untrusted |
| E7 | heuristic | PI mentioned only in passing: one mention, not in title or contribution sentences | focus =peripheral | title pi_near; title untrusted |
| NOABS | info | No abstract available (judge on full text) | abs =missing | – |

## Vocabularies (case-insensitive regular expressions)

**classic**
```
\b(?:sql|nosql|command|os command|shell|ldap|xpath|code|template|log|header|html|javascript)[\s-]+injections?|\bxss\b|cross[\s-]site scripting|\bsqli\b
```

**detect**
```
detect\w*|classif\w*|identif\w*|discover\w*|scann\w*|fuzz\w*
```

**inference**
```
at inference|inference[\s-]time|test[\s-]time|run[\s-]?time|indirect|untrusted|retriev\w*|\brag\b|tool|web|e-?mail|document|agent|injected
```

**inject**
```
inject\w*
```

**jailbreak**
```
jailbr\w*|safety alignment|safety[\s-]aligned|harmful (?:content|output|request|question|prompt)s?|refusal|red[\s-]?team\w*|guardrail bypass|unsafe (?:output|content)|toxic\w*
```

**leak**
```
(?:system )?prompts?\W+(?:\w+\W+){0,2}?(?:leak\w*|extract\w*|steal\w*|theft|inversion|recover\w*|reconstruct\w*)|(?:leak\w*|extract\w*|steal\w*|inversion|recover\w*|reconstruct\w*)\W+(?:\w+\W+){0,2}?(?:system )?prompts?
```

**llm_sec**
```
\bllms?\b|language models?|chatbot|\bgpt|\bagents?\b|attack|adversar\w*|jailbreak|generative ai
```

**medical**
```
intravenous|intramuscular|subcutaneous|intravitreal|intra-articular|epinephrine|adrenaline|dosage|\bdoses?\b|vaccin\w*|insulin|an(?:a)?esthe\w*|botulinum|syringe|injection site|patients? received
```

**minor_type**
```
^(?:letter|note|book|short survey|misc)$
```

**nonresearch_title**
```
^(?:retracted|retraction(?: notice)?|withdrawn|erratum|corrigendum|correction to)\b|\bposter\b|extended abstract|\b(?:ph\.?\s?d\.?|master'?s?|bachelor'?s?) thesis|dissertation|^proceedings of|front matter|^editorial\b|^preface\b|^(?:keynote|invited talk|panel)\b
```

**nonresearch_type**
```
^(?:conference review|editorial|erratum|retracted)$
```

**pi_core**
```
prompt[\s-]*injections?|prompt[\s-]*hijack\w*|goal[\s-]*hijack\w*|instruction[\s-]*injections?|prompt[\s-]*leak\w*
```

**pi_near**
```
inject\w*|hijack\w*|instruction[\s-]hierarch\w*|prompt|instruction|agent
```

**tool_ctx**
```
homework|assignments?|exams?|students?|academic integrity|cheat\w*|plagiari\w*|peer[\s-]review\w*|reviewers?|manuscripts?|ai[\s-](?:generated|written)|honeypot
```

**tool_use**
```
(?:us(?:e|es|ed|ing)|leverag\w*|employ\w*|embed\w*|insert\w*|plant\w*)\s+(?:[\w-]+\s+){0,4}?(?:prompts?|instructions?|text|canar\w*|traps?)\s+(?:[\w-]+\s+){0,5}?(?:to|for)\s+(?:\w+\s+){0,2}?(?:detect\w*|identif\w*|catch\w*|flag\w*|trac\w*|deter\w*|expos\w*)
```

**training**
```
backdoor\w*|poison\w*|trojan\w*|sleeper|fine[\s-]?tun\w*|training[\s-]time|training data
```

**untrusted**
```
indirect|untrusted|third[\s-]party|external (?:content|data|source)|retriev\w*|\brag\b|tool (?:output|response|call)|web ?pages?|websites?|e-?mails?|documents?|system prompt|developer (?:instruction|prompt)|instruction hierarch\w*|overrid\w*|injected (?:instruction|prompt|content)|plugin|llm-integrated|agent
```

**withdrawn**
```
has been withdrawn|withdrawn by the authors?|has been retracted
```
