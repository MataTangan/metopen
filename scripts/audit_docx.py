from pathlib import Path

import docx

ROOT = Path(__file__).resolve().parent.parent
DOCX_PATH = ROOT / "Draft Proposal Skripsi Afza Muhammad 2404140047 - Combined.docx"

doc = docx.Document(str(DOCX_PATH))

print("=== DOCX AUDIT SUMMARY ===")
print("File:", DOCX_PATH.name)
print("File size (bytes):", DOCX_PATH.stat().st_size)
print("Paragraphs count:", len(doc.paragraphs))
print("Tables count:", len(doc.tables))
print("Sections count:", len(doc.sections))

# Check images
images = [rel.target_ref for rel in doc.part.rels.values() if "image" in rel.target_ref]
print(f"Images count: {len(images)}")
for im in images:
    print("  Image rel:", im)

# Check all tables
print("\n=== TABLES AUDIT ===")
for idx, tbl in enumerate(doc.tables):
    rows = len(tbl.rows)
    cols = len(tbl.columns)
    header = [c.text.replace("\n", " ").strip() for c in tbl.rows[0].cells]
    print(f"Table {idx + 1}: {rows} rows x {cols} cols | Header: {header[:3]}...")

# Check major headings
print("\n=== MAJOR HEADINGS AUDIT ===")
for idx, p in enumerate(doc.paragraphs):
    if p.style.name.startswith("Heading") or p.text.strip().startswith(
        ("BAB", "HALAMAN", "PERSETUJUAN", "DAFTAR")
    ):
        num_pr = p._p.xpath("./w:pPr/w:numPr")
        ilvl = num_pr[0].xpath("./w:ilvl/@w:val")[0] if num_pr else None
        print(f"P{idx:3d} [{p.style.name}] (ilvl={ilvl}): {repr(p.text[:65])}")

# Check equations
print("\n=== EQUATIONS AUDIT ===")
eq_count = 0
for idx, p in enumerate(doc.paragraphs):
    if p._p.xpath(".//m:oMath|.//m:oMathPara"):
        eq_count += 1
        print(
            f"Equation {eq_count} at P{idx}: tag={p._p.xpath('.//m:oMath|.//m:oMathPara')[0].tag}"
        )

# Check bibliography
print("\n=== BIBLIOGRAPHY AUDIT ===")
dp_idx = None
for idx, p in enumerate(doc.paragraphs):
    if p.text.strip() == "DAFTAR PUSTAKA":
        dp_idx = idx
        break
print(f"DAFTAR PUSTAKA Heading at P{dp_idx}")
bib_paras = doc.paragraphs[dp_idx + 1 :]
print(f"Total bibliography entries: {len(bib_paras)}")
for i, p in enumerate(bib_paras[:5]):
    print(f"  [{i + 1}] {p.text[:80]}...")
print("  ...")
for i, p in enumerate(bib_paras[-3:], len(bib_paras) - 2):
    print(f"  [{i}] {p.text[:80]}...")

print("\nAudit completed.")
