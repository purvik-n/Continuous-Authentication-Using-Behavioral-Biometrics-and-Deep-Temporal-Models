import docx
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
from docx.enum.text import WD_TAB_ALIGNMENT, WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import shutil, os, win32com.client, pypdf, pypdfium2

def generate_perfect_report():
    src_docx = r'outputs\backups\Original_User_Report.docx'
    out_docx = r'd:\PDF_DUMP\final project\Continuous_Authentication_Behavioural_Biometrics_Project_Report.docx'
    out_pdf = r'd:\PDF_DUMP\Continuous_Authentication_Behavioural_Biometrics_Project_Report.pdf'
    
    backup_docx = r'd:\Java Program\New folder\outputs\Continuous_Authentication_Behavioural_Biometrics_Project_Report.docx'
    backup_pdf = r'd:\Java Program\New folder\outputs\Continuous_Authentication_Behavioural_Biometrics_Project_Report.pdf'

    print("Loading clean original source document from backup...")
    doc = docx.Document(src_docx)

    # Dimensions
    LEFT_MARGIN = Pt(54)     # 0.75 in
    RIGHT_MARGIN = Pt(54)    # 0.75 in
    TOP_MARGIN = Pt(54)      # 0.75 in
    BOTTOM_MARGIN = Pt(50)   # 0.69 in
    HEADER_DIST = Pt(34)
    FOOTER_DIST = Pt(30)

    PAGE_WIDTH = doc.sections[0].page_width # 595.3 pt
    NEW_CONTENT_WIDTH = PAGE_WIDTH - LEFT_MARGIN - RIGHT_MARGIN # 487.3 pt
    OLD_CONTENT_WIDTH = Pt(425.3)
    SCALE = float(NEW_CONTENT_WIDTH) / float(OLD_CONTENT_WIDTH)

    # 1. Configure Sections: Margins, Page Borders, Headers, Footers
    print("Configuring sections and wide A4 page borders...")
    for s_idx, sec in enumerate(doc.sections):
        sec.left_margin = LEFT_MARGIN
        sec.right_margin = RIGHT_MARGIN
        sec.top_margin = TOP_MARGIN
        sec.bottom_margin = BOTTOM_MARGIN
        sec.header_distance = HEADER_DIST
        sec.footer_distance = FOOTER_DIST
        
        # Replace pgBorders with wide page-border measured from page edge
        sectPr = sec._sectPr
        for child in list(sectPr):
            if child.tag.endswith('pgBorders'):
                sectPr.remove(child)
                
        new_borders = parse_xml(
            r'<w:pgBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
            r'w:display="allPages" w:offsetFrom="page" w:zOrder="front">'
            r'<w:top w:val="single" w:color="000000" w:sz="18" w:space="24"/>'
            r'<w:left w:val="single" w:color="000000" w:sz="18" w:space="24"/>'
            r'<w:bottom w:val="single" w:color="000000" w:sz="18" w:space="24"/>'
            r'<w:right w:val="single" w:color="000000" w:sz="18" w:space="24"/>'
            r'</w:pgBorders>'
        )
        sectPr.append(new_borders)
        
        # Update header and footer tab stops to right margin
        for h in [sec.header, sec.footer]:
            for p in h.paragraphs:
                p.paragraph_format.tab_stops.clear_all()
                p.paragraph_format.tab_stops.add_tab_stop(NEW_CONTENT_WIDTH, WD_TAB_ALIGNMENT.RIGHT)

    # 2. Scale all tables to full width and set compact cell padding
    print("Scaling tables to full content width...")
    for tbl in doc.tables:
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        for row in tbl.rows:
            trPr = row._tr.get_or_add_trPr()
            trPr.append(parse_xml(r'<w:cantSplit xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'))
            for cell in row.cells:
                if cell.width:
                    cell.width = int(cell.width * SCALE)
                tcPr = cell._tc.get_or_add_tcPr()
                tcMar = tcPr.find(qn('w:tcMar'))
                if tcMar is not None:
                    tcPr.remove(tcMar)
                new_mar = parse_xml(
                    r'<w:tcMar xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                    r'<w:top w:w="30" w:type="dxa"/>'
                    r'<w:bottom w:w="30" w:type="dxa"/>'
                    r'<w:left w:w="70" w:type="dxa"/>'
                    r'<w:right w:w="70" w:type="dxa"/>'
                    r'</w:tcMar>'
                )
                tcPr.append(new_mar)

    # 3. Adjust front pages vertical balance (Page 2, 3, 4)
    print("Adjusting front pages vertical layout...")
    # Page 2 (Certificate): Set space_after on p[22] to push signatures table down
    doc.paragraphs[22].paragraph_format.space_after = Pt(110)
    
    # Page 3 (Declaration): Set space_after on p[25] to push student names down
    doc.paragraphs[25].paragraph_format.space_after = Pt(150)
    
    # Page 4 (Acknowledgement): Set space_after on p[36] to push student names down
    doc.paragraphs[36].paragraph_format.space_after = Pt(110)

    # 4. Fine-tune paragraph & heading spacing across Chapters 1 to 9
    print("Fine-tuning body and heading spacing to eliminate sparse pages...")
    current_chapter = 0
    for idx, p in enumerate(doc.paragraphs):
        if idx < 44:
            continue
        text = p.text.strip()
        if text.startswith('CHAPTER '):
            try:
                current_chapter = int(text.split()[1])
            except:
                pass
                
        # Headings (e.g. 1.1, 1.2, 2.1, 3.1 ...)
        if any(text.startswith(f'{i}.') for i in range(1, 12)) and len(text) < 80:
            if current_chapter in [2, 6, 8]:
                p.paragraph_format.space_before = Pt(6)
                p.paragraph_format.space_after = Pt(2)
            else:
                p.paragraph_format.space_before = Pt(8)
                p.paragraph_format.space_after = Pt(2.5)
        elif text.startswith('•') or text.startswith('-'):
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.30
        elif p.paragraph_format.line_spacing == 1.5:
            p.paragraph_format.space_before = Pt(0)
            if current_chapter in [2, 6, 8]:
                p.paragraph_format.space_after = Pt(2.5)
                p.paragraph_format.line_spacing = 1.34
            else:
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.line_spacing = 1.36

    # 5. Tune figures in Chapter 8 (Fig 8.1 and Fig 8.2)
    print("Tuning Chapter 8 charts...")
    for idx, p in enumerate(doc.paragraphs):
        if 'Fig. 8.1:' in p.text:
            # previous p is image
            prev_p = doc.paragraphs[idx-1]
            for r in prev_p.runs:
                for inline in r._r.xpath('.//wp:inline'):
                    extent = inline.find(qn('wp:extent'))
                    if extent is not None:
                        # 320 pt x 210 pt
                        extent.set('cx', str(int(320 * 12700)))
                        extent.set('cy', str(int(210 * 12700)))
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(4)
        elif 'Fig. 8.2:' in p.text:
            prev_p = doc.paragraphs[idx-1]
            for r in prev_p.runs:
                for inline in r._r.xpath('.//wp:inline'):
                    extent = inline.find(qn('wp:extent'))
                    if extent is not None:
                        # 380 pt x 165 pt
                        extent.set('cx', str(int(380 * 12700)))
                        extent.set('cy', str(int(165 * 12700)))
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(4)

    # 6. Add Missing Screenshots to Chapter 10 (Fig 10.14 and 10.15)
    print("Adding missing screenshots to Chapter 10...")
    fig13_idx = None
    for idx, p in enumerate(doc.paragraphs):
        if 'Fig. 10.13:' in p.text:
            fig13_idx = idx
            break

    img_14_path = r'd:\Java Program\New folder\outputs\screenshots\14_employee_network_status.png'
    img_15_path = r'd:\Java Program\New folder\outputs\screenshots\15_employee_alerts.png'

    has_14 = any('Fig. 10.14' in p.text for p in doc.paragraphs)
    if not has_14 and fig13_idx is not None:
        next_p = doc.paragraphs[fig13_idx + 1]
        
        # Fig 10.14 description
        p_desc14 = next_p.insert_paragraph_before("Employee network diagnostics and connection telemetry view displaying RTT latency, gateway health and geographic metadata.")
        p_desc14.paragraph_format.space_before = Pt(8)
        p_desc14.paragraph_format.space_after = Pt(4)
        p_desc14.paragraph_format.line_spacing = 1.35
        p_desc14.runs[0].font.name = 'Times New Roman'
        p_desc14.runs[0].font.size = Pt(12)
        
        # Fig 10.14 Image
        p_img14 = next_p.insert_paragraph_before()
        p_img14.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img14.paragraph_format.space_before = Pt(2)
        p_img14.paragraph_format.space_after = Pt(2)
        r_img14 = p_img14.add_run()
        r_img14.add_picture(img_14_path, width=Pt(440), height=Pt(247.5))
        
        # Fig 10.14 Caption
        p_cap14 = next_p.insert_paragraph_before("Fig. 10.14: Employee network diagnostics and telemetry view (/dashboard/network)")
        p_cap14.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap14.paragraph_format.space_before = Pt(3)
        p_cap14.paragraph_format.space_after = Pt(8)
        p_cap14.runs[0].font.name = 'Times New Roman'
        p_cap14.runs[0].font.size = Pt(11)
        p_cap14.runs[0].font.italic = True
        p_cap14.runs[0].font.bold = True

        # Fig 10.15 description - FORCE PAGE BREAK BEFORE so it starts clean on the last page with summary!
        p_desc15 = next_p.insert_paragraph_before("Monitored employee security alerts screen and quarantine event history under anomalous drift.")
        p_desc15.paragraph_format.page_break_before = True
        p_desc15.paragraph_format.space_before = Pt(8)
        p_desc15.paragraph_format.space_after = Pt(4)
        p_desc15.paragraph_format.line_spacing = 1.35
        p_desc15.runs[0].font.name = 'Times New Roman'
        p_desc15.runs[0].font.size = Pt(12)
        
        # Fig 10.15 Image
        p_img15 = next_p.insert_paragraph_before()
        p_img15.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img15.paragraph_format.space_before = Pt(2)
        p_img15.paragraph_format.space_after = Pt(2)
        r_img15 = p_img15.add_run()
        r_img15.add_picture(img_15_path, width=Pt(440), height=Pt(247.5))
        
        # Fig 10.15 Caption
        p_cap15 = next_p.insert_paragraph_before("Fig. 10.15: Monitored employee security alerts and audit view (/dashboard/alerts)")
        p_cap15.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap15.paragraph_format.space_before = Pt(3)
        p_cap15.paragraph_format.space_after = Pt(8)
        p_cap15.runs[0].font.name = 'Times New Roman'
        p_cap15.runs[0].font.size = Pt(11)
        p_cap15.runs[0].font.italic = True
        p_cap15.runs[0].font.bold = True

    # 7. Resize all screenshot images in Chapter 10 to width=440 pt, height=247.5 pt
    print("Resizing Chapter 10 screenshots to width=440 pt...")
    for idx, p in enumerate(doc.paragraphs):
        if 'Fig. 10.' in p.text:
            if idx > 0:
                prev_p = doc.paragraphs[idx - 1]
                for r in prev_p.runs:
                    for inline in r._r.xpath('.//wp:inline'):
                        extent = inline.find(qn('wp:extent'))
                        if extent is not None:
                            extent.set('cx', '5588000') # 440 pt
                            extent.set('cy', '3143250') # 247.5 pt

    # Update Chapter 10 summary text to mention 15 screenshots
    for p in doc.paragraphs:
        if 'This chapter documented the running platform through' in p.text:
            p.text = (
                "This chapter documented the running platform through fifteen annotated screenshots: the "
                "entry screens (Figures 10.1 to 10.3), the SOC administrative console (Figures 10.4 to 10.12), "
                "the monitored employee workspace (Figure 10.13), the employee network diagnostics (Figure 10.14) "
                "and the security alerts history (Figure 10.15)."
            )

    # Add Fig 10.14 and 10.15 to List of Figures
    lof_13_idx = None
    for idx, p in enumerate(doc.paragraphs):
        if 'Fig. 10.13' in p.text and idx < 180:
            lof_13_idx = idx
            break
            
    has_lof_14 = any('Fig. 10.14' in p.text for p in doc.paragraphs[:180])
    if not has_lof_14 and lof_13_idx is not None:
        p_after_13 = doc.paragraphs[lof_13_idx + 1]
        p_lof14 = p_after_13.insert_paragraph_before("Fig. 10.14  Employee network diagnostics and telemetry view (/dashboard/network)\t50")
        p_lof14.paragraph_format.tab_stops.clear_all()
        p_lof14.paragraph_format.tab_stops.add_tab_stop(NEW_CONTENT_WIDTH, WD_TAB_ALIGNMENT.RIGHT)
        p_lof14.paragraph_format.space_before = Pt(0)
        p_lof14.paragraph_format.space_after = Pt(2)
        p_lof14.paragraph_format.line_spacing = 1.3
        
        p_lof15 = p_after_13.insert_paragraph_before("Fig. 10.15  Monitored employee security alerts and audit view (/dashboard/alerts)\t51")
        p_lof15.paragraph_format.tab_stops.clear_all()
        p_lof15.paragraph_format.tab_stops.add_tab_stop(NEW_CONTENT_WIDTH, WD_TAB_ALIGNMENT.RIGHT)
        p_lof15.paragraph_format.space_before = Pt(0)
        p_lof15.paragraph_format.space_after = Pt(2)
        p_lof15.paragraph_format.line_spacing = 1.3

    # Update all TOC, LOF, LOT right tab stops to NEW_CONTENT_WIDTH
    for idx in range(44, 185):
        p = doc.paragraphs[idx]
        if '\t' in p.text:
            p.paragraph_format.tab_stops.clear_all()
            p.paragraph_format.tab_stops.add_tab_stop(NEW_CONTENT_WIDTH, WD_TAB_ALIGNMENT.RIGHT)

    # 8. Structure Appendix A to fill the page cleanly
    print("Structuring Appendix A...")
    app_start = None
    for idx, p in enumerate(doc.paragraphs):
        if 'APPENDIX A' in p.text:
            app_start = idx
            break
            
    if app_start is not None:
        doc.paragraphs[app_start + 2].text = (
            "This appendix specifies the complete reproducible verification commands and environment configurations "
            "used to evaluate TrustLoop. All experiments, unit suites, network scans, and academic benchmarks run "
            "deterministically against the provided testbed harness and public research corpora."
        )

    # Save Word document
    print(f"Saving updated Word document to: {out_docx}")
    doc.save(out_docx)
    shutil.copyfile(out_docx, backup_docx)

    # Convert to PDF using Word COM automation
    print("Converting to PDF via Word COM automation...")
    word = win32com.client.Dispatch('Word.Application')
    word.Visible = False
    try:
        doc_app = word.Documents.Open(os.path.abspath(out_docx))
        for field in doc_app.Fields:
            field.Update()
        doc_app.Save()
        doc_app.SaveAs(os.path.abspath(out_pdf), FileFormat=17)
        doc_app.Close()
    finally:
        word.Quit()
        
    shutil.copyfile(out_pdf, backup_pdf)
    print(f"PDF successfully generated: {out_pdf} ({os.path.getsize(out_pdf):,} bytes)")

if __name__ == '__main__':
    generate_perfect_report()
