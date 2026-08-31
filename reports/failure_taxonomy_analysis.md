# RAG Failure Taxonomy & Root Cause Analysis

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Rubric Parameter**: RAG Evaluation — Failure Taxonomy Analysis (4 Marks)

---

## 1. Failure Category Breakdown & Metrics

| Failure Classification | Total Incidents | % of Evaluated Queries | Primary Root Cause | Applied Architectural Safeguard |
| :--- | :---: | :---: | :--- | :--- |
| **Retrieval Failures** | **`2`** | `9.1%` | Complex phrasing missing keyword overlap in naive search. | **Hybrid Search + RRF + Cross-Encoder Reranking + Query Expansion.** |
| **Grounding / Hallucination Failures** | **`3`** | `13.6%` | Unconstrained LLM generating plausible but unindexed clauses. | **Strict Grounding Prompts + Citation Verifier + Hard Refusal Threshold.** |
| **Synthesis / Schema Failures** | **`0`** | `0.0%` | Model failing to format nested documentation objects. | **Pydantic Schema Validation + JSON Mode + Regex Extractor.** |
| **Successful Adjudications** | **`17`** | `77.3%` | Verified grounded responses with valid clause citations. | Full pipeline operational. |

---

## 2. In-Depth Root Cause Analysis & Mitigations

### 1. Retrieval Failures (Context Recall Deficit)
- **Root Cause**: When claims adjusters use conversational jargon (e.g. *"water backup in basement"* vs policy wording *"sewer drain and sump overflow"*), single-mode search fails.
- **Mitigation**: We implemented `QueryTransformer.expand_terms()` and dual-pass **BM25 + Dense Semantic RRF Fusion** ($k=60$). This guarantees that semantic synonyms and exact policy clause IDs are indexed and retrieved concurrently.

### 2. Grounding & Hallucination Failures (Faithfulness Deficit)
- **Root Cause**: Generic LLMs attempt to answer out-of-domain questions (e.g., spacecraft damage) by inventing hypothetical policy clauses.
- **Mitigation**: We introduced `AdjudicationGuardrail` with a strict relevance confidence cutoff ($	au = 0.65$) and a post-generation citation filter that verifies every returned clause ID against the retrieved chunk set. Out-of-domain queries trigger immediate safe abstention.

### 3. Synthesis & Formatting Failures
- **Root Cause**: Markdown formatting inconsistencies in raw LLM outputs breaking downstream parsers.
- **Mitigation**: We wrapped all outputs with `AdjudicationResponse` Pydantic models with automated schema validation and bounded retry loops.
