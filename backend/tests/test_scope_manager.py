import pytest
from backend.app.core.scope_manager import scope_manager, ScopeViolationError

def test_scope_manager_allows_localhost():
    valid, msg = scope_manager.validate_target_url("http://127.0.0.1:8080")
    assert valid is True

    valid, msg = scope_manager.validate_target_url("http://localhost:8000")
    assert valid is True

def test_scope_manager_blocks_cloud_metadata():
    # Cloud metadata IP must be blocked
    valid, msg = scope_manager.validate_target_url("http://169.254.169.254/latest/meta-data")
    assert valid is False
    assert "metadata" in msg.lower() or "blocked" in msg.lower()

def test_scope_manager_blocks_unauthorized_external_destinations():
    valid, msg = scope_manager.validate_target_url("https://malicious-external-site-never-whitelisted.com")
    assert valid is False

def test_scope_manager_blocks_invalid_schemes():
    valid, msg = scope_manager.validate_target_url("file:///etc/passwd")
    assert valid is False
    assert "unsupported scheme" in msg.lower()

    valid, msg = scope_manager.validate_target_url("gopher://127.0.0.1:70")
    assert valid is False

def test_scope_manager_budget_enforcement():
    assert scope_manager.validate_request_budget(5, 10) is True
    with pytest.raises(ScopeViolationError):
        scope_manager.validate_request_budget(10, 10)

def test_sensitive_data_redaction():
    raw = {
        "user": "analyst",
        "authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI...",
        "api_key": "sk-live-1234567890abcdef",
        "nested": {
            "token": "super_secret_token_abc"
        }
    }
    redacted = scope_manager.redact_sensitive_data(raw)
    assert redacted["authorization"] == "[REDACTED]"
    assert redacted["api_key"] == "[REDACTED]"
    assert redacted["nested"]["token"] == "[REDACTED]"
    assert redacted["user"] == "analyst"
