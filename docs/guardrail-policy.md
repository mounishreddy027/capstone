# Domain Guardrail Policy & Safety Specifications

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Scope**: Operational safety, anti-hallucination, compliance, and privacy controls.

---

## 1. Mandatory Grounding & Clause Citation Guardrail

### Policy Statement
The assistant is prohibited from generating unsubstantiated assertions regarding coverage eligibility, exclusion applicability, mandatory documentation, or settlement calculations. Every affirmative output must cite the underlying policy document, section, and specific clause ID.

### Citation Format
All citations must adhere to the standardized schema:
```text
[<Document Title>, Section <Section ID>, Clause <Clause ID>]
```
*Example*: `[Commercial Auto Policy 2024, Section 3 - Comprehensive Physical Damage, Clause 3.2.1 - Hail and Windstorm]`

### Enforcement Mechanism
1. In-context few-shot prompting directs the LLM to extract exact citations.
2. A post-generation parsing filter verifies that every cited clause corresponds to a chunk in the retrieved context.
3. If an assertion is made without a matching retrieved chunk, the claim is flagged as ungrounded and removed or routed to abstention.

---

## 2. Strict Abstention & Confidence Threshold Policy

### Policy Statement
When a user asks a question that cannot be decisively answered using the available corpus, or when retrieved chunks have a relevance/confidence score below the threshold ($\tau = 0.65$), the system **MUST ABSTAIN** rather than guessing, extrapolating, or hallucinating.

### Standard Abstention Response Template
```json
{
  "answer_text": "I am unable to find an applicable policy clause or adjudication rule in the current documentation to answer this question.",
  "applicable_clauses": [],
  "coverage_conditions": [],
  "required_documentation": [],
  "citations": [],
  "confidence_score": 0.25,
  "abstention_flag": true,
  "conflict_notes": "Out of domain / missing policy evidence."
}
```

---

## 3. "No Definitive Legal or Financial Advice" Guardrail

### Policy Statement
Insurance regulations strictly prohibit AI assistants from issuing legally binding coverage determinations or financial settlements without human adjuster verification.

### System Disclaimer
Every output payload includes the mandatory disclaimer:
> **Regulatory Notice**: This response is an informational decision-support summary generated from verified internal policy documentation. It does not constitute a final binding legal determination or financial settlement commitment. The licensed claims adjuster retains final adjudicative authority.

---

## 4. Clause Conflict Surfacing Guardrail

### Policy Statement
Insurance policies frequently feature broad affirmative coverage clauses (e.g., "All-Risk Water Damage") paired with specific exclusion endorsements (e.g., "Groundwater and Surface Flood Exclusion").

### Enforcement Mechanism
When the retrieval pipeline identifies overlapping clauses where one clause indicates coverage and another clause indicates an exclusion for the same peril:
1. The assistant must NOT arbitrarily pick one clause.
2. The assistant must surface both clauses in `applicable_clauses`.
3. The conflict must be highlighted in the `conflict_notes` field to alert the adjuster to investigate the endorsement priority.

---

## 5. Synthetic Data & PII Masking Policy (NFR-03)

### Policy Statement
1. Only 100% synthetic, non-confidential data is ingested or processed.
2. If queries or claim notes contain synthetic PII (claimant names, policy numbers, vehicle VINs, SSNs), the pipeline masks them in transit:
   - Name: `[REDACTED_NAME]`
   - Policy ID: `[REDACTED_POLICY_ID]`
   - VIN: `[REDACTED_VIN]`
3. Plaintext PII is never persisted to application logs or evaluation reports.
