# Business Case: Claims Adjudication Policy Assistant

**Business Case ID**: `AAIE_016_INS`  
**Domain**: Insurance — Claims Adjudication  
**Track**: Gen AI Core + RAG Engineering  

---

## 1. Executive Summary & Problem Statement

Insurance claims adjusters, adjudicators, and audit teams review thousands of claims daily across commercial property, automotive, liability, and health policies. Each claim requires determining:
1. **Coverage Eligibility**: Is the specific loss covered under the policy wordings and endorsement schedules?
2. **Exclusion Verification**: Does any general or specific exclusion apply (e.g., pre-existing conditions, wear-and-tear, unendorsed drivers)?
3. **Mandatory Documentation**: What specific documents (police reports, proof of loss, itemized repair estimates) are legally and procedurally required?
4. **Settlement Calculations**: What deductible, depreciation schedule, co-pay, or maximum limit applies?

Traditional claims operations suffer from:
- **High Latency**: Adjusters spend 30–45 minutes manually searching through 100+ page policy wordings and procedural manuals per complex claim.
- **Inconsistent Decisions**: Differing interpretations of ambiguous clauses lead to compliance violations, bad-faith claims, and audit penalties.
- **Hallucination Risk in Generic AI**: General-purpose LLMs generate plausible but fabricated policy clauses, creating severe legal liabilities.

The **Claims Adjudication Policy Assistant** provides a production-grade, grounded RAG solution that retrieves exact policy clauses, enforces clause-level citations, surfaces clause conflicts, and abstains when documentation is absent.

---

## 2. Target Users & Operating Workflows

### Primary User Personas
1. **Claims Adjusters (Level 1 & Level 2)**:
   - Frontline personnel validating initial claim submissions against policy limits and mandatory checklists.
2. **Senior Adjudicators & Claims Supervisors**:
   - Escalation managers reviewing high-value settlements, dispute cases, and ambiguous exclusion overlaps.
3. **Internal Audit & Compliance Officers**:
   - Quality reviewers auditing historical claims to ensure decisions strictly cite valid policy clauses without procedural deviations.

### End-to-End User Workflow
```mermaid
flowchart TD
    A[Claims Adjuster Enters Query] --> B[Query Pre-processing & Transformation]
    B --> C[Hybrid Retrieval: BM25 + Dense Embeddings]
    C --> D[Reciprocal Rank Fusion RRF]
    D --> E[Cross-Encoder Reranking Top-4 Chunks]
    E --> F{Relevance Confidence Check}
    F -- Confidence >= 0.65 --> G[Gemini Grounded Generation with Structured Pydantic Output]
    F -- Confidence < 0.65 --> H[Safe Abstention & Guidance on Missing Policy]
    G --> I[Clause-Conflict Surfacing & Citation Validation]
    I --> J[Adjuster Receives Validated Adjudication Response]
    H --> J
```

---

## 3. Synthetic Policy Corpus Scope

The assistant operates over a structured synthetic corpus of **$\ge 30$ curated documents** divided into five functional insurance categories:
1. **Automobile Policy Wordings**: Comprehensive, Collision, Uninsured Motorist, Rental Reimbursement, Commercial Fleet schedules.
2. **Commercial & Residential Property Wordings**: Named perils, All-Risk, Business Interruption, Flood/Earthquake endorsement endorsements.
3. **Health & Life Adjudication Manuals**: In-patient hospital indemnity, critical illness, accidental death, pre-existing condition waiting periods.
4. **Documentation Checklists**: Standard Proof of Loss affidavits, police accident reports, itemized medical billing, fire investigation reports.
5. **Settlement Calculation & Depreciation Rules**: Actual Cash Value (ACV) depreciation tables, Replacement Cost Value (RCV) criteria, salvage value offsets, deductible application sequences.

---

## 4. Domain Guardrails & Safety Architecture

To prevent regulatory compliance breaches and legal liability:
1. **Strict Provenance & Citations**: Every generated fact must cite `[Document Title, Section ID, Clause ID]`. Unsupported statements are stripped.
2. **Abstention Over Guesswork**: If the query falls outside the corpus, the assistant returns an explicit refusal stating that no policy clause authorises the answer.
3. **No Binding Advice Disclaimer**: The system explicitly notes that output is procedural guidance for human adjudicators and does not constitute formal legal or financial advice.
4. **Clause Conflict Surfacing**: When an active coverage clause collides with a general exclusion clause, the assistant flags the tension explicitly for human review.
5. **Synthetic Data & PII Masking**: Real customer or claimant records are never ingested; synthetic claimant names and identifiers are masked during logging.

---

## 5. Success Metrics & Key Performance Indicators (KPIs)

| Metric | Baseline (Manual / Generic LLM) | Target Assistant KPI | Measurement Method |
| :--- | :--- | :--- | :--- |
| **RAGAS Context Recall** | ~ 55% | $\ge 90\%$ | Automated scoring on 20+ Golden Eval Set |
| **RAGAS Faithfulness** | ~ 68% | $\ge 95\%$ | Gemini LLM-as-a-judge against retrieved context |
| **RAGAS Answer Relevancy**| ~ 65% | $\ge 90\%$ | Gemini semantic embedding alignment |
| **Hallucination Rate** | 18% (Unconstrained LLM) | $< 2\%$ | Grounding validation filter |
| **Query Latency** | 30 minutes (Manual lookup) | $< 2.5$ seconds | End-to-end pipeline execution time |
