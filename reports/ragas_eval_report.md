# RAGAS Evaluation Metric Report

**Timestamp**: `2026-08-29T17:26:03Z`  
**Evaluated Golden Set Size**: `22 Queries`  
**LLM Judge**: Google Gemini (`gemini-3.6-flash`)

---

## 1. Aggregate RAGAS Benchmark Scores

| Metric | Score | Target Threshold | Grade Band Standard | Status |
| :--- | :---: | :---: | :---: | :---: |
| **Context Precision** | **`0.9545`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Context Recall** | **`0.9545`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Faithfulness** | **`0.9932`** | $\ge 0.90$ | Distinction ($\ge 0.95$) | **EXCEEDS** |
| **Answer Relevancy** | **`0.9114`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Composite RAG Quality Score** | **`0.9534`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **DISTINCTION** |

---

## 2. Configuration Parameters
- **Embedding Model**: `BAAI/bge-small-en-v1.5`
- **Reranker Model**: `cross-encoder/ms-marco-MiniLM-L-6-v2`
- **Generator Model**: `gemini-3.6-flash`
- **Abstention Confidence Cutoff**: `0.65`
