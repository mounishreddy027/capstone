# Feature Toggles Specification

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Standard**: PDF Master Prompt Section 10

---

## 1. Centralized Feature Toggle Registry

All feature toggles are defined and centrally loaded from `config/feature_toggles.yaml`. Hardcoded inline flags are strictly prohibited across the codebase.

```yaml
features:
  enable_hybrid_search: true
  enable_reranking: true
  enable_query_transformation: true
  enable_clause_conflict_surfacing: true
  enable_crag_adaptive_fallback: true
  enable_pii_masking: true
  enable_debug_logging: false
```

---

## 2. Feature Toggle Matrix & Safe Fallbacks

| Toggle Name | Default State | Behavior when ON (Active) | Safe Fallback when OFF (Inactive) | Verified in Tests |
| :--- | :---: | :--- | :--- | :---: |
| **`enable_hybrid_search`** | `true` | Fuses BM25 lexical and Sentence-Transformers vector search via RRF. | Falls back to pure dense semantic vector retrieval. | YES |
| **`enable_reranking`** | `true` | Executes Cross-Encoder reranking (`ms-marco-MiniLM-L-6-v2`) on top candidates. | Uses raw RRF rank ordering directly without neural reranking. | YES |
| **`enable_query_transformation`** | `true` | Decomposes compound inquiries and rewrites jargon/acronyms before search. | Passes the raw user query directly to retrieval engines. | YES |
| **`enable_clause_conflict_surfacing`**| `true` | Identifies and highlights simultaneous coverage and exclusion matches. | Disables conflict scanning; outputs standard coverage response. | YES |
| **`enable_crag_adaptive_fallback`** | `true` | Evaluates retrieval confidence; triggers secondary search if ambiguous. | Single-pass retrieval without secondary reformulation. | YES |
| **`enable_pii_masking`** | `true` | Automatically redacts synthetic names, policy numbers, and vehicle VINs. | Retains raw query text without regex redaction. | YES |

---

## 3. Testing Policy for Feature Toggles

Every toggled subsystem is verified in both **ON** and **OFF** states using parameterized unit tests in `tests/unit/test_config.py`. Under failure conditions, all toggles default safely to ensure pipeline availability.
