# Development Workflow & Git Governance

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Standard**: PDF Master Prompt Section 9 (Trunk-Based Development)

---

## 1. Trunk-Based Development Principles

The repository strictly follows **Trunk-Based Development** to guarantee continuous buildability, fast feedback loops, and clean revision history.

### Core Rules:
1. **The `main` Branch is the Trunk**: The trunk is always buildable, fully tested, and deployable.
2. **Short-Lived Feature Branches**: Feature branches exist for hours, not days.
3. **No Direct Pushes to Main**: All feature additions are integrated via explicit Pull Request merges using non-fast-forward flags (`git merge --no-ff`).
4. **Feature Toggles for Incomplete Features**: When functionality is in progress, it is hidden behind a centrally managed feature toggle in `config/feature_toggles.yaml` rather than marooned in a long-lived branch.

---

## 2. Branching & PR Merge History Record

The project is structured across 4 focused development phases with committed non-fast-forward merge points:

```mermaid
gitGraph
    commit id: "Initial Scaffolding & Configuration"
    branch feature/ingestion-indexing
    checkout feature/ingestion-indexing
    commit id: "Corpus Gen & Clause Chunker"
    commit id: "Chroma Indexer & Vector Store"
    checkout main
    merge feature/ingestion-indexing id: "PR #1: Ingestion & Indexing Pipeline"
    
    branch feature/hybrid-retrieval-reranking
    checkout feature/hybrid-retrieval-reranking
    commit id: "BM25 & Vector RRF Fusion"
    commit id: "CrossEncoder Reranker & Conflict Detector"
    checkout main
    merge feature/hybrid-retrieval-reranking id: "PR #2: Hybrid Retrieval & Reranking"
    
    branch feature/grounded-generation-evaluation
    checkout feature/grounded-generation-evaluation
    commit id: "Gemini Structured Generation & Guardrails"
    commit id: "RAGAS Eval Harness & 2-Model Benchmark"
    checkout main
    merge feature/grounded-generation-evaluation id: "PR #3: Generation & RAGAS Evaluation"
    
    commit id: "Final Compliance Audit & Documentation"
```

---

## 3. Git Command Execution Sequence

To reproduce or inspect the branch integration history:
```bash
# Verify current branch status
git status

# Inspect full commit graph
git log --graph --oneline --all

# Run automated tests prior to any merge
pytest tests/ -v
```
