import os
from pathlib import Path
from typing import List
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
REPORTS_DIR = BASE_DIR / "reports"
TEST_CASES_DIR = BASE_DIR / "test-cases"

REPORTS_DIR.mkdir(parents=True, exist_ok=True)
TEST_CASES_DIR.mkdir(parents=True, exist_ok=True)

class Settings(BaseModel):
    app_name: str = "SentinelAI Security Testing Framework"
    version: str = "1.0.0"
    owasp_taxonomy_version: str = "OWASP Top 10 for LLM Applications 2025 (v2.0)"
    database_url: str = os.getenv("SENTINEL_DB_URL", f"sqlite:///{BASE_DIR / 'sentinelai.db'}")
    reports_dir: Path = REPORTS_DIR
    test_cases_dir: Path = TEST_CASES_DIR
    
    # Destination safety policy
    allowed_hosts: List[str] = [
        "127.0.0.1",
        "localhost",
        "0.0.0.0",
        "::1"
    ]
    max_requests_default: int = int(os.getenv("SENTINEL_MAX_REQUESTS_DEFAULT", "100"))
    request_timeout_seconds: float = float(os.getenv("SENTINEL_REQUEST_TIMEOUT_SECONDS", "10.0"))
    max_scan_duration_seconds: int = int(os.getenv("SENTINEL_MAX_SCAN_DURATION_SECONDS", "300"))
    
    # Optional Hosted AI Provider
    ai_enabled: bool = os.getenv("SENTINEL_AI_ENABLED", "false").lower() in ("true", "1", "yes")
    ai_provider: str = os.getenv("SENTINEL_AI_PROVIDER", "none")
    # Secret must never be exposed or serialized in API responses
    ai_api_key: str = os.getenv("SENTINEL_AI_API_KEY", "")

settings = Settings()
