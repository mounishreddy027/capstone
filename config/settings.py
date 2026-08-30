"""
Configuration & Settings Management for Claims Adjudication Policy Assistant.
Adheres to NFR-01 (No hardcoded secrets, externalized environment variables).
"""

import os
from pathlib import Path
from typing import Optional, List
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

# Load .env if present
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """Application-wide validated settings."""
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # Project metadata
    project_name: str = "Claims Adjudication Policy Assistant"
    project_id: str = "AAIE_016_INS"
    version: str = "1.0.0"
    app_env: str = "development"
    log_level: str = "INFO"

    # LLM Settings (Multi-Key Pool & Fallback Models)
    gemini_api_key: Optional[str] = None
    gemini_api_key_secondary: Optional[str] = None
    gemini_api_keys: Optional[str] = None  # Comma-separated list for load-balancing
    gemini_model: str = "gemini-3.6-flash"
    gemini_fallback_model: str = "gemini-3.7-flash"
    max_retries: int = 3
    timeout_seconds: int = 30

    # Embeddings & Reranker
    embedding_model: str = "BAAI/bge-small-en-v1.5"
    reranker_model: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"

    # Storage & Paths
    corpus_dir: Path = BASE_DIR / "data" / "synthetic_corpus"
    golden_set_path: Path = BASE_DIR / "data" / "golden_eval_set.json"
    chroma_persist_dir: Path = BASE_DIR / "data_cache" / "chroma_db"
    reports_dir: Path = BASE_DIR / "reports"
    config_dir: Path = BASE_DIR / "config"

    # Guardrail & Abstention Thresholds
    abstention_confidence_threshold: float = 0.65
    rrf_k_constant: int = 60
    retrieval_top_k: int = 10
    rerank_top_k: int = 4

    @property
    def api_key_pool(self) -> List[str]:
        """Returns a deduplicated list of active, non-placeholder API keys."""
        pool: List[str] = []
        raw_candidates = []
        if self.gemini_api_keys:
            raw_candidates.extend(self.gemini_api_keys.split(","))
        if self.gemini_api_key:
            raw_candidates.append(self.gemini_api_key)
        if self.gemini_api_key_secondary:
            raw_candidates.append(self.gemini_api_key_secondary)
            
        for k in raw_candidates:
            clean_k = k.strip().strip('"').strip("'")
            if clean_k and not (clean_k.startswith("your_") or "placeholder" in clean_k.lower()):
                if clean_k not in pool:
                    pool.append(clean_k)
        return pool


# Global settings singleton
settings = Settings()
