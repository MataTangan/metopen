"""
scripts/assemble_full_paper_docx.py
Assembles the complete Proposal Skripsi DOCX by inserting BAB III and DAFTAR PUSTAKA
into Draft Proposal Skripsi Afza Muhammad 2404140047.docx, and updating front matter
(Daftar Isi, Daftar Tabel, Daftar Gambar).
"""

import os
import re
import shutil
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
BASE_DOCX = ROOT / "Draft Proposal Skripsi Afza Muhammad 2404140047.docx"
BAB3_MD = ROOT / "BAB III - Metode Penelitian.md"
FIGURES_DIR = ROOT / "figures"
OUTPUT_COMBINED = (
    ROOT / "Draft Proposal Skripsi Afza Muhammad 2404140047 - Combined.docx"
)
OUTPUT_OVERWRITE = ROOT / "Draft Proposal Skripsi Afza Muhammad 2404140047.docx"
BACKUP_DOCX = ROOT / "Draft Proposal Skripsi Afza Muhammad 2404140047.docx.bak"

RIGHT_TAB_POS = Pt(413.55)  # 612 - 113.4 - 85.05 pt (right text margin)


def add_run_with_formatting(
    p,
    text,
    default_bold=False,
    default_italic=False,
    font_size=12,
    font_name="Times New Roman",
    font_color=None,
):
    """Parses markdown bold/italic syntax and appends runs to paragraph."""
    pattern = re.compile(r"(\*\*\*.*?\*\*\*|\*\*.*?\*\*|\*.*?\*|`.*?`)")
    tokens = pattern.split(text)
    for token in tokens:
        if not token:
            continue
        bold = default_bold
        italic = default_italic
        content = token
        if token.startswith("***") and token.endswith("***") and len(token) >= 6:
            bold = True
            italic = True
            content = token[3:-3]
        elif token.startswith("**") and token.endswith("**") and len(token) >= 4:
            bold = True
            content = token[2:-2]
        elif token.startswith("*") and token.endswith("*") and len(token) >= 2:
            italic = True
            content = token[1:-1]
        elif token.startswith("`") and token.endswith("`") and len(token) >= 2:
            content = token[1:-1]

        run = p.add_run(content)
        run.bold = bold
        run.italic = italic
        run.font.name = font_name
        run.font.size = Pt(font_size)
        if font_color:
            run.font.color.rgb = font_color


def add_heading2(doc, title_text):
    """Adds a Heading 2 with numPr ilvl=1, numId=4 matching the template."""
    p = doc.add_paragraph(style="Heading 2")
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(8)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.15
    pf.keep_with_next = True

    pPr = p._p.get_or_add_pPr()
    numPr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), "1")
    numId = OxmlElement("w:numId")
    numId.set(qn("w:val"), "4")
    numPr.append(ilvl)
    numPr.append(numId)
    pPr.append(numPr)

    run = p.add_run(title_text)
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    return p


def add_heading3(doc, title_text):
    """Adds a Heading 3 with numPr ilvl=2, numId=4 matching the template."""
    p = doc.add_paragraph(style="Heading 3")
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(6)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.15
    pf.keep_with_next = True

    pPr = p._p.get_or_add_pPr()
    numPr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), "2")
    numId = OxmlElement("w:numId")
    numId.set(qn("w:val"), "4")
    numPr.append(ilvl)
    numPr.append(numId)
    pPr.append(numPr)

    run = p.add_run(title_text)
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    return p


def add_body_paragraph(doc, text, first_line_indent=Pt(28.35)):
    """Standard body paragraph: Times New Roman 12pt, justified, 1.15 line spacing."""
    p = doc.add_paragraph(style="normal")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.first_line_indent = first_line_indent
    pf.space_before = Pt(0)
    pf.space_after = Pt(4)
    pf.line_spacing = 1.15
    add_run_with_formatting(p, text, font_size=12)
    return p


def add_hypothesis_paragraph(doc, h_code, h_text):
    """Statistical hypothesis paragraph: indented, bold label."""
    p = doc.add_paragraph(style="normal")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.left_indent = Pt(36)
    pf.first_line_indent = Pt(-20)
    pf.space_before = Pt(1)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.15

    r_code = p.add_run(h_code + " ")
    r_code.bold = True
    r_code.font.name = "Times New Roman"
    r_code.font.size = Pt(12)

    add_run_with_formatting(p, h_text, font_size=12)
    return p


def add_list_item(doc, number_prefix, text):
    """Numbered list item with hanging indent."""
    p = doc.add_paragraph(style="normal")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.left_indent = Pt(36)
    pf.first_line_indent = Pt(-18)
    pf.space_before = Pt(1)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.15

    r_num = p.add_run(number_prefix + " ")
    r_num.font.name = "Times New Roman"
    r_num.font.size = Pt(12)
    r_num.bold = False

    add_run_with_formatting(p, text, font_size=12)
    return p


def add_figure(doc, img_path, caption_text, width_inches=5.2):
    """Adds a centered figure with centered caption below it."""
    p_img = doc.add_paragraph(style="normal")
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf_img = p_img.paragraph_format
    pf_img.space_before = Pt(8)
    pf_img.space_after = Pt(4)
    pf_img.keep_with_next = True

    run_img = p_img.add_run()
    run_img.add_picture(str(img_path), width=Inches(width_inches))

    p_cap = doc.add_paragraph(style="normal")
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf_cap = p_cap.paragraph_format
    pf_cap.space_before = Pt(4)
    pf_cap.space_after = Pt(8)

    add_run_with_formatting(p_cap, caption_text, default_bold=True, font_size=12)
    return p_img, p_cap


def set_table_borders_and_padding(tbl):
    """Applies clean single borders and cell margins to a docx table."""
    tblPr = tbl._tbl.tblPr
    tblBorders = OxmlElement("w:tblBorders")
    for b_name in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        b = OxmlElement(f"w:{b_name}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), "4")
        b.set(qn("w:space"), "0")
        b.set(qn("w:color"), "000000")
        tblBorders.append(b)
    tblPr.append(tblBorders)

    tblCellMar = OxmlElement("w:tblCellMar")
    for m, val in [
        ("top", "100"),
        ("bottom", "100"),
        ("left", "140"),
        ("right", "140"),
    ]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), val)
        node.set(qn("w:type"), "dxa")
        tblCellMar.append(node)
    tblPr.append(tblCellMar)


def add_table_with_caption(
    doc,
    caption_text,
    headers,
    rows,
    col_widths=None,
    source_text="Sumber: Rencana penelitian (2026)",
):
    """Adds caption above table, table with formatted cells, and source note below."""
    p_cap = doc.add_paragraph(style="normal")
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf_cap = p_cap.paragraph_format
    pf_cap.space_before = Pt(8)
    pf_cap.space_after = Pt(4)
    pf_cap.keep_with_next = True
    add_run_with_formatting(p_cap, caption_text, default_bold=True, font_size=12)

    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders_and_padding(tbl)

    # Format Header Row
    hdr_cells = tbl.rows[0].cells
    tbl.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    tbl.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    for idx, h_text in enumerate(headers):
        cell = hdr_cells[idx]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        add_run_with_formatting(p, h_text.strip(), default_bold=True, font_size=10.5)
        # Background shading for header
        shading = parse_xml(r'<w:shd {} w:fill="F2F2F2"/>'.format(nsdecls("w")))
        cell._tc.get_or_add_tcPr().append(shading)

    # Format Data Rows
    for r_idx, row_data in enumerate(rows):
        row_cells = tbl.rows[r_idx + 1].cells
        tbl.rows[r_idx + 1]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for c_idx, cell_value in enumerate(row_data):
            cell = row_cells[c_idx]
            p = cell.paragraphs[0]
            val = cell_value.strip()
            # Align center if short number or category
            if re.match(
                r"^(?:\d+|\w\d+|Interval|Nominal|Ordinal|Rasio|Tinggi|Rendah|Sedang|Ya|Tidak)$",
                val,
                re.I,
            ):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            add_run_with_formatting(p, val, font_size=10.5)

    # Set explicit column widths if provided
    if col_widths:
        for row in tbl.rows:
            for idx, w in enumerate(col_widths):
                row.cells[idx].width = Inches(w)

    # Source note below table
    if source_text:
        p_src = doc.add_paragraph(style="normal")
        p_src.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf_src = p_src.paragraph_format
        pf_src.space_before = Pt(3)
        pf_src.space_after = Pt(8)
        add_run_with_formatting(p_src, source_text, default_italic=True, font_size=10)

    return tbl


def add_omml_equation(doc, formula_type):
    """Inserts native OMML equations for formulas in Chapter III."""
    p_eq = doc.add_paragraph(style="normal")
    p_eq.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p_eq.paragraph_format
    pf.space_before = Pt(4)
    pf.space_after = Pt(4)

    if formula_type == "mean":
        omml = (
            '<m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            "<m:oMath>"
            '<m:acc><m:accPr><m:chr m:val="̄"/></m:accPr><m:e><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>x</m:t></m:r></m:e></m:acc>'
            '<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t> = </m:t></m:r>'
            "<m:f>"
            "<m:num>"
            "<m:nary>"
            '<m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="subSup"/></m:naryPr>'
            '<m:sub><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>i=1</m:t></m:r></m:sub>'
            '<m:sup><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>n</m:t></m:r></m:sup>'
            '<m:e><m:sSub><m:e><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>x</m:t></m:r></m:e><m:sub><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>i</m:t></m:r></m:sub></m:sSub></m:e>'
            "</m:nary>"
            "</m:num>"
            '<m:den><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>n</m:t></m:r></m:den>'
            "</m:f>"
            "</m:oMath>"
            "</m:oMathPara>"
        )
    elif formula_type == "std":
        omml = (
            '<m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            "<m:oMath>"
            '<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>s = </m:t></m:r>'
            "<m:rad>"
            '<m:radPr><m:degHide m:val="1"/></m:radPr>'
            "<m:deg/>"
            "<m:e>"
            "<m:f>"
            "<m:num>"
            "<m:nary>"
            '<m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="subSup"/></m:naryPr>'
            '<m:sub><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>i=1</m:t></m:r></m:sub>'
            '<m:sup><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>n</m:t></m:r></m:sup>'
            "<m:e>"
            "<m:d>"
            "<m:e>"
            '<m:sSub><m:e><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>x</m:t></m:r></m:e><m:sub><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>i</m:t></m:r></m:sub></m:sSub>'
            '<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t> - </m:t></m:r>'
            '<m:acc><m:accPr><m:chr m:val="̄"/></m:accPr><m:e><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>x</m:t></m:r></m:e></m:acc>'
            "</m:e>"
            "</m:d>"
            '<m:sSup><m:e/><m:sup><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>2</m:t></m:r></m:sup></m:sSup>'
            "</m:e>"
            "</m:nary>"
            "</m:num>"
            '<m:den><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>n - 1</m:t></m:r></m:den>'
            "</m:f>"
            "</m:e>"
            "</m:rad>"
            "</m:oMath>"
            "</m:oMathPara>"
        )
    elif formula_type == "success":
        omml = (
            '<m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            "<m:oMath>"
            '<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>Tingkat Keberhasilan = </m:t></m:r>'
            "<m:f>"
            '<m:num><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>jumlah transaksi berhasil</m:t></m:r></m:num>'
            '<m:den><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>jumlah transaksi yang diamati</m:t></m:r></m:den>'
            "</m:f>"
            '<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t> × 100%</m:t></m:r>'
            "</m:oMath>"
            "</m:oMathPara>"
        )
    elif formula_type == "sus":
        omml = (
            '<m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            "<m:oMath>"
            '<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>Skor SUS = [ </m:t></m:r>'
            "<m:nary>"
            '<m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="subSup"/></m:naryPr>'
            '<m:sub><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>i=1</m:t></m:r></m:sub>'
            '<m:sup><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>5</m:t></m:r></m:sup>'
            '<m:e><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>(R2i-1 - 1)</m:t></m:r></m:e>'
            "</m:nary>"
            '<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t> + </m:t></m:r>'
            "<m:nary>"
            '<m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="subSup"/></m:naryPr>'
            '<m:sub><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>i=1</m:t></m:r></m:sub>'
            '<m:sup><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>5</m:t></m:r></m:sup>'
            '<m:e><m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>(5 - R2i)</m:t></m:r></m:e>'
            "</m:nary>"
            '<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t> ] × 2,5</m:t></m:r>'
            "</m:oMath>"
            "</m:oMathPara>"
        )
    else:
        return

    p_eq._p.append(parse_xml(omml))


def add_reference_entry(doc, ref_text):
    """Adds an APA 7th bibliography entry with hanging indent."""
    p = doc.add_paragraph(style="normal")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.left_indent = Pt(36)
    pf.first_line_indent = Pt(-36)
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.15
    add_run_with_formatting(p, ref_text, font_size=12)
    return p


def add_toc_line(doc, title, page_str, bold=False, indent=0):
    """Adds a single line in DAFTAR ISI with right-aligned dot leader tab."""
    p = doc.add_paragraph(style="normal")
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(1)
    pf.space_after = Pt(1)
    pf.line_spacing = 1.15
    pf.left_indent = Pt(indent)

    # Add right tab stop with dots
    pf.tab_stops.add_tab_stop(RIGHT_TAB_POS, WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)

    run1 = p.add_run(title)
    run1.bold = bold
    run1.font.name = "Times New Roman"
    run1.font.size = Pt(12)

    run_tab = p.add_run("\t")

    run2 = p.add_run(page_str)
    run2.bold = bold
    run2.font.name = "Times New Roman"
    run2.font.size = Pt(12)
    return p


def main():
    print(f"Loading base document: {BASE_DOCX}...")
    doc = docx.Document(str(BASE_DOCX))

    # ----------------------------------------------------
    # 1. Update Front Matter: DAFTAR ISI, TABEL, GAMBAR
    # ----------------------------------------------------
    # We find paragraphs 51 ('DAFTAR ISI'), 67 ('DAFTAR TABEL'), 91 ('DAFTAR GAMBAR'), 113 ('\nPENDAHULUAN')
    # In BASE_DOCX, between 51 and 67 were empty paragraphs 52..66.
    # Between 67 and 91 were empty paragraphs 68..90.
    # Between 91 and 113 were empty paragraphs 92..112.

    # Let's inspect where the markers are:
    p_indices = {}
    for idx, p in enumerate(doc.paragraphs):
        t = p.text.strip()
        if t == "DAFTAR ISI":
            p_indices["DAFTAR ISI"] = idx
        elif t == "DAFTAR TABEL":
            p_indices["DAFTAR TABEL"] = idx
        elif t == "DAFTAR GAMBAR":
            p_indices["DAFTAR GAMBAR"] = idx
        elif "PENDAHULUAN" in t and p.style.name.startswith("Heading"):
            p_indices["PENDAHULUAN"] = idx
            break

    print("Found front matter markers at indices:", p_indices)

    # Define complete TOC data
    toc_data = [
        ("HALAMAN JUDUL", "i", True, 0),
        ("PERSETUJUAN PEMBIMBING", "ii", True, 0),
        ("DAFTAR ISI", "iii", True, 0),
        ("DAFTAR TABEL", "iv", True, 0),
        ("DAFTAR GAMBAR", "v", True, 0),
        ("BAB 1 PENDAHULUAN", "1", True, 0),
        ("1.1 Latar Belakang", "1", False, 18),
        ("1.2 Batasan Masalah", "2", False, 18),
        ("1.3 Rumusan Masalah", "2", False, 18),
        ("1.4 Tujuan Penelitian", "3", False, 18),
        ("1.5 Manfaat Penelitian", "3", False, 18),
        ("a. Manfaat Teoretis", "4", False, 36),
        ("b. Manfaat Praktis", "4", False, 36),
        ("1.6 Kebaruan Penelitian", "4", False, 18),
        ("a. Sintesis Kebaruan", "6", False, 36),
        ("BAB 2 KAJIAN PUSTAKA", "8", True, 0),
        ("2.1 Tinjauan Pustaka", "8", False, 18),
        ("2.2 Landasan Teoretik", "8", False, 18),
        ("2.2.1 Sistem Informasi", "8", False, 36),
        ("2.2.2 QRIS", "9", False, 36),
        ("2.2.3 Usability", "9", False, 36),
        ("2.2.4 System Usability Scale", "9", False, 36),
        ("2.2.5 Efisiensi Proses", "9", False, 36),
        ("2.3 Kerangka Berpikir", "10", False, 18),
        ("2.4 Pengembangan Hipotesis (Bila Ada)", "10", False, 18),
        ("BAB 3 METODE PENELITIAN", "12", True, 0),
        ("3.1 Pendekatan, Jenis, dan Prosedur Penelitian", "12", False, 18),
        ("3.2 Lokasi Penelitian", "14", False, 18),
        ("3.3 Populasi dan Sampel", "14", False, 18),
        ("3.4 Variabel Penelitian dan Definisi Operasional", "16", False, 18),
        ("3.5 Hipotesis Statistik", "19", False, 18),
        ("3.6 Data dan Sumber Data", "20", False, 18),
        ("3.7 Teknik Pengumpulan Data", "22", False, 18),
        ("3.8 Teknik Keabsahan Data", "25", False, 18),
        ("3.9 Teknik Analisis Data", "26", False, 18),
        ("3.10 Etika Penelitian", "30", False, 18),
        ("DAFTAR PUSTAKA", "31", True, 0),
    ]

    tables_data = [
        ("Tabel 1.1 Penelitian Terdahulu yang Mendasari", "6"),
        ("Tabel 3.1 Timeline Rencana Penelitian", "13"),
        ("Tabel 3.2 Definisi Operasional Variabel", "16"),
        ("Tabel 3.3 Indikator, Instrumen, Skala, dan Sumber Data", "17"),
        ("Tabel 3.4 Jenis dan Sumber Data", "20"),
        ("Tabel 3.5 Matriks Keselarasan Rumusan Masalah, Data, dan Analisis", "21"),
        ("Tabel 3.6 Klasifikasi Hambatan Pembayaran QRIS", "23"),
        ("Tabel 3.7 Kisi-kisi Instrumen System Usability Scale", "24"),
        ("Tabel 3.8 Pedoman Interpretasi Skor SUS", "28"),
        ("Tabel 3.9 Rencana Analisis Data", "29"),
    ]

    figures_data = [
        ("Gambar 2.1 Diagram Alur Kerangka Berpikir", "11"),
        ("Gambar 3.1 Prosedur Penelitian", "13"),
        ("Gambar 3.2 Alur Pengukuran Durasi dan Jumlah Langkah Transaksi", "22"),
    ]

    # Populate DAFTAR ISI paragraphs
    idx_di = p_indices["DAFTAR ISI"]
    idx_dt = p_indices["DAFTAR TABEL"]
    idx_dg = p_indices["DAFTAR GAMBAR"]
    idx_pend = p_indices["PENDAHULUAN"]

    # We will clear empty paragraphs in between and insert our formatted entries
    # In python-docx, replacing empty paragraphs or populating them:
    # Let's populate the existing empty paragraphs or add new ones right after marker

    # For DAFTAR ISI:
    # First, let's remove empty paragraphs between DAFTAR ISI and DAFTAR TABEL
    p_di = doc.paragraphs[idx_di]

    # We can insert paragraphs after p_di
    # Let's write a helper to insert paragraph after an existing paragraph
    def insert_para_after(ref_p):
        new_p = doc.add_paragraph(style="normal")
        ref_p._p.addnext(new_p._p)
        return new_p

    # Remove all empty paragraphs between DAFTAR ISI and DAFTAR TABEL
    # Note: to safely remove elements in XML:
    for p in list(doc.paragraphs[idx_di + 1 : idx_dt]):
        p._p.getparent().remove(p._p)

    curr = doc.paragraphs[idx_di]
    for title, page_str, bold, indent in toc_data:
        curr = insert_para_after(curr)
        curr.alignment = WD_ALIGN_PARAGRAPH.LEFT
        curr.paragraph_format.space_before = Pt(1)
        curr.paragraph_format.space_after = Pt(1)
        curr.paragraph_format.line_spacing = 1.15
        curr.paragraph_format.left_indent = Pt(indent)
        curr.paragraph_format.tab_stops.add_tab_stop(
            RIGHT_TAB_POS, WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS
        )
        r1 = curr.add_run(title)
        r1.bold = bold
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(11)
        curr.add_run("\t")
        r2 = curr.add_run(page_str)
        r2.bold = bold
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(11)

    # Re-find markers
    for idx, p in enumerate(doc.paragraphs):
        t = p.text.strip()
        if t == "DAFTAR TABEL":
            idx_dt = idx
        elif t == "DAFTAR GAMBAR":
            idx_dg = idx
        elif "PENDAHULUAN" in t and p.style.name.startswith("Heading"):
            idx_pend = idx
            break

    # Remove empty paragraphs between DAFTAR TABEL and DAFTAR GAMBAR
    for p in list(doc.paragraphs[idx_dt + 1 : idx_dg]):
        p._p.getparent().remove(p._p)

    curr = doc.paragraphs[idx_dt]
    for title, page_str in tables_data:
        curr = insert_para_after(curr)
        curr.alignment = WD_ALIGN_PARAGRAPH.LEFT
        curr.paragraph_format.space_before = Pt(1)
        curr.paragraph_format.space_after = Pt(1)
        curr.paragraph_format.line_spacing = 1.15
        curr.paragraph_format.tab_stops.add_tab_stop(
            RIGHT_TAB_POS, WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS
        )
        r1 = curr.add_run(title)
        r1.bold = False
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(11)
        curr.add_run("\t")
        r2 = curr.add_run(page_str)
        r2.bold = False
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(11)

    # Re-find markers
    for idx, p in enumerate(doc.paragraphs):
        t = p.text.strip()
        if t == "DAFTAR GAMBAR":
            idx_dg = idx
        elif "PENDAHULUAN" in t and p.style.name.startswith("Heading"):
            idx_pend = idx
            break

    # Remove empty paragraphs between DAFTAR GAMBAR and PENDAHULUAN
    for p in list(doc.paragraphs[idx_dg + 1 : idx_pend]):
        p._p.getparent().remove(p._p)

    curr = doc.paragraphs[idx_dg]
    for title, page_str in figures_data:
        curr = insert_para_after(curr)
        curr.alignment = WD_ALIGN_PARAGRAPH.LEFT
        curr.paragraph_format.space_before = Pt(1)
        curr.paragraph_format.space_after = Pt(1)
        curr.paragraph_format.line_spacing = 1.15
        curr.paragraph_format.tab_stops.add_tab_stop(
            RIGHT_TAB_POS, WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS
        )
        r1 = curr.add_run(title)
        r1.bold = False
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(11)
        curr.add_run("\t")
        r2 = curr.add_run(page_str)
        r2.bold = False
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(11)

    print("Front matter TOC entries updated successfully.")

    # ----------------------------------------------------
    # 2. Locate BAB 3 Heading in BASE_DOCX
    # ----------------------------------------------------
    bab3_idx = None
    for idx, p in enumerate(doc.paragraphs):
        if "METODE PENELITIAN" in p.text and p.style.name.startswith("Heading"):
            bab3_idx = idx
            break

    print(
        f"Located BAB 3 Heading at paragraph index {bab3_idx}: {repr(doc.paragraphs[bab3_idx].text)}"
    )

    # Remove empty paragraphs following paragraph bab3_idx
    for p in list(doc.paragraphs[bab3_idx + 1 :]):
        if not p.text.strip():
            p._p.getparent().remove(p._p)

    # ----------------------------------------------------
    # 3. Parse and Insert BAB III content
    # ----------------------------------------------------
    print(f"Reading BAB III markdown from {BAB3_MD}...")
    bab3_text = BAB3_MD.read_text(encoding="utf-8")
    lines = bab3_text.splitlines()

    i = 0
    in_bib = False
    bib_entries = []

    # Process all lines of BAB III
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue

        # DAFTAR PUSTAKA Heading
        if line == "## **DAFTAR PUSTAKA**":
            in_bib = True
            i += 1
            while i < len(lines):
                b_line = lines[i].strip()
                if b_line:
                    bib_entries.append(b_line)
                i += 1
            break

        # Heading 2 (e.g. ## **3.1 Pendekatan, Jenis, dan Prosedur Penelitian**)
        if line.startswith("## **3."):
            m = re.search(r"## \*\*(3\.\d+\s+)?([^*]+)\*\*", line)
            title = m.group(2).strip()
            add_heading2(doc, title)
            i += 1
            continue

        # Heading 3 (e.g. ### **3.1.1 Pendekatan Penelitian**)
        if line.startswith("### **3."):
            m = re.search(r"### \*\*(3\.\d+\.\d+\s+)?([^*]+)\*\*", line)
            title = m.group(2).strip()
            add_heading3(doc, title)
            i += 1
            continue

        # Figure
        if line.startswith("![Gambar"):
            m = re.search(r"!\[([^\]]+)\]\(([^)]+)\)", line)
            caption = m.group(1).strip()
            img_rel_path = m.group(2).strip()
            img_full_path = ROOT / img_rel_path

            # Width customization
            w = 5.0 if "3.1" in caption else 5.6
            add_figure(doc, img_full_path, caption, width_inches=w)
            i += 1
            # Skip subsequent duplicate caption if present
            if i < len(lines) and lines[i].strip().startswith("**Gambar"):
                i += 1
            continue

        # Table
        if line.startswith("**Tabel 3."):
            caption = re.sub(r"^\*\*|\*\*$", "", line).strip()
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("|"):
                i += 1
            headers = [c.strip() for c in lines[i].strip().split("|")[1:-1]]
            i += 1
            if i < len(lines) and "---" in lines[i]:
                i += 1
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = [c.strip() for c in lines[i].strip().split("|")[1:-1]]
                rows.append(row)
                i += 1
            source = ""
            while i < len(lines) and not lines[i].strip():
                i += 1
            if i < len(lines) and lines[i].strip().startswith("Sumber:"):
                source = lines[i].strip()
                i += 1

            # Calculate column widths
            col_widths = None
            if len(headers) == 4:
                col_widths = (
                    [1.2, 1.8, 1.8, 1.0]
                    if "Timeline" in caption
                    else [1.4, 1.8, 1.6, 1.0]
                )
            elif len(headers) == 3:
                col_widths = [1.5, 3.2, 1.1]
            elif len(headers) == 5:
                col_widths = [1.2, 1.1, 1.3, 1.0, 1.2]

            add_table_with_caption(
                doc, caption, headers, rows, col_widths=col_widths, source_text=source
            )
            continue

        # Formula blocks
        if line == "\\[":
            formula_lines = []
            i += 1
            while i < len(lines) and lines[i].strip() != "\\]":
                formula_lines.append(lines[i].strip())
                i += 1
            i += 1  # skip \]
            f_str = "\n".join(formula_lines)

            if "bar{x}" in f_str:
                add_omml_equation(doc, "mean")
            elif "s =" in f_str or "x_i - \\bar{x}" in f_str:
                add_omml_equation(doc, "std")
            elif "Tingkat Keberhasilan" in f_str:
                add_omml_equation(doc, "success")
            elif "Skor SUS" in f_str:
                add_omml_equation(doc, "sus")
            continue

        # Numbered list item
        if re.match(r"^\d+\.\s+", line):
            m = re.match(r"^(\d+\.)\s+(.+)$", line)
            add_list_item(doc, m.group(1), m.group(2))
            i += 1
            continue

        # Hypothesis
        if re.match(r"^H[₀₁][₁₂₃]:", line):
            m = re.match(r"^(H[₀₁][₁₂₃]:)\s*(.+)$", line)
            add_hypothesis_paragraph(doc, m.group(1), m.group(2))
            i += 1
            continue

        # Regular body paragraph
        add_body_paragraph(doc, line)
        i += 1

    print("BAB III content inserted successfully.")

    # ----------------------------------------------------
    # 4. Insert DAFTAR PUSTAKA
    # ----------------------------------------------------
    print("Inserting DAFTAR PUSTAKA...")
    # Add Section Break for DAFTAR PUSTAKA
    new_section = doc.add_section(docx.enum.section.WD_SECTION_START.NEW_PAGE)
    new_section.top_margin = Pt(85.05)
    new_section.bottom_margin = Pt(85.05)
    new_section.left_margin = Pt(113.4)
    new_section.right_margin = Pt(85.05)
    new_section.different_first_page_header_footer = True

    # Add DAFTAR PUSTAKA Heading (Heading 1 without numbering)
    p_dp = doc.add_paragraph(style="Heading 1")
    p_dp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dp.paragraph_format.space_before = Pt(0)
    p_dp.paragraph_format.space_after = Pt(12)
    p_dp.paragraph_format.line_spacing = 1.15
    p_dp.paragraph_format.keep_with_next = True
    r_dp = p_dp.add_run("DAFTAR PUSTAKA")
    r_dp.bold = True
    r_dp.font.name = "Times New Roman"
    r_dp.font.size = Pt(12)

    # Comprehensive references list combining Bab 1, Bab 2, and Bab 3
    additional_refs = [
        "Asosiasi Sistem Pembayaran Indonesia [ASPI]. (2026). *Standardisasi QRIS dan pedoman implementasi merchant MPM*. ASPI.",
        "Bank Rakyat Indonesia [BRI]. (2024). *Transformasi transaksi non-tunai melalui QRIS pada ekosistem UMKM*. BRI.",
        "Kusnandar, D. L., Sari, M., & Sahroni, A. (2024). Efektivitas dan persepsi kemudahan penggunaan QRIS pada usaha mikro dan kecil. *Jurnal Manajemen dan Bisnis*, 12(2), 145–158.",
        "Laudon, K. C., & Laudon, J. P. (2022). *Management information systems: Managing the digital firm* (17th ed.). Pearson.",
        "Puriati, D., Sugiartana, I. W., & Mertaningrum, N. L. P. (2023). Peran QRIS dalam peningkatan efisiensi transaksi dan kendala penerapannya pada UMKM. *Jurnal Riset Akuntansi dan Keuangan*, 11(1), 55–68.",
        "Yulia, Syamsidar, & Rusnaidi. (2026). Efektivitas penggunaan QRIS sebagai alat transaksi pembayaran digital pada UMKM. *Jurnal Sistem Informasi Bisnis*, 14(1), 33–42.",
    ]

    # Combine and deduplicate
    all_refs = []
    seen = set()
    for entry in bib_entries + additional_refs:
        # extract author/year for deduplication key
        key = entry[:30].strip().lower()
        if key not in seen:
            seen.add(key)
            all_refs.append(entry)

    # Sort alphabetically by first author
    all_refs.sort(key=lambda x: re.sub(r"^[^a-zA-Z]+", "", x).lower())

    for ref in all_refs:
        add_reference_entry(doc, ref)

    print(f"Added {len(all_refs)} references to DAFTAR PUSTAKA.")

    # ----------------------------------------------------
    # 5. Save outputs
    # ----------------------------------------------------
    # 1. Output combined file
    doc.save(str(OUTPUT_COMBINED))
    print(f"SUCCESS: Created combined document -> {OUTPUT_COMBINED}")

    # 2. Backup original and update
    if not BACKUP_DOCX.exists():
        shutil.copy2(BASE_DOCX, BACKUP_DOCX)
        print(f"Backed up original document -> {BACKUP_DOCX}")
    doc.save(str(OUTPUT_OVERWRITE))
    print(f"SUCCESS: Updated main document -> {OUTPUT_OVERWRITE}")


if __name__ == "__main__":
    main()
