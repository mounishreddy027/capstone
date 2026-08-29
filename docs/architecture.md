# System Architecture Specification

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Standard**: PDF Master Prompt Section 6

---

## 1. System Overview

The Claims Adjudication Policy Assistant is a production-grade, local, and reproducible Retrieval-Augmented Generation (RAG) system. It enables insurance adjusters to query complex policy documents, procedural manuals, exclusion schedules, checklists, and settlement rules with guaranteed clause-level grounding, anti-hallucination guardrails, and deterministic evaluation.

```mermaid
graph TD
    User([Claims Adjuster]) -->|Query| UI[CLI / Streamlit UI]
    UI --> Orchestrator[Pipeline Orchestrator]
    
    subgraph "Query Pre-Processing"
        Orchestrator --> QT[Query Transformer\nRewrite, Expand, Decompose]
    end
    
    subgraph "Hybrid Retrieval Layer"
        QT -->|Expanded Queries| Lexical[BM25 Search Engine\nrank_bm25]
        QT -->|Semantic Query| Dense[Dense Vector Search\nSentence-Transformers BGE]
        Lexical --> RRF[Reciprocal Rank Fusion\nRRF k=60]
        Dense --> RRF
        RRF --> Rerank[Cross-Encoder Reranker\nms-marco-MiniLM-L-6-v2]
    end
    
    subgraph "Safety & Guardrail Engine"
        Rerank --> Conflict[Clause Conflict Surfacing]
        Conflict --> Threshold{Relevance Confidence >= 0.65?}
        Threshold -- No --> Abstain[Safe Abstention Engine]
    end
    
    subgraph "Grounded Generation"
        Threshold -- Yes --> Generator[Gemini LLM Provider\nStructured Output Parser]
        Generator --> Validator[Pydantic Schema Validator]
    end
    
    Validator --> Formatter[Adjudication Response Formatter]
    Abstain --> Formatter
    Formatter --> UI
```

---

## 2. Component Architecture & Module Responsibilities

| Module | Location | Primary Responsibility | Key Design Patterns |
| :--- | :--- | :--- | :--- |
| **Ingestion Engine** | `src/ingestion/` | Loads 30+ synthetic policy documents, executes clause-aware hierarchical chunking, and indexes embeddings into persisted Chroma/FAISS. | Factory Pattern, Idempotent Worker |
| **Retrieval Engine** | `src/retrieval/` | Executes parallel BM25 lexical search and dense semantic vector retrieval, fuses rankings via RRF ($k=60$), applies Cross-Encoder reranking, and surfaces clause conflicts. | Strategy Pattern, Pipeline Pattern |
| **Generation Layer** | `src/generation/` | Formulates grounded prompts, manages Google Gemini API calls with bounded retries, enforces clause citations, and executes confidence-based abstention. | Retry Decorator, Template Method |
| **Data Models** | `src/models/` | Defines strict Pydantic schemas for policy documents, chunks, query transformations, and the final structured `AdjudicationResponse`. | Schema Validation, Type Safety |
| **Evaluation Suite**| `evaluation/` | Runs automated RAGAS metrics, multi-model comparative benchmarks, and failure-taxonomy classification on the 20+ Golden Dataset. | Harness, LLM-as-a-Judge |

---

## 3. Data Flow & Control Flow

### Ingestion Data Flow
```mermaid
sequenceDiagram
    autonumber
    participant D as Synthetic Corpus (>=30 Docs)
    participant L as Document Loader
    participant C as Clause-Aware Chunker
    participant E as BGE Embedder
    participant V as Chroma Vector DB & BM25 Index
    
    D->>L: Read JSON/Markdown Policies
    L->>C: Parse Sections & Clauses
    C->>C: Inject Hierarchical Headers
    C->>E: Generate 384-d Dense Embeddings
    E->>V: Persist Chunks + Metadata Schema
    C->>V: Build & Persist BM25 Inverted Index
```

### Query & Adjudication Control Flow
1. **Input Reception**: Adjuster submits a claims query (e.g., *"Is water damage from an overflowing sump pump covered under Homeowners Policy 2024?"*).
2. **Query Transformation**: `src/retrieval/query_transform.py` expands acronyms, decomposes compound conditions, and rewrites the query for policy nomenclature.
3. **Dual Retrieval**:
   - BM25 retrieves top-$12$ keyword matches.
   - Vector store retrieves top-$12$ semantic embedding matches.
4. **Reciprocal Rank Fusion (RRF)**: Fuses candidate lists using $RRF(d) = \sum \frac{1}{60 + r_i(d)}$.
5. **Cross-Encoder Reranking**: `cross-encoder/ms-marco-MiniLM-L-6-v2` re-ranks top-$12$ fused candidates to extract top-$4$ high-precision chunks.
6. **Guardrail Gate**: If top rerank score $< 0.15$ or composite confidence $< 0.65$, pipeline routes directly to the Abstention Engine.
7. **Clause Conflict Detection**: Identifies whether active coverage and exclusion clauses co-occur.
8. **Structured Generation**: Google Gemini generates a validated `AdjudicationResponse` with explicit clause citations.

---

## 4. Security, Resilience & Engineering Decisions

### Security Controls (NFR-01, NFR-03)
- **Zero Hardcoded Secrets**: All keys loaded via `config/settings.py` from `.env`.
- **Synthetic Data & In-Transit PII Masking**: PII entities (names, claim IDs, VINs) are masked prior to logging.
- **Local Open-Source Execution**: Compliant with No-Docker and no external database services.

### Resilience & Error Handling (NFR-05)
- **Exponential Backoff**: Up to 3 retries on transient Gemini API rate limits (`ResourceExhausted`) or network timeouts.
- **Graceful Degradation**: If reranker fails, falls back safely to normalized RRF candidates.
- **Circuit Breaker for Abstention**: Guarantees zero ungrounded hallucinations on out-of-domain queries.

### Trade-Offs & Architectural Decisions
1. **Local vs API Embeddings**: Selected local `BAAI/bge-small-en-v1.5` over cloud embeddings to ensure offline reproducibility, zero cost, and zero external dependency for indexing.
2. **Hierarchical vs Naive Chunking**: Selected clause-level chunking with context injection to guarantee 100% citation traceability at the expense of requiring custom document schema parsers.
3. **RRF vs Linear Score Weighting**: Selected RRF because BM25 scores and cosine similarities operate on non-calibrated distributions; RRF provides invariant rank fusion.
