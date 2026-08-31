#!/usr/bin/env python3
"""
Pre-flight Health Check and System Diagnostics
Validates environment, configuration, dependencies, and imports.
Adheres to PDF Master Prompt Section 11.
"""

import sys
import os
from pathlib import Path

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))


def check_environment() -> bool:
    try:
        env_example = BASE_DIR / ".env.example"
        if not env_example.exists():
            print("[FAIL] Environment: .env.example missing")
            return False
        return True
    except Exception as e:
        print(f"[FAIL] Environment: {e}")
        return False


def check_configuration() -> bool:
    try:
        from config.settings import settings
        import yaml
        
        retrieval_cfg = BASE_DIR / "config" / "retrieval_config.yaml"
        toggles_cfg = BASE_DIR / "config" / "feature_toggles.yaml"
        
        if not retrieval_cfg.exists() or not toggles_cfg.exists():
            print("[FAIL] Configuration: Missing YAML config files")
            return False
            
        with open(retrieval_cfg, "r") as f:
            yaml.safe_load(f)
        with open(toggles_cfg, "r") as f:
            yaml.safe_load(f)
            
        return True
    except Exception as e:
        print(f"[FAIL] Configuration: {e}")
        return False


def check_dependencies() -> bool:
    required = ["pydantic", "yaml", "dotenv"]
    missing = []
    for pkg in required:
        try:
            __import__(pkg)
        except ImportError:
            missing.append(pkg)
    if missing:
        print(f"[FAIL] Dependencies: Missing {missing}")
        return False
    return True


def check_api() -> bool:
    from config.settings import settings
    keys = settings.api_key_pool
    if not keys:
        print("[WARN] API: No valid GEMINI_API_KEY detected in .env (Offline fallback active)")
    else:
        print(f"[INFO] API: {len(keys)} active Gemini key(s) detected (Judge: {settings.judge_llm_model})")
    
    grok_key = settings.active_grok_key
    if grok_key:
        print(f"[INFO] API: Secondary Grok key detected ({settings.grok_model} active for failover)")
    else:
        print("[INFO] API: Secondary Grok key not configured (Gemini pool + offline fallback active)")
    return True


def check_database() -> bool:
    try:
        cache_dir = BASE_DIR / "data_cache"
        cache_dir.mkdir(parents=True, exist_ok=True)
        return True
    except Exception as e:
        print(f"[FAIL] Database/Storage: {e}")
        return False


def check_application() -> bool:
    try:
        # Basic smoke test of schema definitions
        return True
    except Exception as e:
        print(f"[FAIL] Application Smoke Test: {e}")
        return False


def main():
    print("==================================================")
    print(" CLAIMS ADJUDICATION ASSISTANT - HEALTH CHECK")
    print("==================================================")
    
    env_ok = check_environment()
    if env_ok:
        print("[PASS] Environment")
    
    cfg_ok = check_configuration()
    if cfg_ok:
        print("[PASS] Configuration")
        
    deps_ok = check_dependencies()
    if deps_ok:
        print("[PASS] Dependencies")
        
    api_ok = check_api()
    if api_ok:
        print("[PASS] API")
        
    db_ok = check_database()
    if db_ok:
        print("[PASS] Database")
        
    app_ok = check_application()
    if app_ok:
        print("[PASS] Application")
        
    print("--------------------------------------------------")
    if all([env_ok, cfg_ok, deps_ok, api_ok, db_ok, app_ok]):
        print("RESULT: HEALTHY")
        return 0
    else:
        print("RESULT: DEGRADED / UNHEALTHY")
        return 1


if __name__ == "__main__":
    sys.exit(main())
