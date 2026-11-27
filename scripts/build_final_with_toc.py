import docx
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
from docx.enum.text import WD_TAB_ALIGNMENT, WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import shutil, os, win32com.client, pypdf, re

def build_perfect_submission():
    src_docx = r'outputs\backups\Original_User_Report.docx'
    out_docx = r'd:\PDF_DUMP\final project\Continuous_Authentication_Behavioural_Biometrics_Project_Report.docx'
    out_pdf = r'd:\PDF_DUMP\Continuous_Authentication_Behavioural_Biometrics_Project_Report.pdf'
    
    backup_docx = r'd:\Java Program\New folder\outputs\Continuous_Authentication_Behavioural_Biometrics_Project_Report.docx'
    backup_pdf = r'd:\Java Program\New folder\outputs\Continuous_Authentication_Behavioural_Biometrics_Project_Report.pdf'

    print("Step 1: Loading clean original source document from backup...")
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
    print("Step 2: Configuring sections and wide A4 page borders...")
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
    print("Step 3: Scaling tables to full content width...")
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
    print("Step 4: Adjusting front pages vertical layout...")
    doc.paragraphs[22].paragraph_format.space_after = Pt(110) # Certificate
    doc.paragraphs[25].paragraph_format.space_after = Pt(150) # Declaration
    doc.paragraphs[36].paragraph_format.space_after = Pt(110) # Acknowledgement

    # 4. Fine-tune paragraph & heading spacing across Chapters 1 to 9
    print("Step 5: Fine-tuning body and heading spacing to eliminate sparse pages...")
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
                
        if any(text.startswith(f'{i}.') for i in range(1, 12)) and len(text) < 80:
            if current_chapter in [2, 6, 8]:
                p.paragraph_format.space_before = Pt(5)
                p.paragraph_format.space_after = Pt(1.5)
            else:
                p.paragraph_format.space_before = Pt(8)
                p.paragraph_format.space_after = Pt(2.5)
        elif text.startswith('•') or text.startswith('-'):
            p.paragraph_format.space_before = Pt(0.5)
            p.paragraph_format.space_after = Pt(1.5)
            p.paragraph_format.line_spacing = 1.28
        elif p.paragraph_format.line_spacing == 1.5:
            p.paragraph_format.space_before = Pt(0)
            if current_chapter in [2, 6, 8]:
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.30
            else:
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.line_spacing = 1.36

    # 5. Tune Chapter 6 code listings (reduce font to 8.0 pt to fit on Page 26)
    print("Step 6: Tuning Chapter 6 code blocks...")
    for idx in range(460, 580):
        p = doc.paragraphs[idx]
        if p.runs and p.runs[0].font.name in ['Courier New', 'Consolas', 'Courier']:
            for r in p.runs:
                r.font.size = Pt(7.8)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)

    # 6. Tune Chapter 8 charts (Fig 8.1 and Fig 8.2)
    print("Step 7: Tuning Chapter 8 charts...")
    for idx, p in enumerate(doc.paragraphs):
        if 'Fig. 8.1:' in p.text:
            prev_p = doc.paragraphs[idx-1]
            for r in prev_p.runs:
                for inline in r._r.xpath('.//wp:inline'):
                    extent = inline.find(qn('wp:extent'))
                    if extent is not None:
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
                        extent.set('cx', str(int(380 * 12700)))
                        extent.set('cy', str(int(165 * 12700)))
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(4)

    # 7. Add Missing Screenshots to Chapter 10 (Fig 10.14 and 10.15)
    print("Step 8: Adding missing screenshots to Chapter 10...")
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

        # Fig 10.15 description - FORCE PAGE BREAK BEFORE so it pairs with Summary on final Ch 10 page!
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

    # 8. Resize all screenshot images in Chapter 10 to width=440 pt, height=247.5 pt
    print("Step 9: Resizing Chapter 10 screenshots to width=440 pt...")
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

    # 9. Format Appendix A
    print("Step 10: Structuring Appendix A...")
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

    # Save first draft docx
    print(f"Saving preliminary Word document to: {out_docx}")
    doc.save(out_docx)

    # Step 11: Pass 1 PDF generation to discover exact page numbers
    print("Step 11: Converting to PDF (Pass 1) to determine exact page numbers...")
    word = win32com.client.Dispatch('Word.Application')
    word.Visible = False
    try:
        doc_app = word.Documents.Open(os.path.abspath(out_docx))
        doc_app.SaveAs(os.path.abspath(out_pdf), FileFormat=17)
        doc_app.Close()
    finally:
        word.Quit()

    # Step 12: Read Pass 1 PDF and build exact page lookup
    print("Step 12: Scanning Pass 1 PDF for exact page numbers...")
    r = pypdf.PdfReader(out_pdf)
    page_to_arabic = {}
    body_start = None
    for idx, p in enumerate(r.pages):
        txt = p.extract_text()
        for l in txt.split('\n'):
            if 'Dept. of CSE' in l and 'Page ' in l:
                p_str = l.split('Page ')[-1].strip()
                page_to_arabic[idx] = p_str
                if p_str == '1' and body_start is None:
                    body_start = idx

    print(f"Body starts at PDF page {body_start + 1}")

    def get_actual_page(search_text):
        for idx in range(body_start, len(r.pages)):
            txt = r.pages[idx].extract_text()
            if search_text in txt:
                return page_to_arabic.get(idx, str(idx - body_start + 1))
        return None

    # Step 13: Update page numbers in TOC, LOF, LOT
    print("Step 13: Updating page numbers in TOC, LOF, LOT...")
    doc = docx.Document(out_docx)
    
    # Update TOC paragraphs (49 to 134)
    for idx in range(48, 135):
        p = doc.paragraphs[idx]
        if '\t' in p.text:
            parts = p.text.split('\t')
            title = parts[0].strip()
            m = re.match(r'^(\d+(\.\d+)*)\s+(.*)$', title)
            if m:
                sec_num = m.group(1)
                sec_title = m.group(3)
                search_query = f"{sec_num} {sec_title[:20]}"
                actual_pg = get_actual_page(search_query)
                if not actual_pg:
                    actual_pg = get_actual_page(sec_title[:25])
            elif title.startswith('CHAPTER '):
                actual_pg = get_actual_page(title)
            elif 'APPENDIX A' in title:
                actual_pg = get_actual_page('APPENDIX A')
            elif 'REFERENCES' in title:
                actual_pg = get_actual_page('CHAPTER 11')
            else:
                actual_pg = get_actual_page(title[:25])
                
            if actual_pg:
                p.text = f"{title}\t{actual_pg}"
                p.paragraph_format.tab_stops.clear_all()
                p.paragraph_format.tab_stops.add_tab_stop(NEW_CONTENT_WIDTH, WD_TAB_ALIGNMENT.RIGHT)

    # Update LOF paragraphs (136 to 153)
    for idx in range(135, 155):
        p = doc.paragraphs[idx]
        if '\t' in p.text and 'Fig.' in p.text:
            parts = p.text.split('\t')
            fig_prefix = parts[0].strip()
            m = re.match(r'^(Fig\.\s+\d+\.\d+)', fig_prefix)
            if m:
                fig_tag = m.group(1)
                actual_pg = get_actual_page(fig_tag)
                if actual_pg:
                    p.text = f"{fig_prefix}\t{actual_pg}"
                    p.paragraph_format.tab_stops.clear_all()
                    p.paragraph_format.tab_stops.add_tab_stop(NEW_CONTENT_WIDTH, WD_TAB_ALIGNMENT.RIGHT)

    # Update LOT paragraphs (155 to 184)
    for idx in range(153, 185):
        p = doc.paragraphs[idx]
        if '\t' in p.text and 'Table' in p.text:
            parts = p.text.split('\t')
            tbl_prefix = parts[0].strip()
            m = re.match(r'^(Table\s+\d+\.\d+)', tbl_prefix)
            if m:
                tbl_tag = m.group(1)
                actual_pg = get_actual_page(tbl_tag)
                if actual_pg:
                    p.text = f"{tbl_prefix}\t{actual_pg}"
                    p.paragraph_format.tab_stops.clear_all()
                    p.paragraph_format.tab_stops.add_tab_stop(NEW_CONTENT_WIDTH, WD_TAB_ALIGNMENT.RIGHT)

    # Step 14: Final Save and Final PDF conversion
    print(f"Step 14: Saving finalized Word document to: {out_docx}")
    doc.save(out_docx)
    shutil.copyfile(out_docx, backup_docx)

    print("Step 15: Converting finalized document to PDF via Word COM...")
    word = win32com.client.Dispatch('Word.Application')
    word.Visible = False
    try:
        doc_app = word.Documents.Open(os.path.abspath(out_docx))
        doc_app.SaveAs(os.path.abspath(out_pdf), FileFormat=17)
        doc_app.Close()
    finally:
        word.Quit()
        
    shutil.copyfile(out_pdf, backup_pdf)
    print(f"SUCCESS! Perfect PDF generated at: {out_pdf} ({os.path.getsize(out_pdf):,} bytes)")

if __name__ == '__main__':
    build_perfect_submission()
