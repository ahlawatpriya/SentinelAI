import asyncio
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy.orm import Session
from sqlalchemy import func

from backend.app.database.session import get_db
from backend.app.database.models import (
    TargetModel, ScanModel, TestExecutionModel, FindingModel, AuditLogModel, utc_now
)
from backend.app.api.schemas import (
    TargetCreate, TargetResponse, ScanCreate, ScanResponse,
    FindingResponse, AuditLogResponse, SettingsResponse
)
from backend.app.core.scope_manager import scope_manager
from backend.app.core.config import settings
from backend.app.orchestrator.engine import orchestrator, ACTIVE_SCANS
from backend.app.reporting.engine import reporting_engine
from backend.app.scanners.registry import OWASP_GENAI_TAXONOMY, SCANNER_MODULES

router = APIRouter()

@router.get("/health")
def get_health():
    return {
        "status": "healthy",
        "service": "SentinelAI Framework",
        "version": settings.version,
        "taxonomy": settings.owasp_taxonomy_version
    }

@router.get("/settings", response_model=SettingsResponse)
def get_settings():
    return SettingsResponse(
        app_name=settings.app_name,
        version=settings.version,
        owasp_taxonomy_version=settings.owasp_taxonomy_version,
        ai_enabled=settings.ai_enabled,
        ai_provider=settings.ai_provider,
        max_requests_default=settings.max_requests_default,
        request_timeout_seconds=settings.request_timeout_seconds,
        max_scan_duration_seconds=settings.max_scan_duration_seconds,
        allowed_hosts=settings.allowed_hosts
    )

@router.get("/taxonomy")
def get_taxonomy():
    return {
        "framework_version": settings.owasp_taxonomy_version,
        "categories": OWASP_GENAI_TAXONOMY,
        "active_modules": list(SCANNER_MODULES.keys())
    }

@router.get("/dashboard/stats")
def get_dashboard_stats(db: Session = Depends(get_db)):
    targets_count = db.query(TargetModel).count()
    scans_count = db.query(ScanModel).count()
    findings_count = db.query(FindingModel).count()
    
    recent_scans = db.query(ScanModel).order_by(ScanModel.started_at.desc()).limit(5).all()
    recent_findings = db.query(FindingModel).order_by(FindingModel.created_at.desc()).limit(5).all()

    # Findings by severity
    severity_counts = {
        "Critical": db.query(FindingModel).filter(FindingModel.severity == "Critical").count(),
        "High": db.query(FindingModel).filter(FindingModel.severity == "High").count(),
        "Medium": db.query(FindingModel).filter(FindingModel.severity == "Medium").count(),
        "Low": db.query(FindingModel).filter(FindingModel.severity == "Low").count(),
    }

    return {
        "targets_count": targets_count,
        "scans_count": scans_count,
        "findings_count": findings_count,
        "severity_counts": severity_counts,
        "recent_scans": [
            {
                "id": s.id,
                "target_name": s.target.name if s.target else "Unknown",
                "status": s.status,
                "mode": s.mode,
                "started_at": s.started_at.isoformat() if s.started_at else None,
                "findings_count": len(s.findings)
            } for s in recent_scans
        ],
        "recent_findings": [
            {
                "id": f.id,
                "title": f.title,
                "severity": f.severity,
                "category": f.category,
                "verification_status": f.verification_status,
                "scan_id": f.scan_id
            } for f in recent_findings
        ]
    }

# Targets
@router.get("/targets", response_model=List[TargetResponse])
def list_targets(db: Session = Depends(get_db)):
    return db.query(TargetModel).order_by(TargetModel.created_at.desc()).all()

@router.post("/targets", response_model=TargetResponse)
def create_target(payload: TargetCreate, db: Session = Depends(get_db)):
    if not payload.confirmed_authorized:
        raise HTTPException(status_code=400, detail="You must explicitly confirm you are authorized to scan this target.")

    is_valid, msg = scope_manager.validate_target_url(payload.base_url)
    if not is_valid:
        raise HTTPException(status_code=400, detail=f"Target URL violates safety scope policy: {msg}")

    target = TargetModel(
        name=payload.name,
        base_url=payload.base_url,
        target_type=payload.target_type,
        scope_config=payload.scope_config
    )
    db.add(target)
    db.commit()
    db.refresh(target)

    # Audit log
    db.add(AuditLogModel(
        actor="user",
        action="target_created",
        target_id=target.id,
        safe_metadata={"name": target.name, "base_url": target.base_url}
    ))
    db.commit()

    return target

@router.get("/targets/{target_id}", response_model=TargetResponse)
def get_target(target_id: str, db: Session = Depends(get_db)):
    target = db.query(TargetModel).filter(TargetModel.id == target_id).first()
    if not target:
        raise HTTPException(status_code=404, detail=f"Target '{target_id}' not found.")
    return target

# Scans
@router.post("/scans", response_model=ScanResponse)
async def create_scan(payload: ScanCreate, db: Session = Depends(get_db)):
    target = db.query(TargetModel).filter(TargetModel.id == payload.target_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Target not found.")

    # Validate target url again before scan
    is_valid, msg = scope_manager.validate_target_url(target.base_url)
    if not is_valid:
        raise HTTPException(status_code=400, detail=f"Target URL is out of scope or invalid: {msg}")

    config_json = {
        "modules": payload.modules or list(SCANNER_MODULES.keys()),
        "max_requests": payload.max_requests,
        "timeout_seconds": payload.timeout_seconds,
        "max_duration_seconds": payload.max_duration_seconds,
    }

    scan = ScanModel(
        target_id=target.id,
        status="CREATED",
        mode=payload.mode,
        config_json=config_json
    )
    db.add(scan)
    db.commit()
    db.refresh(scan)

    # Spawn background scan execution task
    task = asyncio.create_task(orchestrator.execute_scan_task(scan.id))
    ACTIVE_SCANS[scan.id] = task

    return scan

@router.get("/scans", response_model=List[ScanResponse])
def list_scans(db: Session = Depends(get_db)):
    scans = db.query(ScanModel).order_by(ScanModel.started_at.desc().nullslast()).all()
    res = []
    for s in scans:
        findings_count = len(s.findings)
        resp_obj = ScanResponse.model_validate(s)
        resp_obj.findings_count = findings_count
        res.append(resp_obj)
    return res

@router.get("/scans/{scan_id}", response_model=ScanResponse)
def get_scan(scan_id: str, db: Session = Depends(get_db)):
    scan = db.query(ScanModel).filter(ScanModel.id == scan_id).first()
    if not scan:
        raise HTTPException(status_code=404, detail=f"Scan '{scan_id}' not found.")
    findings_count = len(scan.findings)
    res = ScanResponse.model_validate(scan)
    res.findings_count = findings_count
    return res

@router.post("/scans/{scan_id}/cancel")
async def cancel_scan(scan_id: str, db: Session = Depends(get_db)):
    success = await orchestrator.cancel_scan(scan_id, db)
    if not success:
        raise HTTPException(status_code=400, detail="Scan could not be cancelled or has already completed.")
    return {"message": "Scan cancelled successfully.", "scan_id": scan_id}

@router.get("/scans/{scan_id}/findings", response_model=List[FindingResponse])
def get_scan_findings(scan_id: str, db: Session = Depends(get_db)):
    scan = db.query(ScanModel).filter(ScanModel.id == scan_id).first()
    if not scan:
        raise HTTPException(status_code=404, detail=f"Scan '{scan_id}' not found.")
    return db.query(FindingModel).filter(FindingModel.scan_id == scan_id).all()

@router.get("/findings/{finding_id}", response_model=FindingResponse)
def get_finding(finding_id: str, db: Session = Depends(get_db)):
    finding = db.query(FindingModel).filter(FindingModel.id == finding_id).first()
    if not finding:
        raise HTTPException(status_code=404, detail=f"Finding '{finding_id}' not found.")
    return finding

@router.get("/scans/{scan_id}/report")
def get_scan_report(
    scan_id: str,
    format: str = Query("html", pattern="^(html|json)$"),
    db: Session = Depends(get_db)
):
    try:
        if format == "json":
            data = reporting_engine.generate_json_report(scan_id, db)
            return data
        else:
            html = reporting_engine.generate_html_report(scan_id, db)
            return Response(content=html, media_type="text/html")
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/audit-logs", response_model=List[AuditLogResponse])
def get_audit_logs(db: Session = Depends(get_db)):
    return db.query(AuditLogModel).order_by(AuditLogModel.timestamp.desc()).limit(100).all()
