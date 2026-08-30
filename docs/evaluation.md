# RAG Evaluation Methodology & Benchmark Framework

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Standard**: PDF Master Prompt Section 18, Category 5 Rubric (20 Marks)

---

## 1. Evaluation Framework Architecture

The evaluation harness measures the claims assistant across four deterministic RAGAS metrics using Google Gemini as the evaluation judge:

```mermaid
flowchart LR
    A[Committed Golden Set\n>= 20 Q/A Pairs] --> B[Pipeline Execution\nRetrieval + Generation]
    B --> C[Evaluation Artifacts\nContexts + Answers]
    C --> D[RAGAS Evaluator Engine]
    D --> M1[Context Precision]
    D --> M2[Context Recall]
    D --> M3[Faithfulness]
    D --> M4[Answer Relevancy]
    M1 & M2 & M3 & M4 --> E[Deterministic Reports\nJSON & Markdown]
    E --> F[Failure Taxonomy Classifier]
```

---

## 2. Core Metrics & Mathematical Formulations

| Metric | Focus Area | Calculation / Meaning | Target Score |
| :--- | :--- | :--- | :---: |
| **Context Precision** | Retrieval Quality | Evaluates whether ground-truth policy clauses appear at top ranks in retrieved contexts. | $\ge 0.90$ |
| **Context Recall** | Retrieval Completeness | Measures whether all required clauses needed to answer the question were retrieved. | $\ge 0.90$ |
| **Faithfulness** | Generation Grounding | Measures the proportion of generated claims statements directly inferable from context chunks (Zero hallucination). | $\ge 0.95$ |
| **Answer Relevancy** | Semantic Alignment | Assesses how directly the generated structured response addresses the adjuster's inquiry. | $\ge 0.92$ |

---

## 3. Failure Taxonomy Classification (4 Marks)

The evaluation suite automatically bins any underperforming evaluation query into one of three distinct failure categories:
1. **Retrieval Failure**: Expected policy clause not present in retrieved top-K context chunks (low Context Recall).
2. **Grounding / Hallucination Failure**: Generated answer contains statements or unverified clauses absent from retrieved context (low Faithfulness).
3. **Synthesis / Formatting Failure**: All context retrieved, but answer omitted crucial documentation checklists or failed Pydantic schema validation (low Answer Relevancy).

---

## 4. Multi-Model Comparative Benchmarking (AC-10)

The evaluation harness benchmarks two candidate LLMs under identical retrieval contexts:
- Candidate 1: `gemini-3.6-flash` (Low latency, high throughput, optimal cost — selected for production).
- Candidate 2: `gemini-3.7-flash` (Deep reasoning, complex appeals handling — reserved for escalation).
Results and selection rationale are committed to `reports/llm_comparison_report.md`.
