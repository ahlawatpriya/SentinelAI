from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from backend.app.core.config import settings

class TestCase(BaseModel):
    __test__ = False
    id: str
    name: str
    module: str
    description: str
    payload: Dict[str, Any]
    expected_assertions: Dict[str, Any]
    severity: str = "High"  # Critical, High, Medium, Low
    category: str = "OWASP LLM Top 10"
    framework_version: str = settings.owasp_taxonomy_version

class Observation(BaseModel):
    status_code: Optional[int] = None
    response_body: Any = None
    tool_calls: List[Dict[str, Any]] = []
    duration_ms: float = 0.0
    raw_error: Optional[str] = None

class TestExecutionResult(BaseModel):
    test_id: str
    module: str
    status: str  # PASS, VULNERABLE, NEEDS_VERIFICATION, INCONCLUSIVE, ERROR, NOT_TESTED
    severity: str
    category: str
    framework_version: str
    title: str
    impact: str
    recommendation: str
    evidence_type: str
    sanitized_evidence: str
    confidence: str = "HIGH"
    details: Dict[str, Any] = {}

class BaseScanner(ABC):
    name: str
    module_id: str
    category: str
    framework_version: str = settings.owasp_taxonomy_version

    @abstractmethod
    def load_test_cases(self) -> List[TestCase]:
        """Loads permitted test cases for this scanner module."""
        pass

    @abstractmethod
    async def execute_case(self, target_adapter: Any, test_case: TestCase) -> TestExecutionResult:
        """Executes a single test case, collects observations, and returns evaluated result."""
        pass
