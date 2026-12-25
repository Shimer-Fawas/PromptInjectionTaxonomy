# Search strategy (PRISMA-S)

| Database | Platform / interface | Date searched | Fields | Limits | Records |
|---|---|---|---|---|---|
| Scopus |  | 2026-12-03 |  |  | 859 |
| arXiv |  | 2026-12-03 |  |  | 1210 |
| DBLP | dblp SPARQL endpoint (sparql.dblp.org) | 2026-12-03 | title | publication year 2022-2026 | 667 |


## Scopus

Platform:   
Date searched: 2026-12-03  
Records retrieved: 859

```
TITLE-ABS("prompt injection*" OR "prompt hijack*" OR "goal hijack*" OR "instruction injection*" OR "prompt leak*") AND TITLE-ABS(llm* OR "language model*" OR "foundation model*" OR gpt* OR chatbot* OR agent* OR "generative AI" OR "artificial intelligence" OR ai OR multimodal) AND PUBYEAR > 2021 AND PUBYEAR < 2027
```


## arXiv

Platform:   
Date searched: 2026-12-03  
Records retrieved: 1210

```
(abs:"prompt injection" OR abs:"prompt injections" OR abs:"prompt hijacking" OR abs:"goal hijacking" OR abs:"instruction injection" OR abs:"prompt leaking" OR abs:"prompt leakage" OR ti:"prompt injection" OR ti:"prompt injections") AND (abs:LLM OR abs:LLMs OR abs:"language model" OR abs:"language models" OR abs:GPT OR abs:agent OR abs:agents OR abs:chatbot OR abs:"generative AI" OR abs:"artificial intelligence" OR abs:AI OR abs:multimodal) AND submittedDate:[202201010000 TO 202612312359]
```


## DBLP

Platform: dblp SPARQL endpoint (sparql.dblp.org)  
Date searched: 2026-12-03  
Records retrieved: 667

```
prompt|goal|instruction injection|hijack|leak
```


DBLP query as executed on the SPARQL endpoint (reproduces dblp's title search semantics: OR within groups, AND between groups, prefix match):

```sparql
PREFIX dblp: <https://dblp.org/rdf/schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?p ?t ?y (SAMPLE(?d) AS ?doi) (SAMPLE(?v) AS ?venue) (SAMPLE(?typ) AS ?type)
       (SAMPLE(?ee) AS ?url) (GROUP_CONCAT(DISTINCT ?an; separator="; ") AS ?authors)
WHERE {
  ?p dblp:title ?t ; dblp:yearOfPublication ?y .
  FILTER(?y >= "2022"^^xsd:gYear && ?y <= "2026"^^xsd:gYear)
  FILTER(REGEX(?t, "(^|[^a-z])(prompt|goal|instruction)", "i")
      && REGEX(?t, "(^|[^a-z])(injection|hijack|leak)", "i"))
  OPTIONAL { ?p dblp:doi ?d }
  OPTIONAL { ?p dblp:publishedIn ?v }
  OPTIONAL { ?p dblp:bibtexType ?typ }
  OPTIONAL { ?p dblp:primaryDocumentPage ?ee }
  OPTIONAL { ?p dblp:authoredBy ?a . ?a dblp:primaryCreatorName ?an }
} GROUP BY ?p ?t ?y
```
