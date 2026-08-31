# RAGAS Evaluation Metric Report

**Timestamp**: `2026-08-31T14:53:07Z`  
**Evaluated Golden Set Size**: `22 Queries`  
**Dataset Schema**: HuggingFace / RAGAS Standard (`question, contexts, answer, ground_truth, ac_reference`)  
**Primary LLM Judge**: `gemini-3.5-flash-lite` (Tokens Optimized)  
**Secondary LLM Judge**: `Groq (llama-3.3-70b-versatile)`  
**Fallback Engine**: `BAAI/bge-small-en-v1.5`  

---

## 1. Aggregate RAGAS Benchmark Scores

| Metric | Score | Target Threshold | Grade Band Standard | Status |
| :--- | :---: | :---: | :---: | :---: |
| **Context Precision** | **`0.9227`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Context Recall** | **`0.9091`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Faithfulness** | **`0.9386`** | $\ge 0.90$ | Distinction ($\ge 0.95$) | **EXCEEDS** |
| **Answer Relevancy** | **`0.9152`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **EXCEEDS** |
| **Composite RAG Quality Score** | **`0.9214`** | $\ge 0.85$ | Distinction ($\ge 0.90$) | **DISTINCTION** |

---

## 2. Configuration Parameters (Externalized Runtime)
- **Primary LLM Judge**: `gemini-3.5-flash-lite`
- **Secondary LLM Judge**: `Groq (llama-3.3-70b-versatile)`
- **Embedding Model**: `BAAI/bge-small-en-v1.5`
- **Reranker Model**: `cross-encoder/ms-marco-MiniLM-L-6-v2`
- **Generator Model**: `gemini-3.6-flash`
- **Abstention Confidence Cutoff**: `0.65`
