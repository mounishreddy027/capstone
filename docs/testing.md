# Automated Testing Strategy

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Standard**: PDF Master Prompt Section 13

---

## 1. Test Architecture Overview

The test suite is structured into four distinct test layers with 100% testable mapping to Acceptance Criteria:

```
tests/
├── unit/                               # Fast isolated unit tests (no network calls)
│   ├── test_chunking.py                # AC-01: Clause-aware hierarchical chunking
│   ├── test_fusion.py                  # AC-03: Reciprocal Rank Fusion (RRF) math & tie-breaking
│   ├── test_schemas.py                 # AC-06, NFR-03: Pydantic schemas & PII redaction
│   ├── test_query_transform.py         # AC-07: Query decomposition & expansion
│   ├── test_config.py                  # NFR-04: Externalized YAML settings & toggles
│   └── test_generator.py               # NFR-05: Retries, timeouts, and fallbacks
│
├── integration/                        # Multi-component pipeline tests
│   └── test_retrieval.py               # AC-01, AC-03, AC-04: Hybrid search & reranking
│
├── end_to_end/                         # Full question-answering workflows
│   └── test_pipeline.py                # AC-02, AC-05: Grounded generation & abstention
│
└── evaluation/                         # Quality regression gates
    └── test_ragas_gate.py              # AC-09: Automated RAGAS threshold assertions
```

---

## 2. Test Execution Commands

```bash
# Run entire test suite
pytest tests/ -v

# Run unit tests only
pytest tests/unit/ -v

# Run with test coverage report
pytest --cov=src --cov-report=term-missing tests/

# Run RAGAS regression quality gate
pytest tests/evaluation/test_ragas_gate.py -v
```
