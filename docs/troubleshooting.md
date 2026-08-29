# Troubleshooting Guide & Operational FAQ

**Project**: Claims Adjudication Policy Assistant (`AAIE_016_INS`)  
**Standard**: PDF Master Prompt Section 21

---

## 1. Common Diagnostics & Fixes

### 1. `GEMINI_API_KEY` Missing or Invalid
- **Symptom**: `health_check.py` displays `[WARN] API: GEMINI_API_KEY not detected` or pipeline raises `AuthenticationError`.
- **Solution**:
  1. Copy `.env.example` to `.env`:
     ```powershell
     cp .env.example .env
     ```
  2. Populate `GEMINI_API_KEY=your_actual_key` in `.env`.
  3. Ensure no trailing quotes or whitespace.

---

### 2. Sentence-Transformers / PyTorch Torch Errors
- **Symptom**: `ImportError: cannot import name 'SentenceTransformer'` or DLL initialization failure.
- **Solution**:
  1. Verify active Python environment is Python 3.11 or 3.12:
     ```powershell
     .\.venv\Scripts\python --version
     ```
  2. Reinstall PyTorch CPU:
     ```powershell
     .\.venv\Scripts\pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
     ```

---

### 3. ChromaDB Index Locking or Permission Errors
- **Symptom**: `sqlite3.OperationalError: database is locked`.
- **Solution**:
  1. Remove stale lock files or rebuild index cleanly:
     ```powershell
     .\.venv\Scripts\python scripts/run_ingestion.py --reindex
     ```

---

### 4. Gemini API Rate Limiting (`ResourceExhausted`)
- **Symptom**: HTTP 429 Too Many Requests.
- **Solution**:
  The generator incorporates exponential backoff retries with jitter. Increase `timeout_seconds` or decrease concurrency in `config/settings.py` if testing on free-tier API keys.
