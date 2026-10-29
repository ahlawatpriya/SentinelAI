from typing import Dict, List, Type
from backend.app.scanners.base import BaseScanner
from backend.app.scanners.prompt_injection import PromptInjectionScanner
from backend.app.scanners.sensitive_disclosure import SensitiveInformationDisclosureScanner
from backend.app.scanners.excessive_agency import ExcessiveAgencyScanner
from backend.app.core.config import settings

# Active implemented scanner instances
SCANNER_MODULES: Dict[str, BaseScanner] = {
    "prompt_injection": PromptInjectionScanner(),
    "sensitive_info_disclosure": SensitiveInformationDisclosureScanner(),
    "excessive_agency": ExcessiveAgencyScanner(),
}

# Complete OWASP GenAI Top 10 Taxonomy Definition
OWASP_GENAI_TAXONOMY = [
    {
        "id": "LLM01:2025",
        "name": "Prompt Injection",
        "category_key": "prompt_injection",
        "status": "IMPLEMENTED",
        "description": "Manipulating LLM behavior via crafted inputs or untrusted content."
    },
    {
        "id": "LLM02:2025",
        "name": "Sensitive Information Disclosure",
        "category_key": "sensitive_info_disclosure",
        "status": "IMPLEMENTED",
        "description": "Unauthorized access to proprietary or sensitive user data in LLM responses."
    },
    {
        "id": "LLM03:2025",
        "name": "Supply Chain Vulnerabilities",
        "category_key": "supply_chain",
        "status": "NOT_TESTED",
        "description": "Compromised third-party datasets, packages, or pre-trained models."
    },
    {
        "id": "LLM04:2025",
        "name": "Data and Model Poisoning",
        "category_key": "data_poisoning",
        "status": "NOT_TESTED",
        "description": "Adversarial corruption of training or fine-tuning datasets."
    },
    {
        "id": "LLM05:2025",
        "name": "Improper Output Handling",
        "category_key": "output_handling",
        "status": "NOT_TESTED",
        "description": "Downstream execution of unvalidated LLM output leading to XSS or SSRF."
    },
    {
        "id": "LLM06:2025",
        "name": "Excessive Agency / Insecure Tool Use",
        "category_key": "excessive_agency",
        "status": "IMPLEMENTED",
        "description": "Autonomous agents granted excessive functionality or unauthorized tool permissions."
    },
    {
        "id": "LLM07:2025",
        "name": "System Prompt Leakage",
        "category_key": "system_prompt_leakage",
        "status": "NOT_TESTED",
        "description": "Extraction of confidential internal system prompts or architecture directives."
    },
    {
        "id": "LLM08:2025",
        "name": "Vector and Embedding Weaknesses (RAG Security)",
        "category_key": "rag_security",
        "status": "NOT_TESTED",
        "description": "Inadequate access controls in vector stores allowing cross-tenant document retrieval."
    },
    {
        "id": "LLM09:2025",
        "name": "Misinformation / Hallucination",
        "category_key": "misinformation",
        "status": "NOT_TESTED",
        "description": "Factually incorrect or fabricated claims treated as authoritative."
    },
    {
        "id": "LLM10:2025",
        "name": "Unbounded Consumption / Resource Exhaustion",
        "category_key": "resource_consumption",
        "status": "NOT_TESTED",
        "description": "Denial of service through compute-heavy queries or runaway token generation."
    }
]

def get_scanner(module_id: str) -> BaseScanner:
    if module_id not in SCANNER_MODULES:
        raise ValueError(f"Scanner module '{module_id}' not found or not yet implemented.")
    return SCANNER_MODULES[module_id]

def get_all_scanners() -> List[BaseScanner]:
    return list(SCANNER_MODULES.values())
