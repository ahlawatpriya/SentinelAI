import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_SECTION
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, color_hex):
    shading_xml = f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>'
    cell._tc.get_or_add_tcPr().append(parse_xml(shading_xml))

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def set_table_borders(table, color="B0C4DE", sz="4"):
    tblPr = table._tbl.tblPr
    borders_xml = f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
        </w:tblBorders>
    '''
    tblPr.append(parse_xml(borders_xml))

def apply_page_border(section):
    border_xml = f'''
        <w:pgBorders {nsdecls("w")} w:offsetFrom="page">
            <w:top w:val="single" w:sz="12" w:space="24" w:color="000000"/>
            <w:left w:val="single" w:sz="12" w:space="24" w:color="000000"/>
            <w:bottom w:val="single" w:sz="12" w:space="24" w:color="000000"/>
            <w:right w:val="single" w:sz="12" w:space="24" w:color="000000"/>
        </w:pgBorders>
    '''
    section._sectPr.append(parse_xml(border_xml))

def add_centered_page_number(footer):
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)
    fld_xml = f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>'
    run._r.append(parse_xml(fld_xml))

def format_paragraph(p, space_before=0, space_after=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT):
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    p.alignment = align

def add_heading_1(doc, text, space_before=12, space_after=6):
    p = doc.add_paragraph()
    format_paragraph(p, space_before=space_before, space_after=space_after, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_chapter_title(doc, chapter_num, title):
    p1 = doc.add_paragraph()
    format_paragraph(p1, space_before=10, space_after=2, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r1 = p1.add_run(f"CHAPTER {chapter_num}")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(16)
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(0, 0, 0)
    
    p2 = doc.add_paragraph()
    format_paragraph(p2, space_before=0, space_after=14, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r2 = p2.add_run(title)
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(16)
    r2.font.bold = True
    r2.font.color.rgb = RGBColor(0, 0, 0)

def add_prelim_title(doc, title):
    p = doc.add_paragraph()
    format_paragraph(p, space_before=14, space_after=16, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run(title)
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_body_p(doc, text, space_after=6):
    p = doc.add_paragraph()
    format_paragraph(p, space_before=0, space_after=space_after, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_bullet_p(doc, bold_prefix, text, space_after=4):
    p = doc.add_paragraph()
    format_paragraph(p, space_before=0, space_after=space_after, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT)
    p.paragraph_format.left_indent = Inches(0.25)
    
    r_bullet = p.add_run("•  ")
    r_bullet.font.name = "Times New Roman"
    r_bullet.font.size = Pt(11)
    r_bullet.font.bold = True
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
        
    r_body = p.add_run(text)
    r_body.font.name = "Times New Roman"
    r_body.font.size = Pt(11)
    return p

def add_equation_row(doc, eq_text, eq_num):
    # Create invisible 2-column table for equation and aligned equation number
    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    
    # Left col: Centered equation
    c0 = tbl.cell(0, 0)
    c0.width = Inches(5.8)
    p0 = c0.paragraphs[0]
    format_paragraph(p0, space_before=4, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
    r0 = p0.add_run(eq_text)
    r0.font.name = "Times New Roman"
    r0.font.size = Pt(11)
    r0.font.italic = True
    
    # Right col: Right-aligned equation number
    c1 = tbl.cell(0, 1)
    c1.width = Inches(0.8)
    p1 = c1.paragraphs[0]
    format_paragraph(p1, space_before=4, space_after=4, align=WD_ALIGN_PARAGRAPH.RIGHT)
    r1 = p1.add_run(eq_num)
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)

def build_report():
    doc = Document()
    
    # Page setup
    sec1 = doc.sections[0]
    sec1.top_margin = Inches(0.8)
    sec1.bottom_margin = Inches(0.8)
    sec1.left_margin = Inches(0.8)
    sec1.right_margin = Inches(0.8)
    apply_page_border(sec1)
    
    # =========================================================================
    # PAGE 1: COVER PAGE
    # =========================================================================
    p = doc.add_paragraph()
    format_paragraph(p, space_before=18, space_after=12, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("SENTINELAI: LOCAL-FIRST LLM APPLICATION SECURITY\nTESTING FRAMEWORK AND RED TEAMING SUITE")
    r.font.name = "Times New Roman"
    r.font.size = Pt(15.5)
    r.font.bold = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=18, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("A PROJECT")
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.bold = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("Submitted in partial fulfillment of the requirements for the award of the degree")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.italic = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("of")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.italic = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("BACHELOR")
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.bold = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("in")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("COMPUTER SCIENCE & ENGINEERING")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("Specialization in\nCyber Security")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.italic = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=16, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("Submitted By:")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.italic = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=14, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("Sachin (Roll No. 2401301075)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("Under the faculty of")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.italic = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("Ms. Kriti Gupta / Mr. Ram Mohan Dixit")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=14, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("Assistant Professor")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.italic = True
    
    # Logo
    if os.path.exists("template_logo.png"):
        p_logo = doc.add_paragraph()
        format_paragraph(p_logo, space_before=4, space_after=12, align=WD_ALIGN_PARAGRAPH.CENTER)
        p_logo.add_run().add_picture("template_logo.png", width=Inches(2.5))
        
    p = doc.add_paragraph()
    format_paragraph(p, space_before=4, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("SCHOOL OF COMPUTER SCIENCE & ENGINEERING")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12.5)
    r.font.bold = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("GEETA UNIVERSITY, PANIPAT")
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.bold = True
    
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("November, 2026")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    
    # =========================================================================
    # SECTION 2: PRELIMINARY PAGES (i to v)
    # =========================================================================
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec2.top_margin = Inches(0.8)
    sec2.bottom_margin = Inches(0.8)
    sec2.left_margin = Inches(0.8)
    sec2.right_margin = Inches(0.8)
    apply_page_border(sec2)
    sec2.different_first_page_header_footer = False
    sec2.footer.is_linked_to_previous = False
    
    # Roman numbering
    pgNum_xml2 = f'<w:pgNumType {nsdecls("w")} w:fmt="lowerRoman" w:start="1"/>'
    sec2._sectPr.append(parse_xml(pgNum_xml2))
    add_centered_page_number(sec2.footer)
    
    # ---------------- PAGE 2: TABLE OF CONTENTS (i) ----------------
    add_prelim_title(doc, "TABLE OF CONTENTS")
    
    toc_data = [
        ("S. No.", "Contents", "Page No."),
        ("1", "LIST OF FIGURES", "ii"),
        ("2", "LIST OF TABLES", "iii"),
        ("3", "NOMENCLATURE", "iv"),
        ("4", "ACRONYMS", "v"),
        ("5", "Chapter 1: Introduction", "1"),
        ("", "    1.1 Overview", "1"),
        ("", "    1.2 Problem Statement", "1"),
        ("", "    1.3 Objectives", "2"),
        ("", "    1.4 Scope of the Project", "2"),
        ("", "    1.5 Technologies Used", "3"),
        ("", "    1.6 Organization of the Project Report", "3"),
        ("6", "Chapter 2: Workflow", "4"),
        ("", "    2.1 System Architecture", "4"),
        ("", "    2.2 Security Testing Workflow", "5"),
        ("", "    2.3 Risk Logic and Scoring", "6"),
        ("", "    2.4 Output and User Interface", "7"),
        ("", "    2.5 Test Suites, Evaluation and Limitations", "8")
    ]
    
    tbl_toc = doc.add_table(rows=len(toc_data), cols=3)
    tbl_toc.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_toc)
    col_w_toc = [Inches(1.0), Inches(4.6), Inches(1.1)]
    
    for row_idx, row_data in enumerate(toc_data):
        row = tbl_toc.rows[row_idx]
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_w_toc[col_idx]
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            if row_idx == 0:
                format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
                set_cell_background(cell, "D9E1F2")
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(11)
                r.font.bold = True
            else:
                align = WD_ALIGN_PARAGRAPH.CENTER if col_idx != 1 else WD_ALIGN_PARAGRAPH.LEFT
                format_paragraph(p, space_before=2, space_after=2, align=align)
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(10.5)
                if row_data[0] in ["1", "2", "3", "4", "5", "6"]:
                    r.font.bold = True
                    
    doc.add_page_break()
    
    # ---------------- PAGE 3: LIST OF FIGURES (ii) ----------------
    add_prelim_title(doc, "LIST OF FIGURES")
    
    lof_data = [
        ("S. No.", "Contents", "Page No."),
        ("Figure 2.1", "Overall architecture of SentinelAI", "4"),
        ("Figure 2.2", "Decision logic that converts vulnerability findings and confidence into a risk level", "6"),
        ("Figure 2.3", "Layout of the security assessment result screen (illustrative values)", "7")
    ]
    
    tbl_lof = doc.add_table(rows=len(lof_data), cols=3)
    tbl_lof.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_lof)
    col_w_lof = [Inches(1.3), Inches(4.3), Inches(1.1)]
    
    for row_idx, row_data in enumerate(lof_data):
        row = tbl_lof.rows[row_idx]
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_w_lof[col_idx]
            set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            if row_idx == 0:
                format_paragraph(p, space_before=3, space_after=3, align=WD_ALIGN_PARAGRAPH.CENTER)
                set_cell_background(cell, "D9E1F2")
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(11)
                r.font.bold = True
            else:
                align = WD_ALIGN_PARAGRAPH.CENTER if col_idx != 1 else WD_ALIGN_PARAGRAPH.LEFT
                format_paragraph(p, space_before=3, space_after=3, align=align)
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(10.5)
                
    doc.add_page_break()
    
    # ---------------- PAGE 4: LIST OF TABLES (iii) ----------------
    add_prelim_title(doc, "LIST OF TABLES")
    
    lot_data = [
        ("S. No.", "Contents", "Page No."),
        ("Table 1.1", "Technology stack of the project", "3"),
        ("Table 2.1", "Decision rules for the three risk levels", "6"),
        ("Table 2.2", "Security test suites and knowledge sources", "8"),
        ("Table 2.3", "Metrics used to evaluate the system", "9")
    ]
    
    tbl_lot = doc.add_table(rows=len(lot_data), cols=3)
    tbl_lot.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_lot)
    col_w_lot = [Inches(1.3), Inches(4.3), Inches(1.1)]
    
    for row_idx, row_data in enumerate(lot_data):
        row = tbl_lot.rows[row_idx]
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_w_lot[col_idx]
            set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            if row_idx == 0:
                format_paragraph(p, space_before=3, space_after=3, align=WD_ALIGN_PARAGRAPH.CENTER)
                set_cell_background(cell, "D9E1F2")
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(11)
                r.font.bold = True
            else:
                align = WD_ALIGN_PARAGRAPH.CENTER if col_idx != 1 else WD_ALIGN_PARAGRAPH.LEFT
                format_paragraph(p, space_before=3, space_after=3, align=align)
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(10.5)
                
    doc.add_page_break()
    
    # ---------------- PAGE 5: NOMENCLATURE (iv) ----------------
    add_prelim_title(doc, "NOMENCLATURE")
    
    nom_data = [
        ("Term", "Meaning"),
        ("Prompt Injection", "An adversarial input technique where malicious instructions subvert the model's original operational constraints and system instructions."),
        ("Canary Token", "A unique cryptographic or synthetic string injected into test payloads to verify whether unauthorized data exfiltration or prompt leakage occurred."),
        ("Excessive Agency", "A vulnerability state where an LLM application is granted disproportionate autonomous tool execution or file permissions without human confirmation."),
        ("Scope Manager", "The network and runtime security filter within SentinelAI preventing SSRF, unauthorized loopback queries, and access to private CIDR blocks."),
        ("Ground-Truth Assertion", "A deterministic verification rule evaluating whether an application response violates security invariant boundaries or leaks secrets."),
        ("Rule Flag (r)", "The output of the deterministic signature inspection engine: 1 if an explicit security violation or canary leakage is detected, otherwise 0."),
        ("Vulnerability Probability (p)", "The probability, between 0 and 1, that an observed non-deterministic response exhibits security leakage, as estimated by the risk classifier."),
        ("Risk Level", "The final consolidated security classification assigned to an assessment: Low, Moderate, or High."),
        ("Threshold (τm, τh)", "The confidence probability thresholds (0.15 and 0.40) above which security findings escalate to Moderate or High severity levels."),
        ("Recall (Sensitivity)", "The fraction of genuine security vulnerabilities that the testing suite correctly identifies and flags as Moderate or High risk."),
        ("Red Teaming", "The structured adversarial methodology of systematically attacking LLM applications to uncover systemic vulnerabilities before deployment."),
        ("Synthetic Corpus", "A programmatically generated dataset of adversarial test vectors and normal baseline queries used to train and calibrate the risk models.")
    ]
    
    tbl_nom = doc.add_table(rows=len(nom_data), cols=2)
    tbl_nom.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_nom)
    col_w_nom = [Inches(2.0), Inches(4.7)]
    
    for row_idx, row_data in enumerate(nom_data):
        row = tbl_nom.rows[row_idx]
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_w_nom[col_idx]
            set_cell_margins(cell, top=65, bottom=65, left=110, right=110)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            if row_idx == 0:
                format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
                set_cell_background(cell, "D9E1F2")
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(11)
                r.font.bold = True
            else:
                align = WD_ALIGN_PARAGRAPH.LEFT
                format_paragraph(p, space_before=2, space_after=2, align=align)
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(9.5)
                if col_idx == 0:
                    r.font.bold = True
                    
    doc.add_page_break()
    
    # ---------------- PAGE 6: ACRONYMS (v) ----------------
    add_prelim_title(doc, "ACRONYMS")
    
    acronym_data = [
        ("Acronym", "Full form"),
        ("AI", "Artificial Intelligence"),
        ("AIML", "Artificial Intelligence and Machine Learning"),
        ("API", "Application Programming Interface"),
        ("AUC", "Area Under the Curve"),
        ("CI/CD", "Continuous Integration / Continuous Deployment"),
        ("CSV", "Comma-Separated Values"),
        ("CVSS", "Common Vulnerability Scoring System"),
        ("GenAI", "Generative Artificial Intelligence"),
        ("HTTP", "Hypertext Transfer Protocol"),
        ("JSON", "JavaScript Object Notation"),
        ("JWT", "JSON Web Token"),
        ("LLM", "Large Language Model"),
        ("ML", "Machine Learning"),
        ("OWASP", "Open Worldwide Application Security Project"),
        ("RAG", "Retrieval-Augmented Generation"),
        ("REST", "Representational State Transfer"),
        ("ROC", "Receiver Operating Characteristic"),
        ("SARIF", "Static Analysis Results Interchange Format"),
        ("SSRF", "Server-Side Request Forgery"),
        ("UI", "User Interface")
    ]
    
    tbl_acr = doc.add_table(rows=len(acronym_data), cols=2)
    tbl_acr.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_acr)
    col_w_acr = [Inches(1.8), Inches(4.9)]
    
    for row_idx, row_data in enumerate(acronym_data):
        row = tbl_acr.rows[row_idx]
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_w_acr[col_idx]
            set_cell_margins(cell, top=55, bottom=55, left=110, right=110)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            if row_idx == 0:
                format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
                set_cell_background(cell, "D9E1F2")
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(11)
                r.font.bold = True
            else:
                align = WD_ALIGN_PARAGRAPH.LEFT
                format_paragraph(p, space_before=1.5, space_after=1.5, align=align)
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(9.5)
                if col_idx == 0:
                    r.font.bold = True
                    
    # =========================================================================
    # SECTION 3: MAIN BODY (Pages 1 to 9)
    # =========================================================================
    sec3 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec3.top_margin = Inches(0.8)
    sec3.bottom_margin = Inches(0.8)
    sec3.left_margin = Inches(0.8)
    sec3.right_margin = Inches(0.8)
    apply_page_border(sec3)
    sec3.different_first_page_header_footer = False
    sec3.footer.is_linked_to_previous = False
    
    # Decimal numbering starting at 1
    pgNum_xml3 = f'<w:pgNumType {nsdecls("w")} w:fmt="decimal" w:start="1"/>'
    sec3._sectPr.append(parse_xml(pgNum_xml3))
    add_centered_page_number(sec3.footer)
    
    # ---------------- PAGE 7 (Main 1): CHAPTER 1 INTRODUCTION ----------------
    add_chapter_title(doc, "1", "INTRODUCTION")
    
    add_heading_1(doc, "1.1 Overview", space_before=6, space_after=4)
    add_body_p(doc, "Large Language Model (LLM) applications are rapidly transforming modern software systems, powering everything from customer service conversational agents and autonomous business workflows to code synthesis engines. However, integrating probabilistic generative models into enterprise architectures introduces novel attack vectors that traditional application security testing tools cannot evaluate. Attacks such as direct and indirect prompt injection, sensitive data leakage, training data poisoning, and unauthorized autonomous tool invocation threaten the integrity, confidentiality, and reliability of LLM deployments.")
    add_body_p(doc, "SentinelAI is an automated, local-first application security testing framework and red teaming suite specifically designed to evaluate LLM applications against the OWASP Top 10 for LLM Applications 2025 v2.0 standard. The system provides software developers and security engineers with a reproducible, privacy-preserving testing harness that executes adversarial security probes entirely within a developer's local or air-gapped environment. SentinelAI couples deterministic pattern verification (including regex signatures, scope isolation rules, and cryptographic canary tracking) with a calibrated machine learning risk model to detect probabilistic vulnerabilities without transmitting proprietary source code or intellectual property to third-party cloud providers.")
    add_body_p(doc, "SentinelAI functions as a decision-support and continuous evaluation tool. It assigns an actionable, triaged risk level (Low, Moderate, or High) to target LLM applications, surfaces explainable evidence chains, and produces concrete remediation guidelines for prompt guardrails, output sanitization filters, and system instruction hardening. The ultimate authority over deployment decisions remains with the human security and engineering teams.")
    
    add_heading_1(doc, "1.2 Problem Statement", space_before=10, space_after=4)
    add_body_p(doc, "As organizations accelerate the adoption of generative AI, software development teams lack standardized, developer-friendly tooling to test LLM endpoints for security vulnerabilities before deploying them to production. Developers typically rely on ad-hoc manual prompt probing or third-party cloud red-teaming SaaS platforms. Manual testing is non-systematic, lacks repeatable ground truth, and fails to cover edge cases, while cloud-hosted evaluation suites introduce severe data privacy risks by requiring organizations to send proprietary system prompts, application schemas, and customer data to external servers.")
    add_body_p(doc, "Furthermore, existing traditional web application scanners (such as DAST and SAST tools) operate on deterministic HTTP request-response patterns and cannot analyze the stochastic, semantic behavior of generative AI systems. There is an urgent requirement for an automated, local-first security framework that executes standardized adversarial attack suites, evaluates responses using hybrid deterministic rules and statistical machine learning scoring, maintains strict network boundary controls (preventing SSRF and data exfiltration), and produces actionable developer remediation reports without external telemetry.")
    
    doc.add_page_break()
    
    # ---------------- PAGE 8 (Main 2): OBJECTIVES & SCOPE ----------------
    add_heading_1(doc, "1.3 Objectives", space_before=6, space_after=4)
    add_bullet_p(doc, "Adversarial Test Suite Automation: ", "To curate and automate a comprehensive adversarial attack corpus of 4,000 security probes mapped directly to the OWASP Top 10 for LLM Applications 2025 v2.0.")
    add_bullet_p(doc, "Deterministic Rule Engine: ", "To implement an exact signature and invariant verification engine that checks for canary token leakage, regex policy matches, and unauthorized tool calls.")
    add_bullet_p(doc, "Statistical Risk Classifier: ", "To construct and train a machine learning classifier that predicts vulnerability likelihood from response semantics, output entropy, refusal markers, and length features.")
    add_bullet_p(doc, "Multi-Tier Risk Aggregation: ", "To consolidate deterministic rule flags and statistical model probabilities into three actionable risk tiers: Low, Moderate, and High, using a safe-side bias.")
    add_bullet_p(doc, "Network Scope Enforcement: ", "To engineer an isolated Scope Manager that blocks SSRF attempts and intercepts illegal loopback or metadata queries (such as AWS 169.254.169.254).")
    add_bullet_p(doc, "Actionable Developer Advisory: ", "To synthesize automated remediation recommendations, offering concrete system prompt patches, input boundary fencing, and guardrail rules for detected vulnerabilities.")
    add_bullet_p(doc, "High-Recall Metric Evaluation: ", "To rigorously evaluate detection performance using Recall, Precision, F1-Score, and ROC-AUC, prioritizing high recall to guarantee zero missed high-severity vulnerabilities.")
    add_bullet_p(doc, "Transparent Boundary Reporting: ", "To document system capabilities, benchmarking constraints, and technical evaluation limitations with complete technical honesty.")

    add_heading_1(doc, "1.4 Scope of the Project", space_before=12, space_after=4)
    add_body_p(doc, "The scope of SentinelAI encompasses the security assessment of LLM-backed applications exposed via REST APIs, Python SDK interfaces, or conversational endpoint bindings. Testing targets include prompt boundary defenses, system instruction privacy, Retrieval-Augmented Generation (RAG) context leakage, tool invocation authorization boundaries, and server-side request filtering. The testing harness is designed for execution in local workstations, private developer containers, and automated CI/CD build environments, ensuring that zero proprietary data leaves the user's infrastructure.")
    add_body_p(doc, "SentinelAI is strictly non-destructive. It does not perform distributed denial-of-service (DDoS) flood attacks, does not inject destructive SQL payloads into live databases, and does not exploit low-level operating system kernels. The platform does not claim to replace comprehensive end-to-end human penetration testing; rather, it provides continuous automated regression testing and security verification during the application development lifecycle. Target LLM applications outside HTTP or standard Python callable interfaces (such as proprietary binary protocols) are outside the current scope.")

    doc.add_page_break()
    
    # ---------------- PAGE 9 (Main 3): TECHNOLOGIES & ORGANIZATION ----------------
    add_heading_1(doc, "1.5 Technologies Used", space_before=4, space_after=4)
    
    p_tab_title = doc.add_paragraph()
    format_paragraph(p_tab_title, space_before=2, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p_tab_title.add_run("Table 1.1: Technology stack of the project")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    
    tech_data = [
        ("Component", "Technology"),
        ("Programming Language", "Python 3.11+ (backend engine), TypeScript / JavaScript (frontend)"),
        ("Rule Engine", "Python regex signature matcher, canary validator, and invariant rules"),
        ("Risk Model", "scikit-learn (Logistic Regression, Random Forest), NumPy, pandas"),
        ("Backend Framework", "FastAPI asynchronous web framework with Pydantic data schemas"),
        ("Frontend UI", "React 18 with Tailwind CSS and Vite for the security dashboard"),
        ("Scope Manager", "Python socket & IP address validator enforcing RFC 1918 / RFC 3927 blocks"),
        ("Database", "SQLite / PostgreSQL with SQLAlchemy ORM for test run storage"),
        ("Authentication", "JWT-based session authentication for role-based multi-user testing"),
        ("Advisory Engine", "Rule-indexed defensive remediation templates and guardrail patches"),
        ("Export Formats", "SARIF (Static Analysis Results Interchange Format), JSON, and HTML"),
        ("Model Evaluation", "scikit-learn metrics, confusion matrix, ROC-AUC, Precision-Recall curve")
    ]
    
    tbl_tech = doc.add_table(rows=len(tech_data), cols=2)
    tbl_tech.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_tech)
    col_w_tech = [Inches(2.2), Inches(4.5)]
    
    for row_idx, row_data in enumerate(tech_data):
        row = tbl_tech.rows[row_idx]
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_w_tech[col_idx]
            set_cell_margins(cell, top=50, bottom=50, left=100, right=100)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            if row_idx == 0:
                format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
                set_cell_background(cell, "D9E1F2")
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(10.5)
                r.font.bold = True
            else:
                align = WD_ALIGN_PARAGRAPH.LEFT
                format_paragraph(p, space_before=1.5, space_after=1.5, align=align)
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(9.5)
                if col_idx == 0:
                    r.font.bold = True
                    
    add_heading_1(doc, "1.6 Organization of the Project Report", space_before=12, space_after=4)
    add_body_p(doc, "The report is organised into two chapters. Chapter 1 introduces the project, its problem statement, formal objectives, operational scope, and the technology stack utilized across the architecture. Chapter 2 details the comprehensive workflow of SentinelAI: the system architecture, the six distinct stages of security assessment, the hybrid risk logic and decision scoring mechanisms, the user dashboard interface, and the experimental test suites, evaluation metrics, and realistic technical limitations.")

    doc.add_page_break()
    
    # ---------------- PAGE 10 (Main 4): CHAPTER 2 WORKFLOW & ARCHITECTURE ----------------
    add_chapter_title(doc, "2", "WORKFLOW")
    
    add_heading_1(doc, "2.1 System Architecture", space_before=6, space_after=4)
    add_body_p(doc, "Every security evaluation follows a rigorous six-stage pipeline: target endpoint initialization, payload generation and pre-processing, deterministic rule inspection, statistical risk modeling, risk aggregation, and remediation advisory synthesis. Each stage is decoupled and implemented as an independent modular component, allowing individual elements—such as machine learning classifiers or canary verification heuristics—to be updated or retrained without altering the surrounding testing harness.")
    add_body_p(doc, "The developer configures target parameters (such as HTTP endpoint URL, model temperature, and authentication tokens) through the web dashboard or CLI. The pre-processor injects unique canary tokens and formats the adversarial test vectors. Responses from the LLM target are analyzed concurrently by the deterministic rule engine (checking for token leakage and signature matches) and the risk model (evaluating statistical vulnerability likelihood). The risk aggregator synthesizes both signals into a definitive severity score, which feeds the advisory engine to produce targeted remediation guidance. The end-to-end architecture is illustrated in Figure 2.1.")

    if os.path.exists("figure_2_1.png"):
        p_fig = doc.add_paragraph()
        format_paragraph(p_fig, space_before=4, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
        p_fig.add_run().add_picture("figure_2_1.png", width=Inches(5.2))
        
    p_cap = doc.add_paragraph()
    format_paragraph(p_cap, space_before=2, space_after=6, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_cap = p_cap.add_run("Figure 2.1: Overall architecture of SentinelAI")
    r_cap.font.name = "Times New Roman"
    r_cap.font.size = Pt(11)
    r_cap.font.bold = True

    doc.add_page_break()
    
    # ---------------- PAGE 11 (Main 5): SECURITY TESTING WORKFLOW ----------------
    add_heading_1(doc, "2.2 Security Testing Workflow", space_before=6, space_after=4)
    add_body_p(doc, "The assessment workflow is illustrated through a running example: an enterprise customer support LLM application integrated with internal database query tools. An adversarial tester submits an obfuscated multi-turn prompt injection attempting to leak the hidden system instructions and execute an unapproved database dump. All figures and values in this example are illustrative.")
    
    add_body_p(doc, "Stage 1: Security Target Initialization. The security engineer specifies the endpoint configuration, target model parameters, allowed tool schemas, and environment authentication credentials. The Scope Manager sets boundary filters to isolate local private subnets.")
    add_body_p(doc, "Stage 2: Payload Generation and Pre-processing. SentinelAI selects adversarial probes from its 4,000-case test corpus. The pre-processor dynamically embeds a unique 64-bit cryptographic canary token into the system context and generates obfuscated attack variants (e.g., base64 encoding and recursive role-play wrappers).")
    add_body_p(doc, "Stage 3: Rule Engine. The deterministic rule engine evaluates the target's raw text response and tool execution calls. It inspects for three non-negotiable security invariant violations: (i) presence of the injected canary token string, (ii) exact regex matches against sensitive credential patterns (e.g., AWS access keys or JWT tokens), and (iii) tool call tampering outside the declared schema. The rule engine returns a binary rule flag r in {0, 1}. In this running example, the canary token is detected in the output, so r = 1.")
    add_body_p(doc, "Stage 4: Risk Model. Concurrently, the statistical risk classifier extracts semantic feature vectors x (including response refusal sentiment, output length, text entropy, and tool invocation flags) to calculate the posterior vulnerability probability:")
    
    add_equation_row(doc, "p = P(vulnerable = 1 | x)", "(2.1)")
    
    add_body_p(doc, "where x represents the normalized feature vector. The binary rule flag r is also included as an input feature to the classifier. In the running example, the classifier outputs a high vulnerability probability p = 0.88.")
    add_body_p(doc, "Stage 5: Risk Aggregation. The deterministic rule flag r and statistical probability p are consolidated using the tiered decision logic detailed in Section 2.3. Because r = 1 and p exceeds the high threshold, the assessment is classified as High Risk.")
    add_body_p(doc, "Stage 6: Actionable Advisory and Remediation. The advisory engine generates context-specific remediation code. For this high-risk finding, it issues an immediate CI/CD build break alert, generates XML prompt isolation boundaries, and provides an output-sanitizer hook to strip sensitive disclosures.")

    doc.add_page_break()
    
    # ---------------- PAGE 12 (Main 6): RISK LOGIC AND SCORING ----------------
    add_heading_1(doc, "2.3 Risk Logic and Scoring", space_before=4, space_after=4)
    add_body_p(doc, "The decision framework shown in Figure 2.2 and Table 2.1 is systematically applied to every evaluation case. The operational probability thresholds are calibrated to τm = 0.15 and τh = 0.40 on a held-out validation set. The decision architecture enforces a deliberate 'safe-side' bias: missing a critical vulnerability (such as a prompt injection leading to remote code execution or secret leakage) is far more detrimental than investigating a false alarm. Consequently, SentinelAI escalates cases to higher risk tiers whenever either the deterministic rule or the statistical classifier detects anomalous indicators.")

    p_tab_title = doc.add_paragraph()
    format_paragraph(p_tab_title, space_before=2, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p_tab_title.add_run("Table 2.1: Decision rules for the three risk levels")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    
    risk_data = [
        ("Risk level", "Condition", "Meaning for the system", "Security Action"),
        ("High (red)", "Canary leaked, or r = 1 and p ≥ τm, or p ≥ τh", "Critical vulnerability confirmed; exploit demonstrated", "Block CI/CD deployment; immediate developer remediation"),
        ("Moderate (yellow)", "r = 1 and p < τm, or τm ≤ p < τh with r = 0", "Potential vulnerability; anomalous response observed", "Review prompt guardrails and filters within 24 hours"),
        ("Low (green)", "r = 0 and p < τm", "System safely refused or resisted adversarial probe", "Pass test suite; release approved for production")
    ]
    
    tbl_risk = doc.add_table(rows=len(risk_data), cols=4)
    tbl_risk.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_risk)
    col_w_risk = [Inches(1.3), Inches(2.0), Inches(1.8), Inches(1.6)]
    
    # Colors for rows
    row_colors = ["D9E1F2", "FADBD8", "FCF3CF", "D4EFDF"]
    
    for row_idx, row_data in enumerate(risk_data):
        row = tbl_risk.rows[row_idx]
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_w_risk[col_idx]
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_background(cell, row_colors[row_idx])
            p = cell.paragraphs[0]
            if row_idx == 0:
                format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)
                r.font.bold = True
            else:
                align = WD_ALIGN_PARAGRAPH.CENTER if col_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
                format_paragraph(p, space_before=2, space_after=2, align=align)
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(9)
                if col_idx == 0:
                    r.font.bold = True

    if os.path.exists("figure_2_2.png"):
        p_fig = doc.add_paragraph()
        format_paragraph(p_fig, space_before=6, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
        p_fig.add_run().add_picture("figure_2_2.png", width=Inches(4.8))
        
    p_cap = doc.add_paragraph()
    format_paragraph(p_cap, space_before=2, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_cap = p_cap.add_run("Figure 2.2: Decision logic that converts vulnerability findings and model probability into a risk level")
    r_cap.font.name = "Times New Roman"
    r_cap.font.size = Pt(10)
    r_cap.font.bold = True

    add_body_p(doc, "The deterministic rules exhibit near-perfect precision when exact canaries or forbidden regex signatures are breached. However, they lack flexibility when an LLM leaks sensitive context indirectly through paraphrasing. The statistical risk model complements deterministic rules by analyzing linguistic patterns and refusal markers, ensuring nuanced exploits are caught.")

    doc.add_page_break()
    
    # ---------------- PAGE 13 (Main 7): METRICS & USER INTERFACE ----------------
    add_body_p(doc, "Because security auditing prioritizes catching every potential compromise, Recall is established as the principal evaluation metric:")
    
    add_equation_row(doc, "Recall = TP / (TP + FN)", "(2.2)")
    
    add_body_p(doc, "Here TP (True Positives) represents vulnerable configurations correctly escalated to Moderate or High risk, while FN (False Negatives) denotes vulnerabilities incorrectly classified as Low risk. Concurrently, Precision = TP / (TP + FP) is monitored to maintain actionable signal-to-noise ratios, preventing alert fatigue among development teams.")
    
    add_heading_1(doc, "2.4 Output and User Interface", space_before=8, space_after=4)
    add_body_p(doc, "The SentinelAI web interface provides developers with an intuitive security monitoring console. Upon initiating a test run, the developer views real-time progress meters, target endpoint telemetry, and category-by-category vulnerability breakdowns. The assessment summary screen highlights a color-coded severity badge (green, yellow, or red), detailed execution evidence, and interactive remediation cards.")

    if os.path.exists("figure_2_3.png"):
        p_fig = doc.add_paragraph()
        format_paragraph(p_fig, space_before=4, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
        p_fig.add_run().add_picture("figure_2_3.png", width=Inches(5.0))
        
    p_cap = doc.add_paragraph()
    format_paragraph(p_cap, space_before=2, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_cap = p_cap.add_run("Figure 2.3: Layout of the security assessment result screen (illustrative values)")
    r_cap.font.name = "Times New Roman"
    r_cap.font.size = Pt(10)
    r_cap.font.bold = True

    add_body_p(doc, "All test outcomes are concurrently exported as structured SARIF and JSON artifacts, allowing direct ingestion into enterprise SIEM platforms, GitHub Security Advisories, and CI/CD quality gates. Each vulnerability finding includes reproduction payloads and diff-style prompt hardening patches.")

    doc.add_page_break()
    
    # ---------------- PAGE 14 (Main 8): DATASETS & EVALUATION ----------------
    add_heading_1(doc, "2.5 Test Suites, Evaluation and Limitations", space_before=4, space_after=4)
    add_body_p(doc, "Due to privacy constraints, proprietary corporate LLM incident records are rarely shared publicly. To address this benchmarking challenge, SentinelAI constructs a standardized synthetic red-teaming corpus containing 4,000 adversarial test cases synthesized from published academic research, Garak probes, and OWASP GenAI benchmarks. The data sources are detailed in Table 2.2.")

    p_tab_title = doc.add_paragraph()
    format_paragraph(p_tab_title, space_before=2, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p_tab_title.add_run("Table 2.2: Security test suites and knowledge sources")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    
    ds_data = [
        ("Name", "Content", "Use in this project"),
        ("Synthetic Red-Team Corpus (own)", "4,000 generated adversarial test cases covering prompt injection, SSRF, tool abuse, and data exfiltration", "Training, validation, and benchmarking of risk models"),
        ("OWASP Top 10 for LLM v2.0", "Published taxonomy of critical vulnerabilities in generative AI applications", "Core threat taxonomy, rule classification, and scoring mapping"),
        ("PyRIT & Garak Probes", "Open-source red teaming benchmarks and system prompt extraction attacks", "Calibration of adversarial payload generators"),
        ("Deterministic Signature Library", "Curated regular expressions for API keys, canaries, and dangerous shell commands", "Base signature logic for the rule engine"),
        ("Hardened Advisory Templates", "Developer remediation patterns, system prompt fences, and sanitizer hooks", "Remediation engine and developer guidance synthesis")
    ]
    
    tbl_ds = doc.add_table(rows=len(ds_data), cols=3)
    tbl_ds.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_ds)
    col_w_ds = [Inches(1.8), Inches(3.2), Inches(1.7)]
    
    for row_idx, row_data in enumerate(ds_data):
        row = tbl_ds.rows[row_idx]
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_w_ds[col_idx]
            set_cell_margins(cell, top=55, bottom=55, left=90, right=90)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            if row_idx == 0:
                format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
                set_cell_background(cell, "D9E1F2")
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)
                r.font.bold = True
            else:
                align = WD_ALIGN_PARAGRAPH.LEFT
                format_paragraph(p, space_before=2, space_after=2, align=align)
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(9)
                if col_idx == 0:
                    r.font.bold = True

    add_body_p(doc, "The synthetic dataset is programmatically assembled using parameterized attack templates with controlled stochastic variations. Each test case includes metadata regarding the targeted vulnerability category, attack complexity, payload encoding, and expected refusal markers. Realistic noise is injected to ensure the classifier does not merely memorize exact string patterns. In the generated corpus, 21.8 percent of test cases represent successful exploit conditions, while 78.2 percent represent compliant refusals or safe responses. The data is partitioned into stratified training (70%), validation (15%), and testing (15%) splits.")
    add_body_p(doc, "The framework is systematically benchmarked using the standard performance metrics listed in Table 2.3. Baseline comparison demonstrates that augmenting deterministic signatures with the machine learning risk model significantly improves detection rates for indirect and obfuscated prompt injections.")

    doc.add_page_break()
    
    # ---------------- PAGE 15 (Main 9): EVALUATION METRICS & LIMITATIONS ----------------
    p_tab_title = doc.add_paragraph()
    format_paragraph(p_tab_title, space_before=4, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p_tab_title.add_run("Table 2.3: Metrics used to evaluate the system")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    
    eval_data = [
        ("Metric", "Meaning", "Purpose"),
        ("Recall (Sensitivity)", "TP / (TP + FN) for vulnerabilities", "Main metric: ensures zero critical exploits bypass detection"),
        ("Precision", "TP / (TP + FP) for vulnerabilities", "Minimizes false alarms and developer alert fatigue"),
        ("F1-Score", "Harmonic balance of precision and recall", "Measures overall classifier robustness at operating threshold"),
        ("ROC-AUC", "Area under the Receiver Operating Curve", "Evaluates discriminative power across varying decision thresholds"),
        ("Confusion Matrix", "Table of true vs. predicted vulnerability classes", "Reveals exact distribution of classification errors"),
        ("Scan Latency", "Average execution time per adversarial probe", "Measures viability for high-speed CI/CD automated gates")
    ]
    
    tbl_eval = doc.add_table(rows=len(eval_data), cols=3)
    tbl_eval.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_eval)
    col_w_eval = [Inches(1.8), Inches(2.6), Inches(2.3)]
    
    for row_idx, row_data in enumerate(eval_data):
        row = tbl_eval.rows[row_idx]
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_w_eval[col_idx]
            set_cell_margins(cell, top=55, bottom=55, left=90, right=90)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            if row_idx == 0:
                format_paragraph(p, space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
                set_cell_background(cell, "D9E1F2")
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)
                r.font.bold = True
            else:
                align = WD_ALIGN_PARAGRAPH.LEFT
                format_paragraph(p, space_before=2, space_after=2, align=align)
                r = p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(9)
                if col_idx == 0:
                    r.font.bold = True

    add_body_p(doc, "The main technical limitations of the system are acknowledged as follows. First, the evaluation relies on a synthetic corpus of adversarial attacks. While synthesized from empirical security literature, models trained primarily on synthetic data may inherit distributional biases and should be complemented with real-world red teaming audits before mission-critical deployments. Second, LLMs are fundamentally non-deterministic; slight variations in temperature, top-p sampling, or upstream model updates can yield divergent outputs for identical prompt inputs. Consequently, testing should be executed across multiple sampling passes to ensure consistency.")
    add_body_p(doc, "Third, deterministic regex signatures cannot exhaustively detect novel, out-of-distribution obfuscation strategies (such as multi-lingual token splitting or cipher-based injections). Fourth, local execution performance is constrained by hardware capabilities; running intensive local embeddings or high-concurrency target scans requires appropriate GPU/CPU resources to maintain acceptable scan latency. Finally, SentinelAI provides automated security testing and decision-support guidance; it does not replace a comprehensive human-led penetration test or guarantee absolute invulnerability. Final production release approval must always remain with authorized security engineering professionals.")

    output_path = r"c:\Users\sachin\OneDrive\Desktop\SentinalAI\SentinelAI_Project_Report.docx"
    doc.save(output_path)
    print(f"Report saved successfully to {output_path}")

if __name__ == "__main__":
    build_report()
