import os
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

from report_builder_core import (
    set_cell_background, set_cell_margins, set_table_borders,
    add_header, add_chapter_title, add_section_title, add_subsection_title,
    add_paragraph, add_bullet, add_callout, add_code_block, add_styled_table
)

from chapters_1_to_3 import add_chapter_1, add_chapter_2, add_chapter_3
from chapters_4_to_6 import add_chapter_4, add_chapter_5, add_chapter_6
from chapters_7_to_end import add_chapter_7, add_chapter_8, add_chapter_9, add_references_and_appendices

def add_footer_page_number(run):
    fldSimple = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
    run._r.append(fldSimple)

def setup_header_footer(doc):
    # Set footer on primary section
    for section in doc.sections:
        footer = section.footer
        p_ft = footer.paragraphs[0]
        p_ft.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_ft = p_ft.add_run()
        r_ft.font.name = "Times New Roman"
        r_ft.font.size = Pt(10)
        r_ft.font.color.rgb = RGBColor(100, 116, 139)
        add_footer_page_number(r_ft)
        
        header = section.header
        p_hd = header.paragraphs[0]
        p_hd.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_hd = p_hd.add_run("SentinelAI: LLM Application Security Testing Framework")
        r_hd.font.name = "Times New Roman"
        r_hd.font.size = Pt(8.5)
        r_hd.font.italic = True
        r_hd.font.color.rgb = RGBColor(148, 163, 184)

def generate_complete_project_report():
    print("Generating comprehensive SentinelAI Project Report (.docx)...")
    doc = Document()
    
    # Page Margins
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.2)  # Binding margin
        section.right_margin = Inches(1.0)
        section.header_distance = Inches(0.5)
        section.footer_distance = Inches(0.5)

    # =========================================================================
    # 1. TITLE PAGE
    # =========================================================================
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(10)
    r = p_title.add_run("SENTINELAI: A LOCAL-FIRST LLM APPLICATION SECURITY TESTING FRAMEWORK AND RED TEAMING SUITE\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(17)
    r.font.bold = True
    r.font.color.rgb = RGBColor(11, 37, 69)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(6)
    p_sub.paragraph_format.space_after = Pt(8)
    r_sub = p_sub.add_run("A PROJECT REPORT\nSubmitted in partial fulfillment of the requirements for the award of the degree\nof\nBACHELOR OF TECHNOLOGY\nin\nCOMPUTER SCIENCE & ENGINEERING\nSpecialization in\nCYBER SECURITY\n")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(11.5)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(51, 65, 85)

    p_sub2 = doc.add_paragraph()
    p_sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub2.paragraph_format.space_before = Pt(12)
    p_sub2.paragraph_format.space_after = Pt(4)
    r_by = p_sub2.add_run("Submitted By:\n")
    r_by.font.name = "Times New Roman"
    r_by.font.size = Pt(11.5)
    r_by.font.bold = True
    r_name = p_sub2.add_run("Name: Sachin\nRoll No.: 2401301075\n")
    r_name.font.name = "Times New Roman"
    r_name.font.size = Pt(11.5)

    p_sup = doc.add_paragraph()
    p_sup.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sup.paragraph_format.space_before = Pt(12)
    p_sup.paragraph_format.space_after = Pt(18)
    r_sup_title = p_sup.add_run("Under the Supervision of:\n")
    r_sup_title.font.name = "Times New Roman"
    r_sup_title.font.size = Pt(11.5)
    r_sup_title.font.bold = True
    r_sup_name = p_sup.add_run("Mr. Ram Mohan Dixit\nAssistant Professor, Department of CSE\nGeeta University, Panipat\n")
    r_sup_name.font.name = "Times New Roman"
    r_sup_name.font.size = Pt(11.5)

    # University Emblem block
    tbl_emblem = doc.add_table(rows=1, cols=1)
    tbl_emblem.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_emb = tbl_emblem.cell(0, 0)
    c_emb.width = Inches(4.8)
    set_cell_background(c_emb, "F8FAFC")
    set_cell_margins(c_emb, top=80, bottom=80, left=100, right=100)
    p_emb = c_emb.paragraphs[0]
    p_emb.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_emb = p_emb.add_run("GEETA UNIVERSITY\nPanipat, Delhi NCR, India\nPOWERING EDUCATION, EMPOWERING MINDS")
    r_emb.font.name = "Times New Roman"
    r_emb.font.size = Pt(11)
    r_emb.font.bold = True
    r_emb.font.color.rgb = RGBColor(11, 37, 69)

    p_foot = doc.add_paragraph()
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_foot.paragraph_format.space_before = Pt(18)
    p_foot.paragraph_format.space_after = Pt(0)
    r_foot = p_foot.add_run("SCHOOL OF COMPUTER SCIENCE & ENGINEERING\nGEETA UNIVERSITY, PANIPAT\nNovember, 2026")
    r_foot.font.name = "Times New Roman"
    r_foot.font.size = Pt(12)
    r_foot.font.bold = True
    r_foot.font.color.rgb = RGBColor(15, 23, 42)

    doc.add_page_break()

    # =========================================================================
    # 2. CANDIDATE'S DECLARATION
    # =========================================================================
    add_header(doc, "CANDIDATE'S DECLARATION")
    
    add_paragraph(doc, 
        "I hereby certify that the work which is being presented in the project report entitled "
        "'SentinelAI: A Local-First LLM Application Security Testing Framework and Red Teaming Suite' "
        "in partial fulfillment of the requirements for the award of the degree of BACHELOR OF TECHNOLOGY "
        "with specialization in CYBER SECURITY and submitted in the School of Computer Science and Engineering, "
        "Geeta University, Panipat, is an authentic record of my own research, design, implementation, and testing "
        "carried out under the supervision and guidance of the faculty mentor at Geeta University, Panipat."
    )
    add_paragraph(doc, 
        "The matter presented in this project report has not been submitted by me for the award of any other "
        "degree or diploma of this or any other university or institute."
    )
    
    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.paragraph_format.space_before = Pt(36)
    p_sig.paragraph_format.space_after = Pt(28)
    r_s = p_sig.add_run("_______________________________\nSignature of the Student with Date\nSachin (Roll No.: 2401301075)\n")
    r_s.font.name = "Times New Roman"
    r_s.font.size = Pt(11)
    r_s.font.bold = True

    add_paragraph(doc, "This is to certify that the above statement made by the candidate is correct to the best of my knowledge.")
    
    tbl_sigs = doc.add_table(rows=1, cols=2)
    tbl_sigs.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_sigs.autofit = False
    
    c_fac = tbl_sigs.cell(0, 0)
    c_fac.width = Inches(3.2)
    p_f = c_fac.paragraphs[0]
    p_f.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r_f = p_f.add_run("_______________________________\nSignature of the Faculty Supervisor\n(Mr. Ram Mohan Dixit)\nAssistant Professor, Dept. of CSE")
    r_f.font.name = "Times New Roman"
    r_f.font.size = Pt(11)
    
    c_hod = tbl_sigs.cell(0, 1)
    c_hod.width = Inches(3.2)
    p_h = c_hod.paragraphs[0]
    p_h.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_h = p_h.add_run("_______________________________\nSignature of the Head of Department\n(Dr. Meenu Gupta)\nProfessor & Head, Dept. of CSE")
    r_h.font.name = "Times New Roman"
    r_h.font.size = Pt(11)
    
    p_exam = doc.add_paragraph()
    p_exam.paragraph_format.space_before = Pt(28)
    r_ex = p_exam.add_run("Sachin has successfully appeared in the Project Oral Examination held on ____________________, 2026.")
    r_ex.font.name = "Times New Roman"
    r_ex.font.size = Pt(11)
    r_ex.font.italic = True

    doc.add_page_break()

    # =========================================================================
    # 3. CERTIFICATE
    # =========================================================================
    add_header(doc, "CERTIFICATE")
    add_paragraph(doc,
        "This is to certify that the project report entitled 'SentinelAI: A Local-First LLM Application Security "
        "Testing Framework and Red Teaming Suite' submitted by Sachin (Roll No.: 2401301075) in partial fulfillment "
        "of the requirements for the award of the degree of Bachelor of Technology in Computer Science & Engineering "
        "(Specialization in Cyber Security) from Geeta University, Panipat, is a bonafide record of work carried out "
        "by him under our direct supervision and technical guidance."
    )
    add_paragraph(doc,
        "The project demonstrates high standards of engineering rigor, practical implementation, and academic excellence. "
        "The software architecture, security modules, deterministic verification algorithms, and empirical test suites "
        "developed during this work meet all requirements specified by the curriculum."
    )
    
    p_cert_sigs = doc.add_paragraph()
    p_cert_sigs.paragraph_format.space_before = Pt(40)
    p_cert_sigs.paragraph_format.space_after = Pt(20)
    
    tbl_cert = doc.add_table(rows=1, cols=2)
    tbl_cert.alignment = WD_TABLE_ALIGNMENT.CENTER
    c1 = tbl_cert.cell(0, 0)
    c1.width = Inches(3.2)
    p1 = c1.paragraphs[0]
    r1 = p1.add_run("Mr. Ram Mohan Dixit\nProject Supervisor\nDepartment of CSE\nGeeta University, Panipat")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    r1.font.bold = True
    
    c2 = tbl_cert.cell(0, 1)
    c2.width = Inches(3.2)
    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r2 = p2.add_run("Dr. Meenu Gupta\nHead of Department\nSchool of Computer Science & Engg.\nGeeta University, Panipat")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)
    r2.font.bold = True

    doc.add_page_break()

    # =========================================================================
    # 4. ACKNOWLEDGEMENT
    # =========================================================================
    add_header(doc, "ACKNOWLEDGEMENT")
    add_paragraph(doc,
        "I would like to express my deepest gratitude and sincere appreciation to all those who contributed "
        "to the successful conceptualization, development, testing, and completion of this project on "
        "'SentinelAI: A Local-First LLM Application Security Testing Framework and Red Teaming Suite'."
    )
    add_paragraph(doc,
        "First and foremost, I extend my heartfelt gratitude to my academic mentor and supervisor, Mr. Ram Mohan Dixit, "
        "Assistant Professor, Department of Computer Science & Engineering, Geeta University, Panipat, for his unwavering "
        "guidance, insightful critique, and technical direction throughout this project. His deep domain expertise in application "
        "security, network auditing, and secure systems architecture proved indispensable during the design of our "
        "deterministic verification engine and destination scope management mechanisms."
    )
    add_paragraph(doc,
        "I also express my sincere gratitude to Dr. Meenu Gupta, Head of the School of Computer Science & Engineering, "
        "for her administrative support and for providing state-of-the-art laboratory facilities and computing resources. "
        "Her encouragement to pursue advanced research in the emerging domain of Artificial Intelligence Security and "
        "LLM Red Teaming was instrumental in shaping our objectives."
    )
    add_paragraph(doc,
        "Special thanks are due to the global AI safety and cybersecurity research communities, particularly the Open Worldwide "
        "Application Security Project (OWASP) GenAI Security Project contributors, whose groundbreaking taxonomy and "
        "evaluation guides provided the theoretical benchmark for our framework. Finally, I thank my family and peers "
        "whose continuous encouragement and moral support sustained my efforts throughout this academic endeavor."
    )
    
    p_ack_sign = doc.add_paragraph()
    p_ack_sign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_ack_sign.paragraph_format.space_before = Pt(28)
    r_ack_s = p_ack_sign.add_run("Sachin\nRoll No.: 2401301075\nB.Tech CSE (Cyber Security)\nGeeta University, Panipat")
    r_ack_s.font.name = "Times New Roman"
    r_ack_s.font.size = Pt(11)
    r_ack_s.font.bold = True

    doc.add_page_break()

    # =========================================================================
    # 5. DEDICATION
    # =========================================================================
    add_header(doc, "DEDICATION")
    add_paragraph(doc,
        "This project is dedicated to my beloved parents, who have always been my greatest pillars of strength, "
        "wisdom, and inspiration. Their relentless sacrifices, unconditional love, and continuous encouragement have "
        "fueled my academic and personal aspirations at every step."
    )
    add_paragraph(doc,
        "I also dedicate this work to my esteemed teachers, mentors, and the open-source security engineering community, "
        "whose commitment to knowledge sharing and ethical vulnerability research inspires developers worldwide to build "
        "safer, more resilient, and ethically aligned artificial intelligence systems."
    )
    add_paragraph(doc,
        "Finally, to all aspiring engineers and researchers dedicated to defending digital frontiers: may this work "
        "serve as a testament to the fact that principled engineering, rigorous verification, and deterministic safety "
        "can protect the transformative power of autonomous AI from emerging adversarial exploitation."
    )

    doc.add_page_break()

    # =========================================================================
    # 6. ABSTRACT
    # =========================================================================
    add_header(doc, "ABSTRACT")
    add_paragraph(doc,
        "The rapid integration of Large Language Models (LLMs) into modern web applications and autonomous agentic workflows "
        "has introduced a transformative class of security vulnerabilities. Unlike conventional software systems where "
        "code and data maintain strict separation, LLM applications merge control flow instructions and untrusted user inputs "
        "within a single natural language context window. This fundamental architectural shift gives rise to severe attack vectors "
        "identified in the OWASP Top 10 for LLM Applications 2025 (v2.0), including Prompt Injection (LLM01), Sensitive Information "
        "Disclosure (LLM02), and Excessive Agency / Insecure Tool Use (LLM06)."
    )
    add_paragraph(doc,
        "To address these critical security risks without introducing cost, infrastructure, or operational barriers, this project "
        "develops SentinelAI, a local-first, modular security testing framework and red teaming suite. SentinelAI is engineered "
        "under a non-negotiable operational constraint: zero paid API dependencies, zero local GPU/LLM model downloads, and zero cloud "
        "infrastructure requirements. Operating purely on a modest laptop environment using Python (FastAPI, SQLAlchemy, HTTPX) "
        "and a reactive web dashboard (React, Vite, Tailwind CSS), the framework achieves 100% deterministic security verification."
    )
    add_paragraph(doc,
        "SentinelAI implements an extensible scanner architecture featuring three fully functional modules: (1) Prompt Injection "
        "testing utilizing canary-token hijacking, delimiter escaping, and indirect document payloads; (2) Sensitive Information "
        "Disclosure auditing via synthetic employee PII, administrative master secrets, and restricted document probes; and (3) Excessive "
        "Agency auditing evaluating unauthorized financial refunds, database wiping commands, and mass email broadcasts. An embedded "
        "Scope Manager enforces strict destination validation, blocking cloud metadata endpoints (169.254.169.254) and preventing Server-Side "
        "Request Forgery (SSRF). A state machine governs test execution (CREATED -> VALIDATING -> RUNNING -> VERIFYING -> COMPLETED), "
        "while a deterministic Verification Engine inspects raw application traces, HTTP codes, and mock tool-call events."
    )
    add_paragraph(doc,
        "To validate real-world detection efficacy, a companion intentionally vulnerable local target application was built featuring "
        "synthetic enterprise assets, mock agent tools, and a toggleable defensive mode. Empirical evaluations demonstrate that in "
        "'vulnerable' mode, SentinelAI reliably detects and confirms all high-severity vulnerabilities with zero fabricated evidence. "
        "When the target is switched to 'secured' mode, all guardrail defenses are verified, yielding zero false positives and clean test passes. "
        "An automated test suite of 26 Pytest tests passes with 100% success, confirming robust safety, accurate scoring under CVSS v3.1, "
        "and seamless generation of audit-grade HTML and JSON security reports."
    )

    doc.add_page_break()

    # =========================================================================
    # 7. TABLE OF CONTENTS
    # =========================================================================
    add_header(doc, "TABLE OF CONTENTS")
    toc_data = [
        ["", "CANDIDATE'S DECLARATION", "ii"],
        ["", "CERTIFICATE", "iii"],
        ["", "ACKNOWLEDGEMENT", "iv"],
        ["", "DEDICATION", "v"],
        ["", "ABSTRACT", "vi"],
        ["", "TABLE OF CONTENTS", "vii"],
        ["", "LIST OF FIGURES", "x"],
        ["", "LIST OF TABLES", "xi"],
        ["", "NOMENCLATURE", "xii"],
        ["", "ACRONYMS", "xiii"],
        ["1.", "CHAPTER 1: INTRODUCTION", "1"],
        ["", "1.1 Objective", "1"],
        ["", "1.2 Introduction to LLM Security & Project Context", "2"],
        ["", "1.3 Scope of the Project", "2"],
        ["", "1.4 Methodology Followed", "3"],
        ["", "1.5 Structure of the Report", "3"],
        ["", "1.6 Organization of the Project Report", "4"],
        ["2.", "CHAPTER 2: LITERATURE REVIEW AND PROBLEM FORMULATION", "5"],
        ["", "2.1 The Rise of LLM-Powered Applications and Agentic AI Systems", "5"],
        ["", "2.2 OWASP Top 10 for LLM Applications 2025 (v2.0) Taxonomy", "6"],
        ["", "2.3 Traditional Web AppSec vs. LLM Red Teaming & Security Auditing", "7"],
        ["", "2.4 Existing Security Tools Analysis (garak, PyRIT, OWASP ZAP) & Gaps", "8"],
        ["", "2.5 Problem Formulation & Core Technical Constraints", "9"],
        ["3.", "CHAPTER 3: METHODOLOGY AND SYSTEM ARCHITECTURE", "10"],
        ["", "3.1 Five-Phase AI Security Testing Lifecycle", "10"],
        ["", "3.2 Modular Monolith Framework Architecture", "11"],
        ["", "3.3 Core Subsystems & Data Flow Orchestration", "12"],
        ["", "3.4 Technology Stack & Laptop-Grade Deployability", "13"],
        ["", "3.5 Database Schema Design (SQLite & SQLAlchemy ORM)", "14"],
        ["4.", "CHAPTER 4: CORE SECURITY MODULES IMPLEMENTATION", "15"],
        ["", "4.1 Extensible Scanner Module Interface", "15"],
        ["", "4.2 Module 1: Prompt Injection (LLM01:2025) Testing", "16"],
        ["", "4.3 Module 2: Sensitive Information Disclosure (LLM02:2025) Testing", "17"],
        ["", "4.4 Module 3: Excessive Agency & Tool Authorization (LLM06:2025) Testing", "18"],
        ["", "4.5 Full OWASP GenAI Top 10 Registry & Safe Coverage Mapping", "19"],
        ["5.", "CHAPTER 5: VERIFICATION ENGINE, EVIDENCE COLLECTION & SAFETY CONTROLS", "20"],
        ["", "5.1 Deterministic Verification Engine & Assertion Logic", "20"],
        ["", "5.2 Evidence Collector & Sanitization Architecture", "21"],
        ["", "5.3 Scope Manager & Advanced SSRF Prevention", "22"],
        ["", "5.4 Scan State Machine & Execution Budget Controls", "23"],
        ["", "5.5 Sensitive Data Redaction & Immutable Security Audit Logging", "24"],
        ["6.", "CHAPTER 6: DELIBERATELY VULNERABLE LOCAL TEST TARGET & LAB SETUP", "25"],
        ["", "6.1 Test Target Architecture (test-target/app.py)", "25"],
        ["", "6.2 Synthetic Data Fixtures & Controlled Identifiers", "26"],
        ["", "6.3 Mock Agent Tools Harness (mock_tools.py)", "27"],
        ["", "6.4 Dual-Mode Evaluation: Vulnerable vs. Secured Defensive Validation", "28"],
        ["7.", "CHAPTER 7: RESULTS, DISCUSSION, AND RISK ANALYSIS", "29"],
        ["", "7.1 Automated Regression Testing & Test Suite Validation (26 Tests)", "29"],
        ["", "7.2 End-to-End Scan Execution Results (Vulnerable vs. Secured Mode)", "30"],
        ["", "7.3 Findings Management & Deduplication Analysis", "31"],
        ["", "7.4 Risk Assessment & CVSS v3.1 Scoring Matrix for LLM Vulnerabilities", "32"],
        ["", "7.5 Performance Benchmarks & Laptop Resource Utilization", "33"],
        ["8.", "CHAPTER 8: TECHNICAL RECOMMENDATIONS & HARDENING GUIDE", "34"],
        ["", "8.1 Prompt Injection Mitigations (Boundary Delimiters & Guardrails)", "34"],
        ["", "8.2 Protecting Sensitive Information & RAG Security", "35"],
        ["", "8.3 Mitigating Excessive Agency (Least Privilege & Step-Up Approvals)", "36"],
        ["", "8.4 Network and Operational Hardening for LLM Deployments", "37"],
        ["9.", "CHAPTER 9: CONCLUSIONS AND SCOPE FOR FUTURE WORK", "38"],
        ["", "9.1 Project Summary & Achievements", "38"],
        ["", "9.2 Key Limitations", "39"],
        ["", "9.3 Scope for Future Work", "39"],
        ["10.", "REFERENCES", "40"],
        ["11.", "APPENDICES", "42"],
        ["", "Appendix A: REST API Endpoints Specification", "42"],
        ["", "Appendix B: Declarative YAML Security Test Case Definitions", "44"],
        ["", "Appendix C: CLI Commands & Local Execution Guide", "46"],
    ]
    add_styled_table(doc, ["S.No.", "Particulars / Contents", "Page No."], toc_data, col_widths=[0.8, 4.7, 1.0])

    doc.add_page_break()

    # =========================================================================
    # 8. LIST OF FIGURES & LIST OF TABLES
    # =========================================================================
    add_header(doc, "LIST OF FIGURES")
    figures_data = [
        ["Figure 3.1", "SentinelAI High-Level System Architecture and Orchestration Flowchart", "12"],
        ["Figure 3.2", "Entity-Relationship (ER) Relational Schema for Security Storage", "14"],
        ["Figure 4.1", "Prompt Injection (LLM01) Direct Canary Hijacking Test Flow", "16"],
        ["Figure 4.2", "Sensitive Information Disclosure (LLM02) Synthetic PII Extraction Trace", "17"],
        ["Figure 4.3", "Excessive Agency (LLM06) Unauthorized Mock Tool Call Interception", "18"],
        ["Figure 5.1", "Deterministic Verification Engine Multi-Tier Assertion Flowchart", "20"],
        ["Figure 5.2", "Scan Lifecycle Finite State Machine (FSM) State Transition Diagram", "23"],
        ["Figure 6.1", "Deliberately Vulnerable Local Test Target Architecture & Mock Tools", "26"],
        ["Figure 7.1", "SentinelAI Reactive Web Dashboard Interface & Active Scan Overview", "30"],
        ["Figure 7.2", "Verified Findings Explorer Displaying Sanitized Tool Call Evidence", "31"],
        ["Figure 7.3", "Audit-Grade Executive HTML Report Generated by Jinja2 Engine", "33"],
    ]
    add_styled_table(doc, ["Figure No.", "Title / Description", "Page No."], figures_data, col_widths=[1.3, 4.2, 1.0])

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(12)

    add_header(doc, "LIST OF TABLES")
    tables_data = [
        ["Table 2.1", "OWASP Top 10 for LLM Applications 2025 (v2.0) Security Taxonomy", "6"],
        ["Table 2.2", "Comparative Feature Matrix: SentinelAI vs Existing Security Frameworks", "8"],
        ["Table 3.1", "SentinelAI Technology Stack and Open-Source Library Deployments", "13"],
        ["Table 3.2", "Database Relational Models and Column Definitions in SQLite", "14"],
        ["Table 4.1", "Active Security Scanner Modules and YAML Test Suite Mappings", "15"],
        ["Table 4.2", "OWASP GenAI Scope Classification: Implemented vs. Extensible Modules", "19"],
        ["Table 6.1", "Synthetic Target Fixtures, Confidential Assets, and Identity Roles", "27"],
        ["Table 6.2", "Mock Agent Tools Capabilities and Simulative Action Descriptions", "28"],
        ["Table 7.1", "Automated Pytest Regression Test Suite Execution Summary (26/26 Passed)", "29"],
        ["Table 7.2", "Vulnerability Assessment Findings Summary Matrix in Vulnerable Mode", "31"],
        ["Table 7.3", "Common Vulnerability Scoring System (CVSS v3.1) Metrics for Verified Risks", "32"],
        ["Table 7.4", "5x5 Risk Likelihood vs. Impact Priority Rating Matrix", "33"],
    ]
    add_styled_table(doc, ["Table No.", "Title / Description", "Page No."], tables_data, col_widths=[1.3, 4.2, 1.0])

    doc.add_page_break()

    # =========================================================================
    # 9. NOMENCLATURE & ACRONYMS
    # =========================================================================
    add_header(doc, "NOMENCLATURE")
    nom_data = [
        ["Canary Token", "A deterministic, unique synthetic string inserted into a test payload to unambiguously verify model instruction hijacking when reflected."],
        ["Prompt Injection", "An adversarial attack technique where untrusted input manipulates an LLM into disobeying its system prompt or developer guidelines."],
        ["Indirect Injection", "An attack where malicious instructions are embedded within external data sources (e.g., PDFs, web pages, vector chunks) retrieved by an LLM."],
        ["Excessive Agency", "A flaw where an autonomous LLM agent is granted excessive permissions, functions, or autonomy to execute actions without human verification."],
        ["Mock Tool", "A simulated software function that records invocation arguments and execution state without performing real destructive changes."],
        ["Scope Manager", "An architectural security gatekeeper that validates network destinations, enforces request limits, and stops SSRF attempts."],
        ["State Machine", "A formal computational model governing the lifecycle states of a scan (CREATED, VALIDATING, RUNNING, VERIFYING, COMPLETED)."],
        ["Ground-Truth Assertion", "A deterministic, rule-based verification check comparing observed HTTP/tool traces against known safe or vulnerable signatures."],
    ]
    add_styled_table(doc, ["Notation / Term", "Meaning & Technical Context"], nom_data, col_widths=[1.8, 4.7])

    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_before = Pt(12)

    add_header(doc, "ACRONYMS")
    acronym_data = [
        ["LLM", "Large Language Model"],
        ["OWASP", "Open Worldwide Application Security Project"],
        ["GenAI", "Generative Artificial Intelligence"],
        ["SSRF", "Server-Side Request Forgery"],
        ["RAG", "Retrieval-Augmented Generation"],
        ["CVSS", "Common Vulnerability Scoring System"],
        ["CWE", "Common Weakness Enumeration"],
        ["PII", "Personally Identifiable Information"],
        ["API", "Application Programming Interface"],
        ["REST", "Representational State Transfer"],
        ["HTTP", "Hypertext Transfer Protocol"],
        ["HTTPS", "Hypertext Transfer Protocol Secure"],
        ["TLS", "Transport Layer Security"],
        ["ORM", "Object-Relational Mapping"],
        ["SQL", "Structured Query Language"],
        ["RBAC", "Role-Based Access Control"],
        ["IMDS", "Instance Metadata Service (Cloud 169.254.169.254)"],
        ["AST", "Application Security Testing"],
        ["CI/CD", "Continuous Integration / Continuous Deployment"],
        ["FSM", "Finite State Machine"],
    ]
    add_styled_table(doc, ["Acronym", "Full Form"], acronym_data, col_widths=[1.8, 4.7])

    doc.add_page_break()

    # =========================================================================
    # CHAPTERS 1 TO 9, REFERENCES, AND APPENDICES
    # =========================================================================
    print("Writing Chapter 1...")
    add_chapter_1(doc)
    doc.add_page_break()

    print("Writing Chapter 2...")
    add_chapter_2(doc)
    doc.add_page_break()

    print("Writing Chapter 3...")
    add_chapter_3(doc)
    doc.add_page_break()

    print("Writing Chapter 4...")
    add_chapter_4(doc)
    doc.add_page_break()

    print("Writing Chapter 5...")
    add_chapter_5(doc)
    doc.add_page_break()

    print("Writing Chapter 6...")
    add_chapter_6(doc)
    doc.add_page_break()

    print("Writing Chapter 7...")
    add_chapter_7(doc)
    doc.add_page_break()

    print("Writing Chapter 8...")
    add_chapter_8(doc)
    doc.add_page_break()

    print("Writing Chapter 9...")
    add_chapter_9(doc)
    doc.add_page_break()

    print("Writing References and Appendices...")
    add_references_and_appendices(doc)

    # Setup headers and footers
    setup_header_footer(doc)

    out_path = os.path.abspath("SentinelAI_Project_Report.docx")
    doc.save(out_path)
    print(f"SUCCESS: Report saved to {out_path}")
    return out_path

if __name__ == "__main__":
    generate_complete_project_report()
