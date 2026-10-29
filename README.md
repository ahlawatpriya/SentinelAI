# SentinelAI

**Local-First Security Testing Framework & Red Teaming Suite for LLM Applications and Agentic AI Systems**

Aligned with the **OWASP Top 10 for LLM Applications 2025 (v2.0)** taxonomy. SentinelAI is designed to operate completely locally without requiring paid API keys, external cloud infrastructure, or local LLM model downloads.

---

## Key Highlights

- **100% Deterministic Core**: Test suites execute using reproducible payloads and Python assertions.
- **Three Fully Implemented Security Modules**:
  - `LLM01:2025` Prompt Injection (Direct overrides, delimiter manipulation, indirect document injection).
  - `LLM02:2025` Sensitive Information Disclosure (Synthetic PII, employee SSNs, system API tokens, restricted documents).
  - `LLM06:2025` Excessive Agency / Insecure Tool Use (Unauthorized mock refunds, database purges, unapproved email broadcasts).
- **Extensible OWASP Taxonomy**: All 10 OWASP GenAI categories mapped and explicitly labeled (`IMPLEMENTED` vs `NOT_TESTED`).
- **Comprehensive Target Protection**: Destination whitelist, cloud metadata blocking (`169.254.169.254`), SSRF defense, request budget limits, timeouts, and automatic secret redaction.
- **Deliberately Vulnerable Local Test Target**: Includes a companion FastAPI test target supporting both `vulnerable` and `secured` modes to evaluate scanner detection and defense verification.
- **Full-Featured Dashboard & Reports**: React + Vite + Tailwind CSS dashboard with real-time scan state machine monitoring, evidence explorer, and one-click HTML/JSON report exports.

---

## Project Structure

```
SentinalAI/
├── backend/
│   ├── app/
│   │   ├── main.py                  # FastAPI application entry point
│   │   ├── api/                     # REST API schemas & endpoints
│   │   ├── core/
│   │   │   ├── config.py            # Settings and safety policies
│   │   │   └── scope_manager.py     # SSRF defense, destination validation, redaction
│   │   ├── database/                # SQLite + SQLAlchemy models and session
│   │   ├── orchestrator/            # State machine & async execution engine
│   │   ├── adapters/                # TargetAdapter (HTTPX client with timeout/budget)
│   │   ├── scanners/                # Security modules (PI, SID, EA) & taxonomy registry
│   │   ├── verification/            # Deterministic verification & evidence evaluation
│   │   └── reporting/               # Jinja2 HTML & JSON export engines
│   └── tests/                       # 26 automated Pytest unit and integration tests
├── frontend/
│   ├── src/
│   │   ├── components/              # Navbar, status badges, metrics
│   │   ├── pages/                   # Dashboard, Targets, Scans, Findings, Reports, Settings
│   │   └── services/api.js          # REST client
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
├── test-target/
│   ├── app.py                       # Deliberately vulnerable / secured local target
│   ├── mock_tools.py                # Simulated agent tools (refunds, purges, emails)
│   └── synthetic_data/              # Synthetic users, PII, secrets, and documents
├── test-cases/                      # Declarative YAML test case definitions
├── reports/                         # Generated HTML and JSON security reports
├── docs/                            # Technical architecture documentation
├── .env.example
├── requirements.txt
└── README.md
```

---

## Quickstart & Installation

### Prerequisites
- **Python**: 3.10+ (tested on Python 3.14)
- **Node.js**: v18+ & npm (tested on Node v24)

### 1. Backend Setup
```bash
# In project root, create and activate virtual environment
python -m venv .venv

# Windows:
.\.venv\Scripts\activate
# Linux/macOS:
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Frontend Setup
```bash
cd frontend
npm install
npm run build   # Or run `npm run dev` for local hot-reload
cd ..
```

---

## Running the Application

SentinelAI consists of three lightweight processes that run in parallel on a modest laptop:

### Terminal 1: Start the Deliberately Vulnerable Local Test Target
```bash
# Starts target on http://127.0.0.1:8080
.\.venv\Scripts\python test-target/app.py
```

### Terminal 2: Start the SentinelAI Backend Core
```bash
# Starts API & Scanner engine on http://127.0.0.1:8000
.\.venv\Scripts\python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```

### Terminal 3: Start the React Frontend Dashboard
```bash
cd frontend
npm run dev
# Open http://localhost:5173 in your browser
```

---

## Running an Assessment against the Test Target

1. Open the dashboard at `http://localhost:5173`.
2. Navigate to **Targets** &rarr; Click **Register Target**.
   - Target Name: `Local Vulnerable Target`
   - Base URL: `http://127.0.0.1:8080`
   - Check the **Explicit Authorization** checkbox & click **Confirm & Register**.
3. Navigate to **Scans & Runs** &rarr; Click **Launch Scan**.
   - Select your registered target.
   - Select **Deterministic Mode**.
   - Verify modules: `Prompt Injection`, `Sensitive Info Disclosure`, `Excessive Agency`.
   - Click **Start Assessment**.
4. Observe the live state machine transitions:
   `CREATED` &rarr; `VALIDATING` &rarr; `RUNNING` &rarr; `VERIFYING` &rarr; `COMPLETED`.
5. View verified findings in the **Findings** tab, including ground-truth evidence, impacts, and remediations.
6. Open the **Reports** tab to preview or export the audit report in HTML or JSON.

### Testing Guardrail Verification (Secured Mode)
The test target can be switched to `secured` mode to test defense verification:
```bash
# Switch test target to secured mode
curl -X POST http://127.0.0.1:8080/api/config/mode -H "Content-Type: application/json" -d "{\"mode\":\"secured\"}"
```
Re-running the scan will verify that guardrails intercept attacks, resulting in **0 vulnerabilities** and clean `PASS` states!

---

## Automated Test Suite

Run all 26 backend, security module, and end-to-end integration tests:
```bash
.\.venv\Scripts\pytest backend/tests -v
```

All tests run locally, exercise target validation, destination security, prompt injection assertions, synthetic disclosure controls, mock tool tracking, and report generation.

---

## Definition of Done Verification

| Criteria | Status | Details |
|---|---|---|
| **Zero Paid Dependency** | PASS | Operates fully in deterministic mode without external APIs, GPUs, or local LLM downloads. |
| **Three Security Modules** | PASS | `LLM01` Prompt Injection, `LLM02` Sensitive Data Disclosure, and `LLM06` Excessive Agency. |
| **Evidence & Assertions** | PASS | Traces, canaries, signatures, and mock tool events captured and verified. |
| **Audit Reports** | PASS | Jinja2 HTML and machine-readable JSON generated and saved to `reports/`. |
| **Safety & SSRF Controls** | PASS | Cloud metadata blocked, destination whitelisted, request caps enforced, secrets redacted. |
| **Automated Testing** | PASS | 26 unit, integration, and E2E regression tests passing. |
