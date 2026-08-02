import os
import re
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

MD_FILE = r"c:\Users\admin\Desktop\22\doc\bao-cao-chuyen-de.md"
DOCX_FILE = r"c:\Users\admin\Desktop\22\doc\bao-cao-chuyen-de.docx"
IMAGE_DIR = r"c:\Users\admin\Desktop\22\doc\images"

def set_cell_background(cell, fill_color):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_table_borders(table, color="CBD5E1", sz="4", val="single"):
    tblPr = table._element.xpath('w:tblPr')
    if tblPr:
        borders = parse_xml(f'<w:tblBorders {nsdecls("w")}><w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/><w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/><w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/><w:insideV w:val="none"/><w:left w:val="none"/><w:right w:val="none"/></w:tblBorders>')
        tblPr[0].append(borders)

def add_page_number(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def add_toc_field(paragraph):
    run = paragraph.add_run()
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> TOC \o "1-3" \h \z \u </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def format_text_run(paragraph, text):
    # Parses inline markdown **bold**, *italic*, `code`
    tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*|`.*?`)', text)
    for token in tokens:
        if not token:
            continue
        if token.startswith('**') and token.endswith('**'):
            run = paragraph.add_run(token[2:-2])
            run.bold = True
        elif token.startswith('*') and token.endswith('*'):
            run = paragraph.add_run(token[1:-1])
            run.italic = True
        elif token.startswith('`') and token.endswith('`'):
            run = paragraph.add_run(token[1:-1])
            run.font.name = 'Consolas'
            run.font.size = Pt(10.5)
            run.font.color.rgb = RGBColor(0xBE, 0x18, 0x5D)
        else:
            paragraph.add_run(token)

def build_docx():
    doc = Document()

    # Page Margins (Vietnamese Standard: Left 3cm, Right 2cm, Top 2.5cm, Bottom 2.5cm)
    sections = doc.sections
    for section in sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(2.0)
        
        # Header & Footer
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("Báo cáo chuyên đề - Hệ chuyên gia tư vấn laptop")
        hrun.font.name = "Times New Roman"
        hrun.font.size = Pt(9)
        hrun.font.italic = True
        hrun.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("Trang ")
        frun.font.name = "Times New Roman"
        frun.font.size = Pt(10)
        frun.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        add_page_number(frun)

    # Base Style Font
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(13)
    normal_style.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B) # Charcoal

    with open(MD_FILE, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    i = 0
    num_lines = len(lines)
    in_codeblock = False
    code_lines = []
    code_lang = ""

    # Map diagram figures to PNG images
    diagram_map = {
        "Hình 1.1. Sơ đồ nguyên lý hệ thống": os.path.join(IMAGE_DIR, "fig_1_1_nguyen_ly.png"),
        "Hình 2.1. Lưu đồ suy diễn tiến và tạo khuyến nghị": os.path.join(IMAGE_DIR, "fig_2_1_suy_dien_tien.png"),
        "Hình 3.1. Kiến trúc MVC và luồng dữ liệu": os.path.join(IMAGE_DIR, "fig_3_1_kientruc_mvc.png"),
        "Hình 3.2. Quy trình xây dựng và kiểm chứng tập luật": os.path.join(IMAGE_DIR, "fig_3_2_quy_trinh_luat.png"),
        "Hình 3.3. Sơ đồ dữ liệu bảng laptops trong MySQL": os.path.join(IMAGE_DIR, "fig_3_3_so_do_laptops.png"),
    }

    skip_codeblock_diagram = False

    while i < num_lines:
        line = lines[i].rstrip('\r\n')

        # Code block handling
        if line.startswith('```'):
            if not in_codeblock:
                in_codeblock = True
                code_lang = line[3:].strip()
                code_lines = []
                i += 1
                continue
            else:
                in_codeblock = False
                if not skip_codeblock_diagram:
                    # Output regular code block
                    p = doc.add_paragraph()
                    p.paragraph_format.left_indent = Inches(0.3)
                    p.paragraph_format.right_indent = Inches(0.3)
                    p.paragraph_format.space_before = Pt(6)
                    p.paragraph_format.space_after = Pt(6)
                    
                    # Background shading box using table or paragraph formatting
                    code_text = "\n".join(code_lines)
                    tbl = doc.add_table(rows=1, cols=1)
                    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
                    cell = tbl.cell(0, 0)
                    cell.width = Cm(15.5)
                    set_cell_background(cell, "F8FAFC")
                    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
                    
                    cp = cell.paragraphs[0]
                    cp.paragraph_format.space_after = Pt(0)
                    cp.paragraph_format.line_spacing = 1.15
                    crun = cp.add_run(code_text)
                    crun.font.name = 'Consolas'
                    crun.font.size = Pt(10)
                    crun.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
                    
                    # Space after table
                    sp = doc.add_paragraph()
                    sp.paragraph_format.space_before = Pt(0)
                    sp.paragraph_format.space_after = Pt(4)

                skip_codeblock_diagram = False
                i += 1
                continue

        if in_codeblock:
            code_lines.append(line)
            i += 1
            continue

        # Horizontal Rule
        if line.strip() in ['---', '***', '___']:
            i += 1
            continue

        # Headings
        if line.startswith('# '):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(18)
            p.paragraph_format.space_after = Pt(10)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(line[2:].strip())
            run.bold = True
            run.font.size = Pt(22)
            run.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A) # Deep Navy
            i += 1
            continue

        if line.startswith('## '):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(16)
            p.paragraph_format.space_after = Pt(8)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(line[3:].strip())
            run.bold = True
            run.font.size = Pt(16)
            run.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
            i += 1
            continue

        if line.startswith('### '):
            title_text = line[4:].strip()
            # Check if this heading is followed by a diagram
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(14)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(title_text)
            run.bold = True
            run.font.size = Pt(14)
            run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
            i += 1
            continue

        if line.startswith('#### '):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(line[5:].strip())
            run.bold = True
            run.font.size = Pt(13)
            run.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
            i += 1
            continue

        # Check for Diagram Captions & Insert High-Res Diagrams!
        matched_fig_key = None
        for fig_key, img_path in diagram_map.items():
            if fig_key in line:
                matched_fig_key = fig_key
                break

        if matched_fig_key:
            # Paragraph for image
            img_path = diagram_map[matched_fig_key]
            if os.path.exists(img_path):
                img_p = doc.add_paragraph()
                img_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                img_p.paragraph_format.space_before = Pt(12)
                img_p.paragraph_format.space_after = Pt(4)
                img_run = img_p.add_run()
                img_run.add_picture(img_path, width=Inches(5.8))

                # Caption paragraph
                cap_p = doc.add_paragraph()
                cap_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cap_p.paragraph_format.space_before = Pt(4)
                cap_p.paragraph_format.space_after = Pt(14)
                cap_p.paragraph_format.keep_with_next = False
                crun = cap_p.add_run(f"**{matched_fig_key}**")
                crun.italic = True
                crun.font.size = Pt(11)
                crun.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
                format_text_run(cap_p, line.replace(matched_fig_key, "").strip())

                skip_codeblock_diagram = True
                i += 1
                continue

        # Check for Table of Contents marker
        if "MỤC LỤC" in line and len(line) < 20:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(14)
            p.paragraph_format.space_after = Pt(6)
            run = p.add_run("MỤC LỤC")
            run.bold = True
            run.font.size = Pt(16)
            run.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
            
            # Insert Word TOC Field
            toc_p = doc.add_paragraph()
            toc_p.paragraph_format.space_after = Pt(14)
            add_toc_field(toc_p)
            i += 1
            continue

        # Blockquote
        if line.startswith('> '):
            tbl = doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            cell = tbl.cell(0, 0)
            cell.width = Cm(15.5)
            set_cell_background(cell, "F0F9FF") # Subtle Sky Blue
            set_cell_margins(cell, top=100, bottom=100, left=180, right=140)
            
            # Left border tick
            tcPr = cell._element.get_or_add_tcPr()
            tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:left w:val="single" w:sz="24" w:space="0" w:color="2563EB"/><w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/></w:tcBorders>')
            tcPr.append(tcBorders)

            cp = cell.paragraphs[0]
            cp.paragraph_format.space_after = Pt(0)
            cp.paragraph_format.line_spacing = 1.15
            run = cp.add_run(line[2:].strip())
            run.italic = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(0x1E, 0x40, 0xAF)

            sp = doc.add_paragraph()
            sp.paragraph_format.space_before = Pt(0)
            sp.paragraph_format.space_after = Pt(6)
            i += 1
            continue

        # Unordered list
        if line.startswith('- ') or line.startswith('* '):
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            format_text_run(p, line[2:].strip())
            i += 1
            continue

        # Ordered list (e.g. 1. , 2. )
        ord_match = re.match(r'^(\d+)\.\s+(.*)$', line)
        if ord_match:
            p = doc.add_paragraph(style='List Number')
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            format_text_run(p, ord_match.group(2).strip())
            i += 1
            continue

        # Markdown Table Parsing
        if line.startswith('|') and i + 1 < num_lines and lines[i+1].startswith('|') and '---' in lines[i+1]:
            table_lines = []
            while i < num_lines and lines[i].startswith('|'):
                table_lines.append(lines[i].strip())
                i += 1

            # Parse headers & rows
            headers = [c.strip() for c in table_lines[0].split('|')[1:-1]]
            rows_data = []
            for rline in table_lines[2:]:
                cols = [c.strip() for c in rline.split('|')[1:-1]]
                if cols:
                    rows_data.append(cols)

            # Create Table in docx
            tbl = doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_table_borders(tbl, color="CBD5E1", sz="4")

            # Header Row
            hdr_cells = tbl.rows[0].cells
            for idx, htext in enumerate(headers):
                hdr_cells[idx].text = htext
                set_cell_background(hdr_cells[idx], "1E3A8A") # Navy
                set_cell_margins(hdr_cells[idx], top=120, bottom=120, left=150, right=150)
                hp = hdr_cells[idx].paragraphs[0]
                hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in hp.runs:
                    r.font.bold = True
                    r.font.size = Pt(10.5)
                    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

            # Data Rows
            for r_idx, row in enumerate(rows_data):
                row_cells = tbl.rows[r_idx + 1].cells
                bg_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
                for c_idx, val in enumerate(row):
                    if c_idx < len(row_cells):
                        row_cells[c_idx].text = ""
                        cp = row_cells[c_idx].paragraphs[0]
                        cp.paragraph_format.space_before = Pt(2)
                        cp.paragraph_format.space_after = Pt(2)
                        cp.paragraph_format.line_spacing = 1.15
                        format_text_run(cp, val)
                        set_cell_background(row_cells[c_idx], bg_color)
                        set_cell_margins(row_cells[c_idx], top=100, bottom=100, left=150, right=150)

            # Space after table
            sp = doc.add_paragraph()
            sp.paragraph_format.space_before = Pt(0)
            sp.paragraph_format.space_after = Pt(6)
            continue

        # Regular Paragraph
        if line.strip():
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.15
            format_text_run(p, line.strip())
            i += 1
            continue

        i += 1

    doc.save(DOCX_FILE)
    print("Successfully built docx at:", DOCX_FILE)

if __name__ == "__main__":
    build_docx()
