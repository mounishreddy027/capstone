# Rubric-to-Engineering Mapping Specification

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Rubric Structure**: 21 parameters across 6 categories (100 Marks)

---

### Category 1: Business & Requirements (15 Marks)

| Parameter | Max Marks | Implemented Feature | Primary Code / Artifact | Test Verification | Committed Evidence |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Business-case clarity** | 5 | Formal business case with personas, corpus typology, ROI & workflows | `docs/business-case.md` | Doc inspection | `docs/business-case.md` |
| **AC definition** | 5 | Testable acceptance criteria AC-01 to AC-10 | `specs/acceptance-criteria.md` | `tests/unit/test_config.py` | `specs/acceptance-criteria.md` |
| **Domain rules & guardrails** | 5 | Citation requirement, strict abstention policy, advice disclaimer | `docs/guardrail-policy.md` | `tests/end_to_end/test_pipeline.py` | `docs/guardrail-policy.md`, `reports/sample_refusals.json` |

---

### Category 2: Ingestion & Indexing (15 Marks)

| Parameter | Max Marks | Implemented Feature | Primary Code / Artifact | Test Verification | Committed Evidence |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Chunking strategy + rationale** | 6 | Clause-aware hierarchical chunking preserving legal sections & IDs | `src/ingestion/chunker.py`, `docs/chunking-strategy.md` | `tests/unit/test_chunking.py` | `docs/chunking-strategy.md` |
| **Embedding selection** | 4 | MTEB-benchmarked rationale for `BAAI/bge-small-en-v1.5` | `docs/embedding-selection.md` | Model load verification | `docs/embedding-selection.md` |
| **Vector store & indexing** | 5 | Idempotent indexing of $\ge 30$ docs with rich metadata schema | `src/ingestion/indexer.py`, `scripts/run_ingestion.py` | `tests/integration/test_retrieval.py` | `data_cache/chroma_db/`, `data/synthetic_corpus/` |

---

### Category 3: Retrieval Quality (25 Marks)

| Parameter | Max Marks | Implemented Feature | Primary Code / Artifact | Test Verification | Committed Evidence |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Hybrid search** | 7 | Combined BM25 lexical search and dense semantic vector search | `src/retrieval/lexical_search.py`, `src/retrieval/semantic_search.py` | `tests/integration/test_retrieval.py` | Pipeline logs |
| **RRF fusion** | 4 | Reciprocal Rank Fusion ($k=60$) rank blending algorithm | `src/retrieval/fusion.py` | `tests/unit/test_fusion.py` | `tests/unit/test_fusion.py` |
| **Reranking** | 7 | Cross-Encoder reranker scoring top candidates for high precision | `src/retrieval/reranker.py` | `tests/integration/test_retrieval.py` | Pipeline evaluation logs |
| **Query transformation** | 4 | Query rewrite, synonym expansion, and sub-query decomposition | `src/retrieval/query_transform.py` | `tests/unit/test_query_transform.py` | `tests/unit/test_query_transform.py` |
| **Retrieval config** | 3 | Externalized YAML parameters (top-K, thresholds, RRF constant) | `config/retrieval_config.yaml` | `tests/unit/test_config.py` | `config/retrieval_config.yaml` |

---

### Category 4: Generation & Grounding (15 Marks)

| Parameter | Max Marks | Implemented Feature | Primary Code / Artifact | Test Verification | Committed Evidence |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Clause-level citations** | 6 | Mandatory `[Doc, Section, Clause]` citations in every answer | `src/generation/generator.py` | `tests/end_to_end/test_pipeline.py` | `reports/sample_adjudications.json` |
| **Faithfulness / abstention** | 5 | Grounding prompt & refusal path when context confidence $< 0.65$ | `src/generation/guardrails.py`, `src/generation/prompts.py` | `tests/end_to_end/test_pipeline.py` | `reports/sample_refusals.json` |
| **Structured output** | 4 | Validated Pydantic schema (`AdjudicationResponse`) | `src/models/schemas.py` | `tests/unit/test_schemas.py` | Pydantic JSON schema |

---

### Category 5: RAG Evaluation (20 Marks)

| Parameter | Max Marks | Implemented Feature | Primary Code / Artifact | Test Verification | Committed Evidence |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Golden set** | 5 | $\ge 20$ Q/A pairs with reference answers and context clauses | `data/golden_eval_set.json` | Dataset validation test | `data/golden_eval_set.json` |
| **RAGAS metrics (Deterministic)** | 8 | Precision, Recall, Faithfulness, Relevancy computed with Gemini | `evaluation/ragas_evaluator.py` | `tests/evaluation/test_ragas_gate.py` | `reports/ragas_eval_report.json` |
| **Failure taxonomy** | 4 | Classification: Retrieval vs Grounding vs Synthesis failures | `evaluation/failure_analyzer.py` | Report generation test | `reports/failure_taxonomy_analysis.md` |
| **Reproducible harness** | 3 | Single-command deterministic evaluation script | `scripts/run_evaluation.py` | Script execution | `scripts/run_evaluation.py` |

---

### Category 6: Model Selection & Engineering (10 Marks)

| Parameter | Max Marks | Implemented Feature | Primary Code / Artifact | Test Verification | Committed Evidence |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **$\ge 2$ LLMs compared (Deterministic)** | 4 | Comparative evaluation of Gemini Flash vs Gemini Pro with rationale | `evaluation/llm_comparator.py` | Comparator execution | `reports/llm_comparison_report.md` |
| **Reproducibility / secrets** | 4 | `.env.example`, `health_check.py`, no committed secrets | `.env.example`, `scripts/health_check.py` | `scripts/health_check.py` | Clean repo audit |
| **Cost & latency** | 2 | Representative query token usage, latency & cost breakdown | `docs/cost-latency-analysis.md` | Inspection | `docs/cost-latency-analysis.md` |

**Total Score: 100 Marks | Grade Band Target: Distinction ($\ge 90$)**
