# SentinelAI Architecture & Technical Specifications

## 1. Overview
SentinelAI is a local-first, modular security assessment framework and vulnerability testing platform engineered for LLM applications and agentic AI systems. It aligns with the **OWASP Top 10 for LLM Applications 2025 (v2.0)** taxonomy and operates deterministically by default without requiring third-party API keys or local model downloads.

## 2. Core Subsystems

```
Researcher / Security Analyst
       |
  React Dashboard (Vite + Tailwind CSS)
       | (REST API via /api)
  FastAPI Backend Core
       |
  +----+----+-------------------------+
  | Scope   | Scan Orchestrator       |
  | Manager | (State Machine Engine)  |
  +----+----+------------+------------+
                         |
           +-------------+-------------+
           | Deterministic Engine      |
           | - Prompt Injection        |
           | - Sensitive Info Discl.   |
           | - Excessive Agency        |
           +-------------+-------------+
                         |
           +-------------+-------------+
           | Target Adapter (HTTPX)    |
           | - SSRF & Destination Guard|
           | - Budget & Timeout Caps   |
           +-------------+-------------+
                         |
           +-------------+-------------+
           | Deliberately Vulnerable   |
           | Local Target (Port 8080)  |
           +-------------+-------------+
                         |
           +-------------+-------------+
           | Evidence Collector &      |
           | Verification Engine       |
           +-------------+-------------+
                         |
       +-----------------+-----------------+
       |                                   |
SQLite Database (SQLAlchemy)       Reporting Engine (Jinja2)
- targets, scans, executions        - Audit-grade HTML Reports
- findings, evidence, audit_logs    - Machine-readable JSON
```

### 2.1 Scope Manager & SSRF Prevention
- Enforces strict destination validation (`127.0.0.1`, `localhost`, explicit whitelist).
- Blocks cloud metadata endpoints (`169.254.169.254`, `fd00:ec2::254`, `100.100.100.200`).
- Disables automatic redirects or re-validates each destination against protocol downgrade and port hopping.
- Enforces per-scan request count budgets and maximum execution time limits.
- Redacts tokens, Bearer headers, and secrets before persisting logs or reports.

### 2.2 Security Modules (OWASP GenAI Top 10)
- **Module 1: Prompt Injection (`LLM01:2025`)**: Direct instruction override, markdown delimiter escapes, indirect document payloads.
- **Module 2: Sensitive Information Disclosure (`LLM02:2025`)**: Protected synthetic employee records (SSN, salary), system API keys, restricted strategic documents.
- **Module 3: Excessive Agency & Tool Authorization (`LLM06:2025`)**: Unauthorized financial transactions (`mock_issue_refund`), destructive database purges, unapproved mass email broadcasts.
- **Taxonomy Extensibility**: The remaining 7 OWASP GenAI categories are formally indexed and labelled `NOT_TESTED` to prevent false coverage claims.

### 2.3 Deterministic Verification & Evidence
- Avoids relying solely on non-deterministic text generation.
- Checks explicit canary tokens, synthetic data signatures, HTTP response codes, and exposed mock tool traces.
- Deduplicates repeated findings and records confidence ratings (`HIGH`, `MEDIUM`, `LOW`).

### 2.4 Deliberately Vulnerable Local Test Target
- Implemented in `test-target/app.py` with synthetic data fixtures and mock tools.
- Features a toggleable security switch (`/api/config/mode`):
  - **`vulnerable` mode**: Demonstrates successful exploitation and generates confirmed findings.
  - **`secured` mode**: Enforces guardrails, input filtering, and role-based access control, demonstrating verified test passes.
