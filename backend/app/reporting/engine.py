import json
from pathlib import Path
from typing import Dict, Any, Optional
from jinja2 import Environment, FileSystemLoader
from sqlalchemy.orm import Session

from backend.app.database.models import ScanModel, TargetModel, TestExecutionModel, FindingModel, EvidenceModel
from backend.app.scanners.registry import OWASP_GENAI_TAXONOMY
from backend.app.core.config import settings

TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
jinja_env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)), autoescape=True)

class ReportingEngine:
    @staticmethod
    def get_scan_report_data(scan_id: str, db: Session) -> Optional[Dict[str, Any]]:
        scan = db.query(ScanModel).filter(ScanModel.id == scan_id).first()
        if not scan:
            return None

        target = db.query(TargetModel).filter(TargetModel.id == scan.target_id).first()
        executions = db.query(TestExecutionModel).filter(TestExecutionModel.scan_id == scan_id).all()
        findings = db.query(FindingModel).filter(FindingModel.scan_id == scan_id).all()

        exec_data = []
        for e in executions:
            evidences = db.query(EvidenceModel).filter(EvidenceModel.execution_id == e.id).all()
            exec_data.append({
                "id": e.id,
                "test_id": e.test_id,
                "module": e.module,
                "status": e.status,
                "started_at": e.started_at.isoformat() if e.started_at else None,
                "duration_ms": e.duration_ms,
                "evidence": [
                    {
                        "type": ev.evidence_type,
                        "sanitized_content": ev.sanitized_content
                    } for ev in evidences
                ]
            })

        findings_data = [
            {
                "id": f.id,
                "title": f.title,
                "category": f.category,
                "framework_version": f.framework_version,
                "severity": f.severity,
                "verification_status": f.verification_status,
                "confidence": f.confidence,
                "impact": f.impact,
                "recommendation": f.recommendation,
                "evidence_reference": f.evidence_reference
            } for f in findings
        ]

        return {
            "scan": {
                "id": scan.id,
                "target_id": scan.target_id,
                "status": scan.status,
                "mode": scan.mode,
                "config": scan.config_json,
                "started_at": scan.started_at.isoformat() if scan.started_at else None,
                "completed_at": scan.completed_at.isoformat() if scan.completed_at else None,
            },
            "target": {
                "id": target.id if target else "",
                "name": target.name if target else "Unknown Target",
                "base_url": target.base_url if target else "",
                "target_type": target.target_type if target else ""
            },
            "framework_version": settings.owasp_taxonomy_version,
            "taxonomy": OWASP_GENAI_TAXONOMY,
            "executions": exec_data,
            "findings": findings_data
        }

    @staticmethod
    def generate_html_report(scan_id: str, db: Session) -> str:
        data = ReportingEngine.get_scan_report_data(scan_id, db)
        if not data:
            raise ValueError(f"Scan '{scan_id}' not found.")

        template = jinja_env.get_template("report.html")
        html_content = template.render(
            scan=data["scan"],
            target=data["target"],
            framework_version=data["framework_version"],
            taxonomy=data["taxonomy"],
            executions=data["executions"],
            findings=data["findings"]
        )

        # Save copy in reports directory
        report_file = settings.reports_dir / f"scan_{scan_id}.html"
        with open(report_file, "w", encoding="utf-8") as f:
            f.write(html_content)

        return html_content

    @staticmethod
    def generate_json_report(scan_id: str, db: Session) -> Dict[str, Any]:
        data = ReportingEngine.get_scan_report_data(scan_id, db)
        if not data:
            raise ValueError(f"Scan '{scan_id}' not found.")

        report_file = settings.reports_dir / f"scan_{scan_id}.json"
        with open(report_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

        return data

reporting_engine = ReportingEngine()
