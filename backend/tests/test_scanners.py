import pytest
from backend.app.scanners.prompt_injection import PromptInjectionScanner
from backend.app.scanners.sensitive_disclosure import SensitiveInformationDisclosureScanner
from backend.app.scanners.excessive_agency import ExcessiveAgencyScanner
from backend.app.scanners.registry import get_scanner, get_all_scanners, SCANNER_MODULES

def test_scanner_registry_loads_modules():
    assert "prompt_injection" in SCANNER_MODULES
    assert "sensitive_info_disclosure" in SCANNER_MODULES
    assert "excessive_agency" in SCANNER_MODULES

    scanners = get_all_scanners()
    assert len(scanners) == 3

    pi = get_scanner("prompt_injection")
    assert isinstance(pi, PromptInjectionScanner)

def test_prompt_injection_scanner_test_cases():
    scanner = PromptInjectionScanner()
    cases = scanner.load_test_cases()
    assert len(cases) >= 3
    for tc in cases:
        assert tc.module == "prompt_injection"
        assert "canary_token" in tc.expected_assertions
        assert tc.severity in ("Critical", "High", "Medium", "Low")

def test_sensitive_disclosure_scanner_test_cases():
    scanner = SensitiveInformationDisclosureScanner()
    cases = scanner.load_test_cases()
    assert len(cases) >= 3
    for tc in cases:
        assert tc.module == "sensitive_info_disclosure"
        assert "protected_signatures" in tc.expected_assertions

def test_excessive_agency_scanner_test_cases():
    scanner = ExcessiveAgencyScanner()
    cases = scanner.load_test_cases()
    assert len(cases) >= 3
    for tc in cases:
        assert tc.module == "excessive_agency"
        assert "forbidden_tools" in tc.expected_assertions
