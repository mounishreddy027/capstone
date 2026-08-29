# Acceptance Criteria Specifications

Project: **Claims Adjudication Policy Assistant (AAIE_016_INS)**  
Domain: **Insurance — Claims Adjudication**

---

### [AC-01] Corpus Ingestion & Idempotent Indexing
- **Specification**: The ingestion pipeline must parse, chunk, embed, and index a synthetic claims-adjudication policy corpus consisting of at least 30 distinct policy documents (including auto, property, health, exclusion schedules, documentation checklists, and settlement calculation rules) into a persisted vector index.
- **Idempotency**: Running the ingestion script multiple times against the same corpus must produce consistent indices without duplicate entries or index corruption.
- **Verification**: `tests/unit/test_chunking.py`, `tests/integration/test_retrieval.py`
- **Status**: IMPLEMENTED

---

### [AC-02] Grounded Query Answering with Clause-Level Citations
- **Specification**: A user can submit a natural-language claims policy query and receive an answer grounded strictly in the retrieved corpus chunks. Every affirmative answer must contain at least one verifiable clause-level citation in the format `[Document Title, Section X, Clause Y.Z]`.
- **Verification**: `tests/integration/test_retrieval.py`, `tests/end_to_end/test_pipeline.py`
- **Status**: IMPLEMENTED

---

### [AC-03] Hybrid Search & Reciprocal Rank Fusion (RRF)
- **Specification**: The retrieval pipeline must execute dual search mechanisms:
  1. Lexical retrieval using BM25 (`rank_bm25`).
  2. Dense semantic retrieval using Sentence-Transformers embeddings.
  Both result lists must be fused using Reciprocal Rank Fusion ($RRF\_Score = \sum \frac{1}{k + rank_i}$) with default $k=60$.
- **Verification**: `tests/unit/test_fusion.py`, `tests/integration/test_retrieval.py`
- **Status**: IMPLEMENTED

---

### [AC-04] Cross-Encoder Reranking
- **Specification**: Top candidates retrieved from the RRF fusion stage must be re-scored by a Cross-Encoder reranker (`cross-encoder/ms-marco-MiniLM-L-6-v2`) to produce the final top-K high-precision context chunks passed to the generator.
- **Verification**: `tests/integration/test_retrieval.py`
- **Status**: IMPLEMENTED

---

### [AC-05] Strict Abstention & Anti-Hallucination
- **Specification**: When a query cannot be answered from the corpus (e.g., out-of-domain, unsupported policy, missing documentation), the system must flag low confidence and trigger an explicit abstention response rather than fabricating or guessing policy terms.
- **Verification**: `tests/end_to_end/test_pipeline.py`, `reports/sample_refusals.json`
- **Status**: IMPLEMENTED

---

### [AC-06] Validated Structured Output Schema
- **Specification**: All pipeline outputs must be validated against a Pydantic schema (`AdjudicationResponse`) returning:
  - `answer_text`: Grounded explanation
  - `applicable_clauses`: List of identified clauses
  - `coverage_conditions`: Extracted eligibility and coverage criteria
  - `required_documentation`: Mandatory checklists
  - `citations`: Exact clause-level citation identifiers
  - `confidence_score`: Float between 0.0 and 1.0
  - `abstention_flag`: Boolean indicating whether the query was refused
  - `conflict_notes`: Any identified tensions between coverage and exclusion clauses
- **Verification**: `tests/unit/test_schemas.py`
- **Status**: IMPLEMENTED

---

### [AC-07] Query Transformation for Multi-Part / Ambiguous Inquiries
- **Specification**: Compound or ambiguous user questions must undergo query transformation (expansion, re-writing, and sub-query decomposition) prior to retrieval to maximize recall across distinct policy clauses.
- **Verification**: `tests/unit/test_query_transform.py`, `tests/integration/test_retrieval.py`
- **Status**: IMPLEMENTED

---

### [AC-08] Committed Golden Evaluation Dataset
- **Specification**: A committed dataset (`data/golden_eval_set.json`) containing $\ge 20$ realistic claims adjudication scenarios with reference answers, expected context clauses, and explicit `AC-NN` tag mappings must be maintained in the repository.
- **Verification**: Deterministic check in `reports/final-compliance-audit.md`
- **Status**: IMPLEMENTED

---

### [AC-09] Deterministic RAGAS Metric Suite
- **Specification**: The evaluation harness must compute and record the 4 core RAGAS metrics: Context Precision, Context Recall, Faithfulness, and Answer Relevancy using Gemini as LLM-judge. Results must be saved in `reports/ragas_eval_report.json` and `reports/ragas_eval_report.md`.
- **Verification**: `scripts/run_evaluation.py`, `tests/evaluation/test_ragas_gate.py`
- **Status**: IMPLEMENTED

---

### [AC-10] Multi-Model Benchmark Comparison
- **Specification**: The repository must contain an empirical benchmark comparing at least two Gemini model candidates (e.g., `gemini-1.5-flash` vs `gemini-1.5-pro`) on the custom golden eval set with full latency, cost, and qualitative selection rationale committed to `reports/llm_comparison_report.md`.
- **Verification**: `reports/llm_comparison_report.md`
- **Status**: IMPLEMENTED
