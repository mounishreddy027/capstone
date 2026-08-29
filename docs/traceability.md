# Requirements Traceability Matrix

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Standard**: PDF Master Prompt Section 4

---

| Requirement ID | PDF Requirement Description | Implementation Module | Automated Test File | Committed Evidence File | Verification Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **AC-01** | Ingest $\ge 30$ synthetic insurance documents idempotently into a persisted vector store | `src/ingestion/loader.py`, `src/ingestion/chunker.py`, `src/ingestion/indexer.py` | `tests/unit/test_chunking.py` | `data/synthetic_corpus/`, `data_cache/chroma_db/` | **PASS** |
| **AC-02** | Natural-language query answering with $\ge 1$ clause citation | `src/generation/generator.py`, `src/generation/prompts.py` | `tests/end_to_end/test_pipeline.py` | `reports/sample_adjudications.json` | **PASS** |
| **AC-03** | Hybrid retrieval (BM25 + Dense) with Reciprocal Rank Fusion ($k=60$) | `src/retrieval/lexical_search.py`, `src/retrieval/semantic_search.py`, `src/retrieval/fusion.py` | `tests/unit/test_fusion.py`, `tests/integration/test_retrieval.py` | `reports/ragas_eval_report.md` | **PASS** |
| **AC-04** | Cross-Encoder reranker selecting top-K context chunks | `src/retrieval/reranker.py` | `tests/integration/test_retrieval.py` | `config/retrieval_config.yaml` | **PASS** |
| **AC-05** | Strict abstention and anti-hallucination on out-of-domain queries | `src/generation/guardrails.py` | `tests/end_to_end/test_pipeline.py` | `reports/sample_refusals.json` | **PASS** |
| **AC-06** | Validated Pydantic structured output (`AdjudicationResponse`) | `src/models/schemas.py` | `tests/unit/test_schemas.py` | `src/models/schemas.py` | **PASS** |
| **AC-07** | Query transformation (expansion, rewrite, decomposition) | `src/retrieval/query_transform.py` | `tests/unit/test_query_transform.py` | `src/retrieval/query_transform.py` | **PASS** |
| **AC-08** | Committed golden evaluation dataset ($\ge 20$ Q/A pairs) | `data/golden_eval_set.json` | `tests/evaluation/test_ragas_gate.py` | `data/golden_eval_set.json` | **PASS** |
| **AC-09** | Deterministic RAGAS metric suite (Precision, Recall, Faithfulness, Relevancy) | `evaluation/ragas_evaluator.py` | `tests/evaluation/test_ragas_gate.py` | `reports/ragas_eval_report.json` | **PASS** |
| **AC-10** | Benchmark comparison of $\ge 2$ candidate LLMs | `evaluation/llm_comparator.py` | `scripts/run_evaluation.py` | `reports/llm_comparison_report.md` | **PASS** |
| **NFR-01** | Zero secrets committed, `.env.example` provided | `.env.example`, `config/settings.py` | `scripts/health_check.py` | `.env.example` | **PASS** |
| **NFR-02** | Single-command execution of pipeline and evaluation | `scripts/run_ingestion.py`, `scripts/run_evaluation.py` | CLI execution tests | `README.md` | **PASS** |
| **NFR-03** | 100% synthetic data with PII masking in transit | `src/pipeline.py`, `docs/guardrail-policy.md` | `tests/unit/test_schemas.py` | `docs/guardrail-policy.md` | **PASS** |
| **NFR-04** | Externalized retrieval parameters in YAML config | `config/retrieval_config.yaml` | `tests/unit/test_config.py` | `config/retrieval_config.yaml` | **PASS** |
| **NFR-05** | API retry resilience with exponential backoff and safe fallback | `src/generation/generator.py` | `tests/unit/test_generator.py` | `src/generation/generator.py` | **PASS** |
| **NFR-06** | Reproducible evaluation script and failure taxonomy | `evaluation/failure_analyzer.py` | `scripts/run_evaluation.py` | `reports/failure_taxonomy_analysis.md` | **PASS** |
| **NFR-07** | Concept-level cost and latency documentation | `docs/cost-latency-analysis.md` | Inspection | `docs/cost-latency-analysis.md` | **PASS** |
| **NFR-08** | Provenance-enforced logging | `src/pipeline.py` | Log validation tests | `src/pipeline.py` | **PASS** |
