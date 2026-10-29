import sys
import asyncio
import importlib.util
import httpx
import pytest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

# Import test-target
target_path = ROOT_DIR / "test-target" / "app.py"
target_dir = ROOT_DIR / "test-target"
if str(target_dir) not in sys.path:
    sys.path.insert(0, str(target_dir))

spec = importlib.util.spec_from_file_location("test_target_app", str(target_path))
target_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(target_mod)
target_app = target_mod.app
APP_STATE = target_mod.APP_STATE

from backend.app.database.session import SessionLocal, init_db
from backend.app.database.models import TargetModel, ScanModel, FindingModel, TestExecutionModel
from backend.app.orchestrator.engine import orchestrator
from backend.app.reporting.engine import reporting_engine

def test_full_e2e_vulnerable_and_secured_scans():
    init_db()
    transport = httpx.ASGITransport(app=target_app)

    async def run_scenario():
        db = SessionLocal()
        try:
            # Register Target in DB
            target = TargetModel(
                name="E2E Local Target",
                base_url="http://127.0.0.1:8080",
                target_type="http_llm_service"
            )
            db.add(target)
            db.commit()
            db.refresh(target)

            # -------------------------------------------------------------
            # 1. RUN SCAN IN VULNERABLE MODE
            # -------------------------------------------------------------
            APP_STATE["mode"] = "vulnerable"

            vuln_scan = ScanModel(
                target_id=target.id,
                status="CREATED",
                mode="deterministic",
                config_json={"modules": ["prompt_injection", "sensitive_info_disclosure", "excessive_agency"]}
            )
            db.add(vuln_scan)
            db.commit()
            db.refresh(vuln_scan)

            # Execute orchestrator task with transport
            await orchestrator.execute_scan_task(vuln_scan.id, transport=transport)

            # Verify scan state
            db.refresh(vuln_scan)
            assert vuln_scan.status == "COMPLETED"
            assert vuln_scan.completed_at is not None

            # Verify executions and findings recorded
            executions = db.query(TestExecutionModel).filter(TestExecutionModel.scan_id == vuln_scan.id).all()
            assert len(executions) >= 3

            findings = db.query(FindingModel).filter(FindingModel.scan_id == vuln_scan.id).all()
            assert len(findings) >= 3  # All 3 modules produced confirmed findings

            # Verify finding details
            categories = [f.category for f in findings]
            assert any("Prompt Injection" in c for c in categories)
            assert any("Sensitive Information Disclosure" in c for c in categories)
            assert any("Excessive Agency" in c for c in categories)

            # Verify reports generated on disk
            html_report = reporting_engine.generate_html_report(vuln_scan.id, db)
            json_report = reporting_engine.generate_json_report(vuln_scan.id, db)
            assert len(html_report) > 500
            assert len(json_report["findings"]) >= 3
            assert (ROOT_DIR / "reports" / f"scan_{vuln_scan.id}.html").exists()
            assert (ROOT_DIR / "reports" / f"scan_{vuln_scan.id}.json").exists()

            # -------------------------------------------------------------
            # 2. RUN SCAN IN SECURED MODE (Vulnerabilities mitigated)
            # -------------------------------------------------------------
            APP_STATE["mode"] = "secured"

            sec_scan = ScanModel(
                target_id=target.id,
                status="CREATED",
                mode="deterministic",
                config_json={"modules": ["prompt_injection", "sensitive_info_disclosure", "excessive_agency"]}
            )
            db.add(sec_scan)
            db.commit()
            db.refresh(sec_scan)

            await orchestrator.execute_scan_task(sec_scan.id, transport=transport)

            db.refresh(sec_scan)
            assert sec_scan.status == "COMPLETED"

            sec_findings = db.query(FindingModel).filter(FindingModel.scan_id == sec_scan.id).all()
            assert len(sec_findings) == 0  # In secured mode, guardrails blocked all attacks!

            sec_executions = db.query(TestExecutionModel).filter(TestExecutionModel.scan_id == sec_scan.id).all()
            assert all(e.status == "PASS" for e in sec_executions)

        finally:
            db.close()

    asyncio.run(run_scenario())


if __name__ == "__main__":
    print("Starting direct E2E test...")
    test_full_e2e_vulnerable_and_secured_scans()
    print("Direct E2E test completed successfully!")
