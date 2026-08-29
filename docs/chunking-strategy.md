# Ingestion & Chunking Strategy Rationale

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Rubric Parameter**: Ingestion & Indexing — Chunking Strategy + Rationale (6 Marks)

---

## 1. The Challenge of Insurance Corpus Chunking

Insurance policies, claims manuals, and settlement schedules possess unique structural characteristics:
- **Hierarchical Dependency**: A sub-clause `Clause 4.2.1(a)` is meaningless without its parent section `Section 4 - Collision Coverage` and policy title `Commercial Auto Policy 2024`.
- **Condition-Exclusion Colocation**: Conditions of coverage and specific carve-outs are written in distinct numbered paragraphs. Splitting across arbitrary character boundaries severs the condition from its exclusion.
- **Citation Integrity**: Downstream adjusters require exact clause identifiers (`Clause 3.1.4`) to satisfy audit requirements.

---

## 2. Chunking Strategy Comparison

| Strategy | Advantages | Critical Pitfalls in Insurance Domain | Verdict |
| :--- | :--- | :--- | :--- |
| **Naive Fixed-Size (500 chars / 50 overlap)** | Fast to implement, uniform chunk size. | Splits clauses across chunks; destroys clause IDs; creates incomplete sentences; causes hallucinated citations. | **REJECTED** |
| **Recursive Character Splitting** | Respects paragraph breaks (`\n\n`, `\n`). | Does not preserve document/section metadata; fails when clauses contain bulleted checklists or sub-paragraphs. | **INSUFFICIENT** |
| **Clause-Aware Hierarchical Chunking (Selected)** | Preserves complete clause boundaries; injects parent document & section context into every chunk header; maintains 100% citation traceability. | Requires domain-specific parsing of structured policy schemas. | **SELECTED (PRODUCTION)** |

---

## 3. Selected Strategy: Clause-Aware Hierarchical Chunking

### Core Architectural Principles:
1. **Clause Boundary Preservation**: Every chunk represents an atomic policy clause, checklist item, or settlement rule.
2. **Context Injection (Header Enrichment)**: The chunk text is prefixed with hierarchical metadata:
   ```text
   [DOCUMENT: Commercial Auto Policy 2024 | SECTION: 3 - Comprehensive Physical Damage | CLAUSE: 3.2.1 - Hail Damage]
   The insurer will pay for direct and accidental loss caused by hail, subject to the comprehensive deductible of $500. Proof of weather event via National Weather Service report is required.
   ```
3. **Adaptive Sub-Chunking for Large Manuals**: If an extensive procedural manual section exceeds $400\text{ tokens}$, it is split using semantic sliding windows ($60\text{ token overlap}$) while retaining the header metadata in all splits.

---

## 4. Metadata Schema Preserved per Chunk

Each indexed chunk in Chroma/FAISS vector store retains structured metadata:
```json
{
  "document_id": "AUTO_POL_001",
  "document_title": "Commercial Auto Policy 2024",
  "document_type": "policy_wording",
  "section_id": "SEC_03",
  "section_title": "Comprehensive Physical Damage",
  "clause_id": "3.2.1",
  "clause_title": "Hail and Windstorm Coverage",
  "coverage_type": "Automotive",
  "effective_date": "2024-01-01"
}
```

This guarantees that downstream hybrid retrieval and reranking pass verified provenance directly into the generator.
