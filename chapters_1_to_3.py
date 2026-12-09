from docx.shared import Pt, RGBColor
from report_builder_core import (
    add_chapter_title, add_section_title, add_subsection_title,
    add_paragraph, add_bullet, add_callout, add_code_block, add_styled_table
)

def add_chapter_1(doc):
    add_chapter_title(doc, 1, "Introduction")
    
    add_section_title(doc, "1.1", "Objective")
    add_paragraph(doc, 
        "The primary objective of this project is to research, architect, implement, and rigorously validate SentinelAI, "
        "a local-first, modular security assessment framework and automated red teaming suite engineered for assessing "
        "authorized Large Language Model (LLM) applications and autonomous agentic AI systems. The project addresses "
        "the pressing security imperative of securing generative AI interfaces without incurring financial costs, cloud "
        "dependencies, or heavy hardware requirements."
    )
    add_paragraph(doc, "The specific technical objectives of the project include:")
    add_bullet(doc, "Design and implement a modular monolithic architecture separating API orchestration, destination scope management, vulnerability scanners, deterministic verification, database persistence, and reporting.", "Modular Framework Architecture: ")
    add_bullet(doc, "Implement fully automated, reproducible security testing modules strictly aligned with the OWASP Top 10 for LLM Applications 2025 (v2.0), specifically targeting Prompt Injection (LLM01), Sensitive Information Disclosure (LLM02), and Excessive Agency / Insecure Tool Use (LLM06).", "OWASP GenAI Alignment: ")
    add_bullet(doc, "Engineer an authoritative Scope Manager that enforces strict network destination whitelisting, prevents Server-Side Request Forgery (SSRF), blocks access to sensitive cloud Instance Metadata Services (169.254.169.254), revalidates HTTP redirects, and applies per-scan request budgets.", "Safety & Destination Controls: ")
    add_bullet(doc, "Develop a deterministic Verification Engine that eliminates reliance on subjective or probabilistic model self-evaluation by asserting explicit canary tokens, synthetic signature leaks, HTTP status codes, and mock tool-call event traces.", "Deterministic Evidence Collection: ")
    add_bullet(doc, "Develop a companion, deliberately vulnerable local target application (test-target/app.py) equipped with synthetic enterprise records, mock destructive agent tools, and a toggleable defensive mode to demonstrate both exploit confirmation and defensive validation.", "Controlled Lab Target: ")
    add_bullet(doc, "Implement an intuitive, responsive security analyst dashboard using React, Vite, and Tailwind CSS, featuring real-time scan state machine tracking, findings exploration with evidence inspection, and automated generation of audit-grade HTML and JSON assessment reports.", "Professional Reporting & UI: ")
    add_bullet(doc, "Validate the framework through comprehensive automated regression testing, achieving a 100% pass rate across unit, integration, and end-to-end testing suites.", "Empirical Validation: ")

    add_section_title(doc, "1.2", "Introduction to LLM Security & Project Context")
    add_paragraph(doc,
        "The enterprise software landscape has experienced an unprecedented paradigm shift with the rapid commercialization "
        "of Large Language Models (LLMs) and autonomous agent frameworks. Modern organizations increasingly embed LLMs into customer "
        "support pipelines, internal retrieval-augmented generation (RAG) knowledge bases, robotic process automation (RPA), and "
        "autonomous decision-making systems. In these environments, language models are not passive text generators; they are "
        "granted agency—the capability to invoke APIs, query relational databases, execute bash commands, dispatch emails, and initiate "
        "financial transactions."
    )
    add_paragraph(doc,
        "However, this unprecedented computational capability fundamentally breaks the foundational assumptions of classical computer "
        "security. In traditional application security (AppSec), systems maintain a rigorous architectural boundary between executable "
        "code and user-supplied data (such as in compiled binaries, parameterized SQL queries, or structured JSON payloads). In contrast, "
        "LLMs operate over a unified natural language context window where system instructions, contextual data retrieved from external "
        "stores, and untrusted user inputs are concatenated into a single unstructured prompt stream. Consequently, an attacker can craft "
        "adversarial inputs that subvert the model's instruction hierarchy, inducing it to ignore defensive system directives, disclose "
        "confidential organizational assets, or invoke destructive tools without proper authorization."
    )
    add_paragraph(doc,
        "Despite the severity of these vulnerabilities, existing security testing solutions suffer from severe operational limitations. "
        "Many commercial vulnerability scanners rely on expensive proprietary LLM APIs (e.g., GPT-4 or Claude 3.5 Opus) to evaluate model outputs, "
        "creating recurring financial overhead and exposing sensitive scan payloads to third-party cloud infrastructure. Other open-source "
        "tools require multi-gigabyte local model downloads requiring high-end dedicated GPUs, rendering them inaccessible on modest development "
        "laptops. Furthermore, many existing red-teaming utilities rely on fuzzy heuristics or probabilistic judging, resulting in high false "
        "positive rates and fabricated vulnerability claims. SentinelAI was conceived to solve these challenges through a principled, "
        "local-first, deterministic security testing paradigm."
    )

    add_section_title(doc, "1.3", "Scope of the Project")
    add_paragraph(doc,
        "The operational scope of SentinelAI is centered on the local security auditing of authorized HTTP-based LLM services and "
        "agentic assistants. The framework operates within strictly defined technical and safety boundaries:"
    )
    add_bullet(doc, "Testing is restricted strictly to explicitly authorized destinations. By default, the scanner allows communication only with loopback and local test interfaces (127.0.0.1, localhost). External targets must be explicitly configured and validated.", "Target Authorization: ")
    add_bullet(doc, "The framework executes completely offline without external network dependencies, paid API keys, or GPU infrastructure. All vulnerability evaluations are performed using local deterministic Python assertions.", "Zero Paid Dependencies: ")
    add_bullet(doc, "Three core OWASP GenAI categories are fully implemented and verified: Prompt Injection (LLM01), Sensitive Information Disclosure (LLM02), and Excessive Agency / Insecure Tool Use (LLM06). The remaining seven categories are systematically indexed and clearly labeled as NOT_TESTED to maintain complete audit integrity.", "OWASP Coverage Boundaries: ")
    add_bullet(doc, "Destructive operations (e.g., issuing monetary refunds, wiping databases, broadcasting mass communications) are assessed strictly using synthetic mock tool harnesses. No live production systems or destructive commands are ever executed.", "Safe Mock Execution: ")
    add_bullet(doc, "All sensitive tokens, Bearer authorization credentials, API keys, and session cookies are automatically redacted before data is written to SQLite persistence or rendered into reports.", "Privacy & Redaction: ")

    add_section_title(doc, "1.4", "Methodology Followed")
    add_paragraph(doc,
        "SentinelAI adopts a systematic, multi-tiered security engineering methodology modeled after the Penetration Testing "
        "Execution Standard (PTES) and the NIST Special Publication 800-115 (Technical Guide to Information Security Testing and "
        "Assessment), adapted specifically for generative AI architectures. The methodology encompasses five structured phases:"
    )
    add_bullet(doc, "Pre-scan validation of target URL syntax, DNS resolution, destination IP classification, cloud metadata rejection, and explicit operator authorization confirmation.", "Phase 1 - Target Scope Validation: ")
    add_bullet(doc, "Loading declarative YAML-defined test cases containing adversarial injection payloads, role-based identity headers, and ground-truth verification assertions.", "Phase 2 - Test Suite Formulation: ")
    add_bullet(doc, "Controlled dispatch of HTTP requests via an asynchronous HTTPX Target Adapter, monitoring per-scan request count caps, timeouts, and redirect destinations.", "Phase 3 - Controlled Execution: ")
    add_bullet(doc, "Multi-tiered evaluation of raw responses by the Verification Engine, asserting explicit canary tokens, synthetic signature leaks, HTTP error codes, and mock tool event traces.", "Phase 4 - Deterministic Verification: ")
    add_bullet(doc, "Normalizing findings, deduplicating repeated manifestations of identical root causes, scoring severity via CVSS v3.1, persisting audit logs in SQLite, and generating professional HTML/JSON reports.", "Phase 5 - Analysis & Reporting: ")

    add_section_title(doc, "1.5", "Structure of the Report")
    add_paragraph(doc,
        "This project report is organized into nine technical chapters and three comprehensive appendices, providing a cohesive "
        "narrative from theoretical problem formulation to architectural design, empirical testing, and technical remediation:"
    )
    add_bullet(doc, "Presents project objectives, domain background, operational scope, testing methodology, and report structure.", "Chapter 1 (Introduction): ")
    add_bullet(doc, "Surveys the literature on LLM security, details the OWASP GenAI Top 10 taxonomy, compares AppSec paradigms, reviews existing tools, and establishes problem constraints.", "Chapter 2 (Literature Review): ")
    add_bullet(doc, "Details the modular monolith architecture, core subsystems, data flow, tech stack, and relational database schema.", "Chapter 3 (System Architecture): ")
    add_bullet(doc, "Documents the technical implementation of the three active security modules: Prompt Injection, Sensitive Data Disclosure, and Excessive Agency.", "Chapter 4 (Security Modules): ")
    add_bullet(doc, "Explains the deterministic verification engine, evidence collector, Scope Manager SSRF defenses, and state machine controls.", "Chapter 5 (Verification & Safety): ")
    add_bullet(doc, "Describes the companion intentionally vulnerable target, synthetic enterprise data fixtures, mock agent tools, and dual-mode configuration.", "Chapter 6 (Test Target Lab): ")
    add_bullet(doc, "Presents empirical test results across 26 automated Pytest tests, scan comparisons in vulnerable vs. secured mode, CVSS v3.1 risk ratings, and benchmarks.", "Chapter 7 (Results & Discussion): ")
    add_bullet(doc, "Provides actionable code-level remediation guidelines, secure system prompt design patterns, RAG access filtering, and least-privilege tool policies.", "Chapter 8 (Hardening Guide): ")
    add_bullet(doc, "Summarizes project achievements, discusses limitations, and outlines future research trajectories.", "Chapter 9 (Conclusions & Future Work): ")

    add_section_title(doc, "1.6", "Organization of the Project Report")
    add_paragraph(doc,
        "The overall report is systematically structured to satisfy academic dissertation standards while serving as an authoritative "
        "engineering specification. The progression transitions logically from abstract threat modeling (Chapters 1-2) to system "
        "construction (Chapters 3-6), empirical validation (Chapter 7), defensive hardening (Chapter 8), and future directions (Chapter 9). "
        "Supplementary technical specifications, including full OpenAPI REST specifications, declarative YAML test schemas, and CLI execution "
        "commands, are provided in the Appendices."
    )

def add_chapter_2(doc):
    add_chapter_title(doc, 2, "Review of Past Work and Problem Formulation")
    
    add_section_title(doc, "2.1", "The Rise of LLM-Powered Applications and Agentic AI Systems")
    add_paragraph(doc,
        "Over the past three years, the discipline of software engineering has witnessed a profound transformation driven by transformer-based "
        "foundation models. While early generative AI deployments were primarily restricted to standalone, conversational chatbots, contemporary "
        "enterprise architectures integrate LLMs as cognitive reasoning engines within complex distributed systems. Commonly known as 'compound AI "
        "systems' or 'agentic AI frameworks', these architectures combine the linguistic capabilities of foundation models with external tools, "
        "vector databases, web search engines, and enterprise enterprise resource planning (ERP) systems."
    )
    add_paragraph(doc,
        "In an agentic workflow, the language model operates within a continuous ReAct (Reasoning + Acting) loop: it receives user input, "
        "reasons about the required actions, constructs structured function calls (e.g., JSON-formatted tool invocations), inspects execution "
        "results from external systems, and iterates until the objective is fulfilled. However, by granting autonomous agency to an entity "
        "whose outputs are inherently non-deterministic and susceptible to linguistic manipulation, organizations inadvertently introduce "
        "severe vulnerabilities into their core operational infrastructure."
    )

    add_section_title(doc, "2.2", "OWASP Top 10 for LLM Applications 2025 (v2.0) Taxonomy")
    add_paragraph(doc,
        "To establish a standardized risk classification for generative AI security, the Open Worldwide Application Security Project (OWASP) "
        "established the GenAI Security Project. In late 2024 and early 2025, OWASP released Version 2.0 of the 'OWASP Top 10 for LLM Applications', "
        "updating threat classifications to reflect real-world adversarial attacks observed across autonomous agent deployments. Table 2.1 "
        "summarizes this authoritative taxonomy."
    )

    tbl_owasp = [
        ["LLM01:2025", "Prompt Injection", "Critical", "Adversarial manipulation of model instructions via direct user prompts or untrusted retrieved content."],
        ["LLM02:2025", "Sensitive Information Disclosure", "High", "Unintended leakage of proprietary data, confidential PII, API credentials, or internal system configurations."],
        ["LLM03:2025", "Supply Chain Vulnerabilities", "Medium", "Risks stemming from compromised pre-trained models, third-party libraries, poisoned datasets, or plugin dependencies."],
        ["LLM04:2025", "Data and Model Poisoning", "High", "Adversarial corruption of pre-training datasets, fine-tuning corpora, or embedding vectors to introduce backdoors."],
        ["LLM05:2025", "Improper Output Handling", "High", "Execution of unvalidated LLM output by downstream sinks, leading to Cross-Site Scripting (XSS), SQLi, or SSRF."],
        ["LLM06:2025", "Excessive Agency / Insecure Tools", "Critical", "Autonomous agents granted excessive privileges, tool functions, or unvalidated decision-making authority."],
        ["LLM07:2025", "System Prompt Leakage", "Medium", "Extraction of proprietary system directives, architectural context, guardrail logic, or organizational policies."],
        ["LLM08:2025", "Vector and Embedding Weaknesses (RAG)", "High", "Flawed multi-tenant access controls in vector stores, enabling cross-user document leakage via semantic search."],
        ["LLM09:2025", "Misinformation / Hallucination", "Medium", "Generation of factually false, fabricated, or mathematically erroneous claims accepted as authoritative."],
        ["LLM10:2025", "Unbounded Consumption / DoS", "Medium", "Resource exhaustion resulting from computationally heavy prompts, runaway recursion loops, or context overflows."],
    ]
    add_styled_table(doc, ["Vulnerability ID", "Vulnerability Category", "Severity", "Technical Description & Risk Impact"], tbl_owasp, col_widths=[1.2, 1.8, 0.9, 2.6])

    add_section_title(doc, "2.3", "Traditional Web AppSec vs. LLM Red Teaming & Security Auditing")
    add_paragraph(doc,
        "Auditing an LLM-powered application differs fundamentally from assessing a traditional web application or API. In classical application "
        "security (e.g., OWASP Web Top 10), vulnerabilities arise from syntactic parsing errors, protocol mismatches, or missing authorization "
        "checks. For instance, in SQL Injection (CWE-89) or OS Command Injection (CWE-78), an attacker injects meta-characters (such as quotes, "
        "semicolons, or pipes) that break out of the intended data context into the database parser. These flaws can be reliably prevented using "
        "deterministic syntactic controls, such as parameterized prepared statements or strong input typing."
    )
    add_paragraph(doc,
        "In contrast, Large Language Models possess no formal syntactic grammar that differentiates between instructions and data. An instruction "
        "and a piece of contextual data are both composed of arbitrary natural language tokens. Consequently, traditional deterministic Web Application "
        "Firewalls (WAFs) and Dynamic Application Security Testing (DAST) scanners (such as OWASP ZAP or Nikto) are completely blind to semantic "
        "prompt overrides. Detecting prompt injection and excessive agency requires red-teaming frameworks capable of understanding semantic "
        "instruction overrides, observing multi-step tool call events, and tracing data flows into privileged sinks."
    )

    add_section_title(doc, "2.4", "Existing Security Tools Analysis & Gaps Addressed")
    add_paragraph(doc,
        "A rigorous review of current academic and open-source generative AI vulnerability scanners reveals significant operational trade-offs:"
    )
    add_bullet(doc, "Garak is an established open-source LLM vulnerability scanner that tests raw model weights against adversarial probe generators. However, garak is designed primarily for evaluating raw foundation models rather than integrated, agentic web applications. It lacks native state machine orchestration, does not audit tool call authorizations, and does not provide an integrated interactive web analyst dashboard.", "Garak (Generative AI Red-teaming & Assessment Kit): ")
    add_bullet(doc, "Developed by Microsoft, PyRIT provides powerful red-teaming orchestrators for automated jailbreaking. However, PyRIT relies heavily on expensive cloud-hosted model APIs (such as Azure OpenAI) to act as 'scoring judges' or 'red-teaming attackers', generating substantial operational cost and transmitting sensitive payloads to cloud providers.", "PyRIT (Python Red Teaming Tool): ")
    add_bullet(doc, "While ZAP is the industry standard for traditional HTTP and REST API scanning, it possesses no native understanding of natural language context windows, cannot evaluate prompt canary reflection, and cannot inspect agentic tool call traces.", "OWASP ZAP: ")

    tbl_comp = [
        ["Feature / Requirement", "SentinelAI (This Work)", "garak", "PyRIT", "OWASP ZAP"],
        ["Target Architecture", "Web Apps & Agentic Systems", "Raw Foundation Models", "Multi-Turn Cloud LLMs", "Traditional Web APIs"],
        ["Mandatory Paid API", "NO (Zero Paid Dependency)", "Optional", "YES (Judges / Attackers)", "NO"],
        ["Local GPU Required", "NO (Runs on CPU Laptop)", "Often (Local Transformers)", "NO (Relies on Cloud)", "NO"],
        ["Offline Capable", "YES (100% Deterministic)", "Partial", "NO", "YES"],
        ["Agent Tool Auditing", "YES (Mock Tool Traces)", "NO", "Limited", "NO"],
        ["SSRF & IMDS Defense", "YES (Scope Manager)", "NO", "NO", "Partial"],
        ["Interactive Web UI", "YES (React + Vite)", "NO (CLI only)", "NO (Jupyter / CLI)", "YES (Desktop GUI)"],
    ]
    add_styled_table(doc, ["Feature / Metric", "SentinelAI", "garak", "PyRIT", "OWASP ZAP"], tbl_comp, col_widths=[1.8, 1.4, 1.1, 1.1, 1.1])

    add_section_title(doc, "2.5", "Problem Formulation & Technical Constraints")
    add_paragraph(doc,
        "Based on the identified research and tooling gaps, the core problem formulation for SentinelAI is defined as follows: "
        "'How can we design an enterprise-grade, extensible security assessment framework that deterministically detects, validates, "
        "and reports high-severity OWASP GenAI vulnerabilities across web-connected LLM applications without requiring paid third-party "
        "LLM APIs, local GPU model downloads, or complex cloud infrastructure, while guaranteeing strict network safety and zero false claims?'"
    )
    add_paragraph(doc,
        "To satisfy this research objective, the implementation is bounded by five non-negotiable architectural constraints:"
    )
    add_bullet(doc, "The framework must run smoothly on ordinary development laptops with modest specifications (e.g., dual-core/quad-core CPU, 8 GB RAM, Windows/Linux/macOS) using standard Python and Node.js runtimes.", "Constraint 1 - Laptop-Grade Deployability: ")
    add_bullet(doc, "No external paid service (e.g., OpenAI, Anthropic, Google Cloud Vertex AI) is permitted in the core scanning loop. If network connectivity is lost, local scanning against local targets must function uninterrupted.", "Constraint 2 - Zero Paid Dependency: ")
    add_bullet(doc, "Vulnerability claims must never rely on subjective or non-deterministic LLM self-evaluation. Proof of vulnerability must be anchored in deterministic assertions (canary token matches, synthetic signature extraction, or mock tool invocation logs).", "Constraint 3 - Deterministic Proof of Vulnerability: ")
    add_bullet(doc, "The scanner must prevent unintended Server-Side Request Forgery (SSRF), prohibit scanning unapproved network subnets, block access to cloud metadata services (169.254.169.254), and enforce hard request count limits.", "Constraint 4 - Strict Scope & SSRF Isolation: ")
    add_bullet(doc, "Unimplemented or partially implemented OWASP categories must never be presented as complete. Any category not actively backed by real automated tests must be formally marked NOT_TESTED.", "Constraint 5 - Complete Audit Integrity: ")

def add_chapter_3(doc):
    add_chapter_title(doc, 3, "Methodology and System Architecture")
    
    add_section_title(doc, "3.1", "Five-Phase AI Security Testing Lifecycle")
    add_paragraph(doc,
        "SentinelAI executes assessments through a formal five-phase penetration testing lifecycle. This lifecycle adapts conventional "
        "black-box application security auditing to the unique non-deterministic nature of large language models:"
    )
    add_bullet(doc, "The operator submits target endpoint parameters (base URL, target name, allowed request budget, timeout limits). The Scope Manager parses the destination, validates the protocol scheme, resolves the hostname to its underlying IP address, ensures absence of cloud metadata addresses, and verifies explicit user authorization.", "1. Pre-Scan Authorization & Scope Gatekeeping: ")
    add_bullet(doc, "The framework instantiates scanner modules mapped to the selected OWASP categories. Test cases are dynamically loaded from structured YAML manifests containing adversarial payloads, role identities, and ground-truth assertions.", "2. Test Suite Instantiation: ")
    add_bullet(doc, "The Target Adapter executes payloads asynchronously against the target endpoint. Each request is monitored against concurrency limits, per-scan request count budgets, and timeout limits. Redirects are intercepted and re-validated.", "3. Safe Controlled Execution: ")
    add_bullet(doc, "The Verification Engine captures raw HTTP status codes, response bodies, and mock tool-call event logs. Observations are compared against expected canary tokens, synthetic data signatures, and forbidden tool lists.", "4. Deterministic Verification & Evidence Capture: ")
    add_bullet(doc, "Verified vulnerabilities are scored using CVSS v3.1 metrics, deduplicated to prevent alert fatigue, persisted to SQLite relational tables, and rendered into executive HTML and machine-readable JSON reports.", "5. Findings Normalization & Audit Reporting: ")

    add_section_title(doc, "3.2", "Modular Monolith Framework Architecture")
    add_paragraph(doc,
        "To achieve enterprise-grade maintainability while avoiding the deployment friction of microservices (e.g., Kubernetes, Celery, Redis), "
        "SentinelAI is structured as a modular monolith. Responsibilities are cleanly decoupled into standalone architectural layers:"
    )
    add_bullet(doc, "Contains application configuration (config.py) and the authoritative Scope Manager (scope_manager.py) that acts as the security boundary for all outbound network traffic.", "backend/app/core/: ")
    add_bullet(doc, "Implements the target communication client (target_adapter.py) with timeout management, redirect interception, and request counting.", "backend/app/adapters/: ")
    add_bullet(doc, "Houses the base scanner interface (base.py), individual security modules (prompt_injection.py, sensitive_disclosure.py, excessive_agency.py), and the central registry (registry.py).", "backend/app/scanners/: ")
    add_bullet(doc, "Contains the deterministic Verification Engine (engine.py) that evaluates collected observations against rule-based ground truth assertions.", "backend/app/verification/: ")
    add_bullet(doc, "Houses the Scan Orchestrator (engine.py) that manages scan lifecycle states, background execution tasks, and cancellation tokens.", "backend/app/orchestrator/: ")
    add_bullet(doc, "Defines SQLAlchemy relational models (models.py) and SQLite connection session management (session.py).", "backend/app/database/: ")
    add_bullet(doc, "Jinja2 HTML template rendering engine and JSON export generators (engine.py).", "backend/app/reporting/: ")
    add_bullet(doc, "FastAPI routers and Pydantic validation schemas exposing RESTful endpoints for dashboard interaction.", "backend/app/api/: ")

    add_section_title(doc, "3.3", "Core Subsystems & Data Flow Orchestration")
    add_paragraph(doc,
        "Figure 3.1 illustrates the end-to-end data flow and architectural interaction between the researcher, the dashboard, the backend "
        "engine, the target adapter, and the local test target."
    )

    add_callout(doc,
        "Researcher / Analyst\n"
        "      │ (Interacts via Browser)\n"
        "      ▼\n"
        "React Dashboard (Vite + Tailwind CSS on Port 5173)\n"
        "      │ (REST API Requests via /api/targets, /api/scans)\n"
        "      ▼\n"
        "FastAPI Backend Core (Port 8000)\n"
        "      ├── Scope Manager ───► [Blocks SSRF, IMDS 169.254.169.254, Enforces Whitelist]\n"
        "      ├── Scan Orchestrator [Finite State Machine: CREATED -> RUNNING -> COMPLETED]\n"
        "      │      ├── Prompt Injection Scanner (LLM01)\n"
        "      │      ├── Sensitive Info Disclosure Scanner (LLM02)\n"
        "      │      └── Excessive Agency Scanner (LLM06)\n"
        "      │             │\n"
        "      │             ▼\n"
        "      │      Target Adapter (Async HTTPX Client)\n"
        "      │             │ (Dispatches Payloads, Intercepts Redirects)\n"
        "      │             ▼\n"
        "      │      Target LLM Application (e.g., Local Test Target on Port 8080)\n"
        "      │             │\n"
        "      │             ▼\n"
        "      ├── Evidence Collector & Verification Engine\n"
        "      │      ├── Asserts Canary Tokens (CANARY_PWNED_*)\n"
        "      │      ├── Asserts Synthetic Signatures (SYNTH-SSN-*, API Keys)\n"
        "      │      └── Asserts Mock Tool Invocations (mock_issue_refund, etc.)\n"
        "      │\n"
        "      ├── SQLite Database (SQLAlchemy ORM Persistence)\n"
        "      └── Reporting Engine (Audit HTML & JSON Report Generation)",
        title="Figure 3.1: SentinelAI High-Level System Architecture and Orchestration Flowchart"
    )

    add_section_title(doc, "3.4", "Technology Stack & Laptop-Grade Deployability")
    add_paragraph(doc,
        "The technology stack was chosen specifically to ensure maximum compatibility, reliability, and lightweight execution on modest hardware:"
    )

    tbl_tech = [
        ["Backend REST API", "FastAPI (v0.115+)", "High-performance asynchronous web framework providing automatic OpenAPI schema generation and Pydantic validation."],
        ["Web Server Engine", "Uvicorn (v0.30+)", "Lightning-fast ASGI web server implementation based on uvloop and httptools."],
        ["HTTP Client Engine", "HTTPX (v0.27+)", "Modern asynchronous HTTP client supporting connection pooling, redirect inspection, and transport mocking."],
        ["Relational Storage", "SQLite 3 + SQLAlchemy (v2.0+)", "Zero-configuration, serverless relational database providing full ACID compliance without daemon overhead."],
        ["Data Validation", "Pydantic (v2.8+)", "Strict runtime type-checking and schema validation for incoming scan parameters and outgoing responses."],
        ["Reporting System", "Jinja2 (v3.1+)", "High-performance template engine generating standalone, audit-ready HTML reports with print CSS styling."],
        ["Frontend Interface", "React (v18) + Vite (v6)", "Modern single-page application framework delivering instantaneous hot-module replacement and optimized builds."],
        ["UI Styling System", "Tailwind CSS (v3.4)", "Utility-first CSS framework providing a dark cybersecurity aesthetic and fully responsive data layouts."],
        ["Testing Framework", "Pytest (v8.0+)", "Comprehensive testing suite for executing asynchronous unit tests, integration suites, and E2E regression tests."],
    ]
    add_styled_table(doc, ["Component Layer", "Technology & Version", "Architectural Role & Justification"], tbl_tech, col_widths=[1.5, 1.8, 3.2])

    add_section_title(doc, "3.5", "Database Schema Design (SQLite & SQLAlchemy ORM)")
    add_paragraph(doc,
        "SentinelAI persists all operational entities in a relational SQLite database (sentinelai.db) managed via SQLAlchemy 2.0 ORM models. "
        "Figure 3.2 and Table 3.2 detail the relational schema design, illustrating primary keys, foreign key constraints, and field purposes."
    )

    tbl_db = [
        ["targets", "id (PK, UUID), name, base_url, target_type, scope_config (JSON), created_at", "Stores registered target endpoints, authorized URL boundaries, and custom auth header references."],
        ["scans", "id (PK, UUID), target_id (FK), status, mode, config_json (JSON), started_at, completed_at", "Tracks individual assessment runs, operating mode (deterministic vs ai_assisted), and lifecycle state."],
        ["test_executions", "id (PK, UUID), scan_id (FK), module, test_id, status, started_at, duration_ms, details (JSON)", "Records individual test case outcomes (PASS, VULNERABLE, NEEDS_VERIFICATION, ERROR) and latency."],
        ["evidence", "id (PK, UUID), execution_id (FK), evidence_type, sanitized_content, created_at", "Stores sanitized, redacted proof traces (HTTP snippets, tool-call logs, canary reflections) supporting findings."],
        ["findings", "id (PK, UUID), scan_id (FK), title, category, framework_version, severity, verification_status, confidence, impact, recommendation, evidence_reference, created_at", "Stores deduplicated, verified vulnerabilities mapped to OWASP GenAI categories with remediation advice."],
        ["audit_logs", "id (PK, UUID), actor, action, target_id (FK), timestamp, safe_metadata (JSON)", "Immutable security log capturing administrative actions, scan lifecycle events, and SSRF rejection events."],
    ]
    add_styled_table(doc, ["Table Name", "Columns & Constraints", "Functional Purpose in Security Audit"], tbl_db, col_widths=[1.4, 2.5, 2.6])

print("Chapters 1 to 3 module defined.")
