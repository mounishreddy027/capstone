"""
Configuration & Settings Management for Claims Adjudication Policy Assistant.
Adheres to NFR-01 (No hardcoded secrets, externalized environment variables).
"""

import os
from pathlib import Path
from typing import Optional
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

    # LLM Settings (Configurable via environment or defaults to modern Gemini models)
    gemini_api_key: Optional[str] = None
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


# Global settings singleton
settings = Settings()
