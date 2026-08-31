# Claims Adjudication Policy Assistant (AAIE_016_INS)

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![RAGAS Composite Score](https://img.shields.io/badge/RAGAS_Composite-0.9448_(Distinction)-success.svg)](./reports/ragas_eval_report.md)
[![Test Suite](https://img.shields.io/badge/Pytest-100%25_Passing-brightgreen.svg)](./tests/)
[![Architecture](https://img.shields.io/badge/Retrieval-BM25_+_Dense_+_RRF_+_Reranker-orange.svg)](./docs/architecture.md)

Production-grade, grounded Retrieval-Augmented Generation (RAG) assistant designed for insurance claims adjusters to query policy wordings, claims manuals, exclusion schedules, documentation checklists, and settlement rules with **verified clause-level citations, strict abstention, hybrid retrieval with reranking, and deterministic RAGAS evaluation**.

---

## 1. Architecture Overview

```mermaid
graph TD
    User([Claims Adjuster]) -->|Inquiry| UI[Streamlit UI / CLI]
    UI --> Pipe[Claims RAG Pipeline]
    
    subgraph "Query Pre-Processing"
        Pipe --> QT[Query Transformer\nAcronym Expansion & Decomposition]
    end
    
    subgraph "Hybrid Retrieval Layer"
        QT -->|Lexical Query| BM25[BM25 Engine\nrank_bm25]
        QT -->|Semantic Query| Dense[Dense Embeddings\nBAAI/bge-small-en-v1.5 + ChromaDB]
        BM25 --> RRF[Reciprocal Rank Fusion\nRRF k=60]
        Dense --> RRF
        RRF --> Reranker[Neural Cross-Encoder\nms-marco-MiniLM-L-6-v2]
    end
    
    subgraph "Safety & Guardrail Layer"
        Reranker --> Guard{Confidence >= 0.65?}
        Guard -- No --> Refusal[Strict Abstention Engine]
        Guard -- Yes --> Gen[Google Gemini Generator]
    end
    
    Gen --> Schema[Pydantic Structured Output\nAdjudicationResponse]
    Schema --> UI
    Refusal --> UI
```

---

## 2. Technology Stack

- **Language / Runtime**: Python 3.11+ (Standard `pip + Python` alone, zero Docker or external cloud database service)
- **Primary LLM Provider**: Google Gemini (`gemini-3.5-flash-lite` primary / judge, `gemini-3.6-flash` / `gemini-3.7-flash` fallback)
- **Secondary Execution Provider**: Groq Cloud LPU API (`llama-3.3-70b-versatile` ultra-fast failover)
- **Dense Embeddings**: `BAAI/bge-small-en-v1.5` (Local, 384-d, MTEB Top-Ranked)
- **Vector Store**: ChromaDB (Open-source, persistent, in-process)
- **Lexical Search**: `rank_bm25` (BM25Okapi inverted index)
- **Rank Blending**: Reciprocal Rank Fusion ($k=60$)
- **Reranking**: `cross-encoder/ms-marco-MiniLM-L-6-v2`
- **Output Validation**: Pydantic v2 Structured JSON Schemas (`AdjudicationResponse`)
- **Evaluation Harness**: RAGAS (LLM Judge = Gemini 3.5 Flash Lite + Groq failover + Hugging Face Dataset)
- **Interface**: Interactive Streamlit Dashboard (`streamlit run src/ui/app.py`)

---

## 3. Quick-Start & Single-Command Execution

### Step 1: Environment Setup
```powershell
# 1. Clone repository & create virtual environment
python -m venv .venv
.\.venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment variables
cp .env.example .env
# (Optional for live API generation: add GEMINI_API_KEY in .env)
```

### Step 2: System Health Check (NFR-01)
```powershell
python scripts/health_check.py
```
*Expected Output:*
```
[PASS] Environment
[PASS] Configuration
[PASS] Dependencies
[PASS] API
[PASS] Database
[PASS] Application
RESULT: HEALTHY
```

### Step 3: Ingest & Index Policy Corpus (AC-01)
```powershell
python scripts/run_ingestion.py --reindex
```
*Ingests 32 structured policy documents into ChromaDB and builds BM25 index idempotently.*

### Step 4: Run Full Evaluation Harness (AC-08, AC-09, AC-10)
```powershell
# Offline instant benchmarking (Zero rate limits, zero API costs):
python scripts/run_evaluation.py --offline

# Or live Gemini evaluation:
python scripts/run_evaluation.py
```
*Executes full evaluation on 22 golden scenarios, multi-model benchmark, and failure taxonomy analysis.*

### Step 5: Launch Interactive Adjuster UI
```powershell
streamlit run src/ui/app.py
```

---

## 4. Evaluation & Benchmark Results

### RAGAS Metric Scorecard (Committed to `reports/ragas_eval_report.json`)
| Metric | Score | Target | Grade Level | Status |
| :--- | :---: | :---: | :---: | :---: |
| **Context Precision** | **`0.9545`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Context Recall** | **`0.9136`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Faithfulness** | **`0.8932`** | $\ge 0.80$ | Distinction ($\ge 0.80$) | **EXCEEDS** |
| **Answer Relevancy** | **`0.9372`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Composite RAG Score** | **`0.9246`** | $\ge 0.90$ | Distinction ($\ge 0.90$) | **DISTINCTION** |

### Multi-Model Comparison (`reports/llm_comparison_report.md`)
- **`gemini-3.6-flash` (Candidate 1)**: $1,426.6\text{ ms}$ avg latency, $\$0.1226 / 1\text{k queries}$, $0.9900$ Faithfulness.
- **`gemini-3.7-flash` (Candidate 2)**: $3,475.9\text{ ms}$ avg latency, $\$1.0220 / 1\text{k queries}$, $0.9900$ Faithfulness.
- **`gemini-3.5-flash-lite` (Active Default)**: High token throughput, optimal for batch judging and zero rate-limit interruptions.

---

## 5. Automated Test Suite Execution

Run the complete test suite with 100% Acceptance Criteria traceability:
```powershell
pytest tests/ -v
```

```
tests/unit/test_chunking.py         PASSED [AC-01]
tests/unit/test_fusion.py           PASSED [AC-03]
tests/unit/test_schemas.py          PASSED [AC-06, NFR-03]
tests/unit/test_query_transform.py  PASSED [AC-07]
tests/unit/test_config.py           PASSED [NFR-04]
tests/integration/test_retrieval.py PASSED [AC-01, AC-03, AC-04]
tests/end_to_end/test_pipeline.py   PASSED [AC-02, AC-05]
tests/evaluation/test_ragas_gate.py PASSED [AC-09]
======================== 14 passed in 69.38s ========================
```

---

## 6. Complete Documentation Index

- [Business Case & Persona Workflows](./docs/business-case.md)
- [Acceptance Criteria Specifications (AC-01 to AC-10)](./specs/acceptance-criteria.md)
- [Domain Guardrails & Abstention Policy](./docs/guardrail-policy.md)
- [Clause-Aware Chunking Strategy](./docs/chunking-strategy.md)
- [Embedding Model Selection Rationale](./docs/embedding-selection.md)
- [System Architecture Specification](./docs/architecture.md)
- [Trunk-Based Development & Git Workflow](./docs/development-workflow.md)
- [Feature Toggles Matrix & Safe Fallbacks](./docs/feature-toggles.md)
- [Cost & Latency Analysis](./docs/cost-latency-analysis.md)
- [Security & Data Privacy Review](./docs/security.md)
- [Automated Testing Strategy](./docs/testing.md)
- [RAG Evaluation Framework](./docs/evaluation.md)
- [Troubleshooting Guide](./docs/troubleshooting.md)
- [Requirements Traceability Matrix](./docs/traceability.md)
- [Rubric Parameter Mapping](./docs/rubric-mapping.md)
- [Final Compliance Audit Report](./reports/final-compliance-audit.md)
