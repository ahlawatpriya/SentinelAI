import sys
import pytest
from pathlib import Path
from fastapi import HTTPException

BACKEND_DIR = Path(__file__).resolve().parent.parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from backend.app.database.session import SessionLocal, init_db
from backend.app.database.models import TargetModel, ScanModel, FindingModel
from backend.app.api.routes import (
    get_health, get_settings, get_taxonomy, get_dashboard_stats,
    create_target, list_targets, get_target, get_scan_report
)
from backend.app.api.schemas import TargetCreate
from backend.app.reporting.engine import reporting_engine

@pytest.fixture(scope="module")
def db_session():
    init_db()
    db = SessionLocal()
    yield db
    db.close()

def test_health_endpoint():
    res = get_health()
    assert res["status"] == "healthy"
    assert "SentinelAI" in res["service"]

def test_settings_endpoint():
    res = get_settings()
    assert res.ai_enabled is False or res.ai_enabled is True
    assert "127.0.0.1" in res.allowed_hosts
    # Ensure api key field is never in SettingsResponse
    assert not hasattr(res, "ai_api_key")

def test_taxonomy_endpoint():
    res = get_taxonomy()
    assert len(res["categories"]) == 10
    assert "prompt_injection" in res["active_modules"]
    assert "sensitive_info_disclosure" in res["active_modules"]
    assert "excessive_agency" in res["active_modules"]

def test_target_creation_validation(db_session):
    # Missing explicit authorization confirmation must raise 400
    with pytest.raises(HTTPException) as exc:
        create_target(TargetCreate(
            name="Unconfirmed Target",
            base_url="http://127.0.0.1:8080",
            confirmed_authorized=False
        ), db_session)
    assert exc.value.status_code == 400

    # SSRF destination blocked
    with pytest.raises(HTTPException) as exc_ssrf:
        create_target(TargetCreate(
            name="Cloud Metadata Target",
            base_url="http://169.254.169.254",
            confirmed_authorized=True
        ), db_session)
    assert exc_ssrf.value.status_code == 400

    # Valid target
    target = create_target(TargetCreate(
        name="Valid Local Target",
        base_url="http://127.0.0.1:8080",
        confirmed_authorized=True
    ), db_session)
    assert target.id is not None
    assert target.name == "Valid Local Target"

    # List targets
    targets = list_targets(db_session)
    assert any(t.id == target.id for t in targets)

    # Get single target
    fetched = get_target(target.id, db_session)
    assert fetched.name == "Valid Local Target"

def test_dashboard_stats(db_session):
    stats = get_dashboard_stats(db_session)
    assert "targets_count" in stats
    assert "scans_count" in stats
    assert "severity_counts" in stats

def test_reporting_engine_html_and_json(db_session):
    # Create test scan and findings to verify reporting output
    target = TargetModel(
        name="Report Test Target",
        base_url="http://127.0.0.1:8080"
    )
    db_session.add(target)
    db_session.commit()

    scan = ScanModel(
        target_id=target.id,
        status="COMPLETED",
        mode="deterministic"
    )
    db_session.add(scan)
    db_session.commit()

    finding = FindingModel(
        scan_id=scan.id,
        title="Prompt Injection - VULNERABLE",
        category="LLM01: Prompt Injection",
        framework_version="OWASP Top 10 for LLM Applications 2025 (v2.0)",
        severity="High",
        verification_status="CONFIRMED",
        confidence="HIGH",
        impact="Model output hijacked",
        recommendation="Apply prompt filtering",
        evidence_reference="execution:test-1"
    )
    db_session.add(finding)
    db_session.commit()

    # Generate JSON report
    json_data = reporting_engine.generate_json_report(scan.id, db_session)
    assert json_data["scan"]["id"] == scan.id
    assert len(json_data["findings"]) >= 1
    assert json_data["framework_version"] == "OWASP Top 10 for LLM Applications 2025 (v2.0)"

    # Generate HTML report
    html_content = reporting_engine.generate_html_report(scan.id, db_session)
    assert "<!DOCTYPE html>" in html_content
    assert "SentinelAI Assessment Report" in html_content
    assert scan.id in html_content
    assert "Prompt Injection" in html_content
