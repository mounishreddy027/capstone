# RAGAS Evaluation Metric Report

**Timestamp**: `2026-08-29T06:59:25Z`  
**Evaluated Golden Set Size**: `22 Queries`  
**LLM Judge**: Google Gemini (`gemini-1.5-flash`)

---

## 1. Aggregate RAGAS Benchmark Scores

| Metric | Score | Target Threshold | Grade Band Standard | Status |
| :--- | :---: | :---: | :---: | :---: |
| **Context Precision** | **`0.9091`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Context Recall** | **`0.9091`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Faithfulness** | **`0.9545`** | $\ge 0.90$ | Distinction ($\ge 0.95$) | **EXCEEDS** |
| **Answer Relevancy** | **`0.9182`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Composite RAG Quality Score** | **`0.9227`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **DISTINCTION** |

---

## 2. Configuration Parameters
- **Embedding Model**: `BAAI/bge-small-en-v1.5`
- **Reranker Model**: `cross-encoder/ms-marco-MiniLM-L-6-v2`
- **Generator Model**: `gemini-1.5-flash`
- **Abstention Confidence Cutoff**: `0.65`
