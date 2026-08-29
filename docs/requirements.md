# Requirements Extraction Catalog

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Domain**: Insurance — Claims Adjudication  
**Standard**: PDF Master Prompt Section 3

---

| Requirement ID | Exact Requirement Meaning | Category | Priority | Source in PDF | Implementation Location | Test Required | Evidence Required | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **REQ-001** | Ingest $\ge 30$ synthetic insurance documents idempotently into a persisted vector index | Ingestion | Critical | Sec 5.1 (AC-01) | `src/ingestion/loader.py`, `src/ingestion/indexer.py` | `tests/unit/test_chunking.py` | `data_cache/chroma_db/` | PASS |
| **REQ-002** | Natural-language query answering with $\ge 1$ clause-level citation per answer | Generation | Critical | Sec 5.1 (AC-02) | `src/generation/generator.py` | `tests/end_to_end/test_pipeline.py` | `reports/sample_adjudications.json` | PASS |
| **REQ-003** | Hybrid retrieval combining BM25 and semantic dense search fused with RRF ($k=60$) | Retrieval | Critical | Sec 5.1 (AC-03) | `src/retrieval/fusion.py`, `src/retrieval/lexical_search.py` | `tests/unit/test_fusion.py` | `tests/integration/test_retrieval.py` | PASS |
| **REQ-004** | Cross-Encoder reranker selecting final top-K context chunks | Retrieval | Critical | Sec 5.1 (AC-04) | `src/retrieval/reranker.py` | `tests/integration/test_retrieval.py` | Eval logs | PASS |
| **REQ-005** | Strict abstention / refusal when corpus does not support an answer or confidence $< \tau$ | Guardrails | Critical | Sec 5.1 (AC-05) | `src/generation/guardrails.py` | `tests/end_to_end/test_pipeline.py` | `reports/sample_refusals.json` | PASS |
| **REQ-006** | Validated Pydantic structured output (`AdjudicationResponse`) | Generation | Critical | Sec 5.1 (AC-06) | `src/models/schemas.py` | `tests/unit/test_schemas.py` | Schema validator logs | PASS |
| **REQ-007** | Query transformation (expansion, rewrite, decomposition) for complex queries | Retrieval | High | Sec 5.1 (AC-07) | `src/retrieval/query_transform.py` | `tests/unit/test_query_transform.py` | Transformation traces | PASS |
| **REQ-008** | Committed golden evaluation set ($\ge 20$ Q/A pairs with expected contexts and AC-NN tags) | Evaluation | Critical | Sec 5.1 (AC-08) | `data/golden_eval_set.json` | Automated count & validation | `data/golden_eval_set.json` | PASS |
| **REQ-009** | Deterministic RAGAS metric suite (Precision, Recall, Faithfulness, Relevancy) | Evaluation | Critical | Sec 5.1 (AC-09) | `evaluation/ragas_evaluator.py` | `tests/evaluation/test_ragas_gate.py` | `reports/ragas_eval_report.json` | PASS |
| **REQ-010** | Benchmark comparison of $\ge 2$ candidate LLMs with selection rationale | Evaluation | Critical | Sec 5.1 (AC-10) | `evaluation/llm_comparator.py` | `scripts/run_evaluation.py` | `reports/llm_comparison_report.md` | PASS |
| **REQ-011** | Zero hardcoded secrets, configuration via environment variables and `.env.example` | Security | Critical | Sec 5.2 (NFR-01) | `.env.example`, `config/settings.py` | `scripts/health_check.py` | Git secret scan | PASS |
| **REQ-012** | Single-command end-to-end execution for pipeline and evaluation | DevOps | High | Sec 5.2 (NFR-02) | `scripts/run_ingestion.py`, `scripts/run_evaluation.py` | CLI execution tests | `README.md` | PASS |
| **REQ-013** | 100% synthetic data with PII masking in logs | Privacy | High | Sec 5.2 (NFR-03) | `src/pipeline.py`, `docs/guardrail-policy.md` | Log inspection tests | `data/synthetic_corpus/` | PASS |
| **REQ-014** | Externalized retrieval parameters in YAML configuration | Architecture | Medium | Sec 5.2 (NFR-04) | `config/retrieval_config.yaml` | `tests/unit/test_config.py` | `config/retrieval_config.yaml` | PASS |
| **REQ-015** | Exponential backoff retries and graceful fallback on API provider failures | Resilience | High | Sec 5.2 (NFR-05) | `src/generation/generator.py` | `tests/unit/test_generator.py` | Retry logs | PASS |
| **REQ-016** | Reproducible evaluation script and failure-taxonomy analysis | Evaluation | High | Sec 5.2 (NFR-06) | `evaluation/failure_analyzer.py` | Execution check | `reports/failure_taxonomy_analysis.md` | PASS |
| **REQ-017** | Concept-level cost and latency analysis for representative queries | Performance | Medium | Sec 5.2 (NFR-07) | `docs/cost-latency-analysis.md` | Inspection | `docs/cost-latency-analysis.md` | PASS |
| **REQ-018** | Provenance-enforced query/answer logging | Observability | Medium | Sec 5.2 (NFR-08) | `src/pipeline.py` | Pipeline logs | Log traces | PASS |
