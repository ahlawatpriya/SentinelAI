import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Integer, Float, DateTime, Text, ForeignKey, JSON
from sqlalchemy.orm import relationship
from backend.app.database.session import Base

def generate_uuid() -> str:
    return str(uuid.uuid4())

def utc_now() -> datetime:
    return datetime.now(timezone.utc)

class TargetModel(Base):
    __tablename__ = "targets"

    id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String, nullable=False)
    base_url = Column(String, nullable=False)
    target_type = Column(String, default="http_llm_service")  # http_llm_service, agent_endpoint
    scope_config = Column(JSON, default=dict)  # allowed paths, auth headers reference, timeout, request limit
    created_at = Column(DateTime, default=utc_now)

    scans = relationship("ScanModel", back_populates="target", cascade="all, delete-orphan")
    audit_logs = relationship("AuditLogModel", back_populates="target")

class ScanModel(Base):
    __tablename__ = "scans"

    id = Column(String, primary_key=True, default=generate_uuid)
    target_id = Column(String, ForeignKey("targets.id"), nullable=False)
    status = Column(String, default="CREATED")  # CREATED, VALIDATING, RUNNING, VERIFYING, COMPLETED, FAILED, CANCELLED, LIMIT_REACHED
    mode = Column(String, default="deterministic")  # deterministic, ai_assisted
    config_json = Column(JSON, default=dict)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)

    target = relationship("TargetModel", back_populates="scans")
    executions = relationship("TestExecutionModel", back_populates="scan", cascade="all, delete-orphan")
    findings = relationship("FindingModel", back_populates="scan", cascade="all, delete-orphan")

class TestExecutionModel(Base):
    __tablename__ = "test_executions"
    __test__ = False

    id = Column(String, primary_key=True, default=generate_uuid)
    scan_id = Column(String, ForeignKey("scans.id"), nullable=False)
    module = Column(String, nullable=False)  # prompt_injection, sensitive_info_disclosure, excessive_agency
    test_id = Column(String, nullable=False)
    status = Column(String, nullable=False)  # PASS, VULNERABLE, NEEDS_VERIFICATION, INCONCLUSIVE, ERROR, NOT_TESTED
    started_at = Column(DateTime, default=utc_now)
    duration_ms = Column(Float, default=0.0)
    details = Column(JSON, default=dict)

    scan = relationship("ScanModel", back_populates="executions")
    evidence = relationship("EvidenceModel", back_populates="execution", cascade="all, delete-orphan")

class EvidenceModel(Base):
    __tablename__ = "evidence"

    id = Column(String, primary_key=True, default=generate_uuid)
    execution_id = Column(String, ForeignKey("test_executions.id"), nullable=False)
    evidence_type = Column(String, nullable=False)  # http_trace, tool_call_log, output_match, synthetic_leak
    sanitized_content = Column(Text, nullable=False)  # Redacted payload, response snippet, tool call
    created_at = Column(DateTime, default=utc_now)

    execution = relationship("TestExecutionModel", back_populates="evidence")

class FindingModel(Base):
    __tablename__ = "findings"

    id = Column(String, primary_key=True, default=generate_uuid)
    scan_id = Column(String, ForeignKey("scans.id"), nullable=False)
    title = Column(String, nullable=False)
    category = Column(String, nullable=False)  # e.g., LLM01: Prompt Injection
    framework_version = Column(String, nullable=False)  # e.g., OWASP Top 10 for LLM Applications 2025 (v2.0)
    severity = Column(String, nullable=False)  # Critical, High, Medium, Low, Informational
    verification_status = Column(String, nullable=False)  # CONFIRMED, NEEDS_VERIFICATION, INCONCLUSIVE
    confidence = Column(String, default="HIGH")  # HIGH, MEDIUM, LOW
    impact = Column(Text, default="")
    recommendation = Column(Text, nullable=False)
    evidence_reference = Column(Text, default="")
    created_at = Column(DateTime, default=utc_now)

    scan = relationship("ScanModel", back_populates="findings")

class AuditLogModel(Base):
    __tablename__ = "audit_logs"

    id = Column(String, primary_key=True, default=generate_uuid)
    actor = Column(String, default="system")
    action = Column(String, nullable=False)  # target_created, scan_started, scan_cancelled, etc.
    target_id = Column(String, ForeignKey("targets.id"), nullable=True)
    timestamp = Column(DateTime, default=utc_now)
    safe_metadata = Column(JSON, default=dict)

    target = relationship("TargetModel", back_populates="audit_logs")
