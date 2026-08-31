"""
Configuration & Settings Management for Claims Adjudication Policy Assistant.
Adheres to NFR-01 (No hardcoded secrets, externalized environment variables)
and NFR-04 (Externalized configuration & feature toggles loaded at runtime).
"""

import os
from pathlib import Path
from typing import Optional, List, Dict, Any
import yaml
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

# Load .env if present
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """Application-wide validated settings with runtime YAML configuration loading."""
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

    # LLM Settings (Primary Gemini, Secondary Grok, and Fallbacks)
    gemini_api_key: Optional[str] = None
    gemini_api_key_secondary: Optional[str] = None
    gemini_api_keys: Optional[str] = None  # Comma-separated list for load-balancing
    gemini_model: str = "gemini-3.5-flash-lite"
    gemini_fallback_model: str = "gemini-3.6-flash"
    judge_llm_model: str = "gemini-3.5-flash-lite"

    # Secondary Execution Provider: Groq (GroqCloud LPU API)
    groq_api_key: Optional[str] = None
    grok_api_key: Optional[str] = None  # Backward-compatible alias
    xai_api_key: Optional[str] = None   # Backward-compatible alias
    groq_model: str = "llama-3.3-70b-versatile"
    groq_api_base: str = "https://api.groq.com/openai/v1"
    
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

    # Guardrail & Retrieval Parameters (Overridden by retrieval_config.yaml at runtime)
    abstention_confidence_threshold: float = 0.65
    rrf_k_constant: int = 60
    retrieval_top_k: int = 10
    rerank_top_k: int = 4
    bm25_k1: float = 1.5
    bm25_b: float = 0.75

    # Feature Toggles (Overridden by feature_toggles.yaml at runtime)
    enable_hybrid_search: bool = True
    enable_reranking: bool = True
    enable_query_transformation: bool = True
    enable_clause_conflict_surfacing: bool = True
    enable_pii_masking: bool = True

    # Raw loaded config dictionaries
    retrieval_config_raw: Dict[str, Any] = Field(default_factory=dict)
    feature_toggles_raw: Dict[str, Any] = Field(default_factory=dict)

    def model_post_init(self, __context: Any) -> None:
        """Loads and applies externalized YAML configurations at runtime (NFR-04)."""
        self.load_yaml_configs()

    def load_yaml_configs(self) -> None:
        """Reads retrieval_config.yaml and feature_toggles.yaml to configure runtime state."""
        retrieval_file = self.config_dir / "retrieval_config.yaml"
        if retrieval_file.exists():
            try:
                with open(retrieval_file, "r", encoding="utf-8") as f:
                    data = yaml.safe_load(f) or {}
                    self.retrieval_config_raw = data
                    
                    retrieval_sec = data.get("retrieval", {})
                    self.rrf_k_constant = int(retrieval_sec.get("rrf_k", self.rrf_k_constant))
                    
                    lexical_sec = retrieval_sec.get("lexical", {})
                    self.retrieval_top_k = int(lexical_sec.get("top_k", self.retrieval_top_k))
                    self.bm25_k1 = float(lexical_sec.get("bm25_k1", self.bm25_k1))
                    self.bm25_b = float(lexical_sec.get("bm25_b", self.bm25_b))
                    
                    dense_sec = retrieval_sec.get("dense", {})
                    if "model" in dense_sec:
                        self.embedding_model = str(dense_sec["model"])
                        
                    reranker_sec = retrieval_sec.get("reranker", {})
                    self.rerank_top_k = int(reranker_sec.get("top_k", self.rerank_top_k))
                    if "model" in reranker_sec:
                        self.reranker_model = str(reranker_sec["model"])
                        
                    guard_sec = data.get("guardrails", {})
                    if "abstention_threshold" in guard_sec:
                        self.abstention_confidence_threshold = float(guard_sec["abstention_threshold"])
            except Exception as e:
                print(f"[WARN] Failed to parse retrieval_config.yaml: {e}")

        toggles_file = self.config_dir / "feature_toggles.yaml"
        if toggles_file.exists():
            try:
                with open(toggles_file, "r", encoding="utf-8") as f:
                    t_data = yaml.safe_load(f) or {}
                    self.feature_toggles_raw = t_data
                    features = t_data.get("features", {})
                    self.enable_hybrid_search = bool(features.get("enable_hybrid_search", self.enable_hybrid_search))
                    self.enable_reranking = bool(features.get("enable_reranking", self.enable_reranking))
                    self.enable_query_transformation = bool(features.get("enable_query_transformation", self.enable_query_transformation))
                    self.enable_clause_conflict_surfacing = bool(features.get("enable_clause_conflict_surfacing", self.enable_clause_conflict_surfacing))
                    self.enable_pii_masking = bool(features.get("enable_pii_masking", self.enable_pii_masking))
            except Exception as e:
                print(f"[WARN] Failed to parse feature_toggles.yaml: {e}")

    @property
    def active_groq_key(self) -> Optional[str]:
        """Returns active, non-placeholder Groq API key if configured."""
        cand = self.groq_api_key or self.grok_api_key or self.xai_api_key or os.getenv("GROQ_API_KEY") or os.getenv("GROK_API_KEY") or os.getenv("XAI_API_KEY")
        if cand:
            clean = cand.strip().strip('"').strip("'")
            if clean and not (clean.startswith("your_") or "placeholder" in clean.lower()):
                return clean
        return None

    @property
    def active_grok_key(self) -> Optional[str]:
        """Alias for active_groq_key."""
        return self.active_groq_key

    @property
    def api_key_pool(self) -> List[str]:
        """Returns a deduplicated list of active, non-placeholder Gemini API keys."""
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
