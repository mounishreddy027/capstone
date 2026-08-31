"""Unit tests for Externalized Configuration & Feature Toggles (NFR-04)."""

import pytest
import yaml
from pathlib import Path
from config.settings import settings


def test_settings_load_defaults():
    """Verify application default settings and thresholds."""
    assert settings.project_id == "AAIE_016_INS"
    assert settings.abstention_confidence_threshold == 0.65
    assert settings.rrf_k_constant == 60


def test_yaml_config_files_exist_and_valid():
    """Verify YAML configuration integrity."""
    retrieval_cfg = Path(settings.config_dir) / "retrieval_config.yaml"
    toggles_cfg = Path(settings.config_dir) / "feature_toggles.yaml"

    assert retrieval_cfg.exists()
    assert toggles_cfg.exists()

    with open(retrieval_cfg, "r") as f:
        r_data = yaml.safe_load(f)
    assert "retrieval" in r_data
    assert "hybrid_mode" in r_data["retrieval"]

    with open(toggles_cfg, "r") as f:
        t_data = yaml.safe_load(f)
    assert "features" in t_data
    assert t_data["features"]["enable_hybrid_search"] is True


def test_api_key_pool_parsing():
    """Verify multi-key pool deduplication and filtering."""
    from config.settings import Settings
    custom_settings = Settings(
        gemini_api_key="key_alpha",
        gemini_api_key_secondary="key_beta",
        gemini_api_keys="key_gamma,key_alpha,your_placeholder_key"
    )
    pool = custom_settings.api_key_pool
    assert "key_alpha" in pool
    assert "key_beta" in pool
    assert "key_gamma" in pool
    assert "your_placeholder_key" not in pool
    assert len(pool) == 3


def test_groq_key_resolution():
    """Verify Groq API key resolution and alias support."""
    from config.settings import Settings
    cfg = Settings(groq_api_key="gsk_test_key_123")
    assert cfg.active_groq_key == "gsk_test_key_123"
    assert cfg.active_grok_key == "gsk_test_key_123"
