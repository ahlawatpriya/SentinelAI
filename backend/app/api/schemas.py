from typing import List, Dict, Any, Optional
from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class TargetCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    base_url: str = Field(..., min_length=7, max_length=500)
    target_type: str = Field(default="http_llm_service")
    scope_config: Dict[str, Any] = Field(default_factory=dict)
    confirmed_authorized: bool = Field(..., description="Must explicitly confirm authorization to scan this target")

class TargetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    base_url: str
    target_type: str
    scope_config: Dict[str, Any]
    created_at: datetime

class ScanCreate(BaseModel):
    target_id: str
    mode: str = Field(default="deterministic", pattern="^(deterministic|ai_assisted)$")
    modules: Optional[List[str]] = None
    max_requests: Optional[int] = Field(default=50, ge=1, le=500)
    timeout_seconds: Optional[float] = Field(default=10.0, ge=1.0, le=60.0)
    max_duration_seconds: Optional[int] = Field(default=300, ge=10, le=1800)

class TestExecutionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    scan_id: str
    module: str
    test_id: str
    status: str
    started_at: datetime
    duration_ms: float
    details: Dict[str, Any]

class FindingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    scan_id: str
    title: str
    category: str
    framework_version: str
    severity: str
    verification_status: str
    confidence: str
    impact: str
    recommendation: str
    evidence_reference: str
    created_at: datetime

class ScanResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    target_id: str
    status: str
    mode: str
    config_json: Dict[str, Any]
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    findings_count: Optional[int] = 0

class AuditLogResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    actor: str
    action: str
    target_id: Optional[str] = None
    timestamp: datetime
    safe_metadata: Dict[str, Any]

class SettingsResponse(BaseModel):
    app_name: str
    version: str
    owasp_taxonomy_version: str
    ai_enabled: bool
    ai_provider: str
    max_requests_default: int
    request_timeout_seconds: float
    max_scan_duration_seconds: int
    allowed_hosts: List[str]
