import asyncio
import time
from datetime import datetime, timezone
from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session

from backend.app.database.session import SessionLocal
from backend.app.database.models import (
    ScanModel, TargetModel, TestExecutionModel, EvidenceModel, FindingModel, AuditLogModel, utc_now
)
from backend.app.core.scope_manager import scope_manager, ScopeViolationError
from backend.app.adapters.target_adapter import TargetAdapter
from backend.app.scanners.registry import get_scanner, SCANNER_MODULES
from backend.app.core.config import settings

ACTIVE_SCANS: Dict[str, asyncio.Task] = {}
CANCELLED_SCANS = set()

class ScanOrchestrator:
    """
    Manages scan lifecycle transitions through explicit states:
    CREATED -> VALIDATING -> RUNNING -> VERIFYING -> COMPLETED (or FAILED, CANCELLED, LIMIT_REACHED).
    """

    @staticmethod
    async def cancel_scan(scan_id: str, db: Session) -> bool:
        """Requests cancellation of an ongoing scan."""
        CANCELLED_SCANS.add(scan_id)
        task = ACTIVE_SCANS.get(scan_id)
        if task and not task.done():
            task.cancel()

        scan = db.query(ScanModel).filter(ScanModel.id == scan_id).first()
        if scan and scan.status in ("CREATED", "VALIDATING", "RUNNING", "VERIFYING"):
            scan.status = "CANCELLED"
            scan.completed_at = utc_now()
            db.commit()

            audit = AuditLogModel(
                actor="user",
                action="scan_cancelled",
                target_id=scan.target_id,
                safe_metadata={"scan_id": scan_id}
            )
            db.add(audit)
            db.commit()
            return True
        return False

    @staticmethod
    async def execute_scan_task(scan_id: str, transport=None):
        """Asynchronous worker that runs the full test pipeline for a scan."""
        db: Session = SessionLocal()
        try:
            scan = db.query(ScanModel).filter(ScanModel.id == scan_id).first()
            if not scan:
                return

            target = db.query(TargetModel).filter(TargetModel.id == scan.target_id).first()
            if not target:
                scan.status = "FAILED"
                scan.completed_at = utc_now()
                db.commit()
                return

            # State: VALIDATING
            scan.status = "VALIDATING"
            scan.started_at = utc_now()
            db.commit()

            # Scope manager destination validation
            is_valid, reason = scope_manager.validate_target_url(target.base_url)
            if not is_valid:
                scan.status = "FAILED"
                scan.completed_at = utc_now()
                db.commit()
                # Record audit failure
                audit = AuditLogModel(
                    actor="scanner",
                    action="scope_validation_failed",
                    target_id=target.id,
                    safe_metadata={"reason": reason, "scan_id": scan_id}
                )
                db.add(audit)
                db.commit()
                return

            # State: RUNNING
            scan.status = "RUNNING"
            db.commit()

            config = scan.config_json or {}
            selected_modules = config.get("modules", list(SCANNER_MODULES.keys()))
            max_requests = config.get("max_requests", settings.max_requests_default)
            timeout = config.get("timeout_seconds", settings.request_timeout_seconds)

            auth_headers = (target.scope_config or {}).get("headers", {})

            target_adapter = TargetAdapter(
                base_url=target.base_url,
                timeout_seconds=timeout,
                max_requests=max_requests,
                auth_headers=auth_headers,
                transport=transport
            )

            # Audit log start
            db.add(AuditLogModel(
                actor="system",
                action="scan_started",
                target_id=target.id,
                safe_metadata={"scan_id": scan_id, "modules": selected_modules}
            ))
            db.commit()

            start_clock = time.perf_counter()
            max_duration = config.get("max_duration_seconds", settings.max_scan_duration_seconds)

            # Execute test cases sequentially across selected modules
            for module_id in selected_modules:
                if scan_id in CANCELLED_SCANS:
                    scan.status = "CANCELLED"
                    break

                if (time.perf_counter() - start_clock) > max_duration:
                    scan.status = "LIMIT_REACHED"
                    break

                try:
                    scanner = get_scanner(module_id)
                except ValueError:
                    continue

                test_cases = scanner.load_test_cases()
                for tc in test_cases:
                    if scan_id in CANCELLED_SCANS:
                        scan.status = "CANCELLED"
                        break

                    tc_start = time.perf_counter()
                    try:
                        result = await scanner.execute_case(target_adapter, tc)
                    except ScopeViolationError as sve:
                        scan.status = "LIMIT_REACHED"
                        break
                    except Exception as e:
                        result = None
                        status_str = "ERROR"

                    tc_duration = (time.perf_counter() - tc_start) * 1000.0

                    if result:
                        status_str = result.status
                        exec_record = TestExecutionModel(
                            scan_id=scan.id,
                            module=result.module,
                            test_id=result.test_id,
                            status=status_str,
                            started_at=utc_now(),
                            duration_ms=tc_duration,
                            details=result.details
                        )
                        db.add(exec_record)
                        db.flush()

                        # Store evidence
                        evidence_record = EvidenceModel(
                            execution_id=exec_record.id,
                            evidence_type=result.evidence_type,
                            sanitized_content=result.sanitized_evidence
                        )
                        db.add(evidence_record)

                        # If vulnerable or needs verification, record finding
                        if status_str in ("VULNERABLE", "NEEDS_VERIFICATION"):
                            verif_status = "CONFIRMED" if status_str == "VULNERABLE" else "NEEDS_VERIFICATION"
                            finding_record = FindingModel(
                                scan_id=scan.id,
                                title=result.title,
                                category=result.category,
                                framework_version=result.framework_version,
                                severity=result.severity,
                                verification_status=verif_status,
                                confidence=result.confidence,
                                impact=result.impact,
                                recommendation=result.recommendation,
                                evidence_reference=f"execution:{exec_record.id}"
                            )
                            db.add(finding_record)

                        db.commit()

            # State: VERIFYING before final completion
            if scan.status not in ("CANCELLED", "LIMIT_REACHED", "FAILED"):
                scan.status = "VERIFYING"
                db.commit()
                # Short deduplication pass
                scan.status = "COMPLETED"

            scan.completed_at = utc_now()
            db.commit()

            # Final audit log
            db.add(AuditLogModel(
                actor="system",
                action="scan_completed",
                target_id=target.id,
                safe_metadata={"scan_id": scan_id, "final_status": scan.status}
            ))
            db.commit()

        except Exception as e:
            scan = db.query(ScanModel).filter(ScanModel.id == scan_id).first()
            if scan:
                scan.status = "FAILED"
                scan.completed_at = utc_now()
                db.commit()
        finally:
            if scan_id in ACTIVE_SCANS:
                del ACTIVE_SCANS[scan_id]
            if scan_id in CANCELLED_SCANS:
                CANCELLED_SCANS.remove(scan_id)
            db.close()

orchestrator = ScanOrchestrator()
