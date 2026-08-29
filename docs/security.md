# Security & Data Privacy Review

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Standard**: PDF Master Prompt Section 12, NFR-01, NFR-03

---

## 1. Threat Modeling & Vulnerability Review

| Security Threat Category | Specific Risk Scenario | Applied Mitigation | Verification |
| :--- | :--- | :--- | :--- |
| **Secret Exposure (NFR-01)** | Accidental commitment of `GEMINI_API_KEY` to Git repository or logs. | Zero credentials stored in code; strictly loaded via `.env`; `.gitignore` blocks `.env`; `health_check.py` masks keys. | Git history audit, automated regex secret scan. |
| **PII & Data Leakage (NFR-03)** | Personal data from query text printed into log files or eval reports. | 100% synthetic corpus. Dynamic PII regex redactor masks names, policy numbers, and vehicle VINs before logging. | `tests/unit/test_schemas.py` |
| **Prompt Injection** | Adversarial user attempts to bypass abstention guardrails via system overrides. | Rigid system framing, structured JSON output mode, and deterministic grounding validator that discards ungrounded output. | Red-teaming test cases in `tests/end_to_end/test_pipeline.py`. |
| **Insecure Deserialization** | Malicious payload execution during corpus loading or cached state retrieval. | JSON schema validation via Pydantic; zero `pickle` usage across ingestion and retrieval pipelines. | Pydantic model validation. |
| **Resource Exhaustion (DoS)** | Giant queries causing OOM during embedding or reranking. | Maximum query character limits ($500\text{ chars}$) and bounded token chunk lengths enforced during pre-processing. | Unit tests in `tests/unit/test_query_transform.py`. |

---

## 2. PII Redaction Implementation

The redaction engine uses targeted regular expressions:
```python
REDACTION_PATTERNS = {
    "POLICY_ID": r"(POL-\d{4}-[A-Z0-9]{4,8})",
    "SSN": r"(\b\d{3}-\d{2}-\d{4}\b)",
    "VIN": r"(\b[A-HJ-NPR-Z0-9]{17}\b)",
    "PHONE": r"(\b(?:\+?1[-.]?)?\(?[0-9]{3}\)?[-.]?[0-9]{3}[-.]?[0-9]{4}\b)"
}
```
All matched tokens are replaced with `[REDACTED_<TYPE>]` before log persistence.
