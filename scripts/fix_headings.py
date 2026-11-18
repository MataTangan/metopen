"""Normalize heading numbering, indentation, alignment and spacing in the proposal .docx.

Flattens the inherited Word list numbering into literal text and applies one
indent ladder:
    BAB  -> centered, indent 0
    x.y  -> left, indent 0
    x.y.z-> left, indent 1.25 cm (709 twips)

Content is never changed: no paragraph is added, removed or reworded.
"""

import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Draft Proposal Skripsi Afza Muhammad 2404140047 - Combined (Repaired).docx"
DST = ROOT / "Draft Proposal Skripsi Afza Muhammad 2404140047 - Combined (Aligned).docx"

PARA_RE = re.compile(r"<w:p\b[^>]*>.*?</w:p>", re.S)
PPR_RE = re.compile(r"<w:pPr>.*?</w:pPr>", re.S)
T_RE = re.compile(r"<w:t[^>]*>(.*?)</w:t>", re.S)
RUN_RE = re.compile(r"<w:r\b[^>]*>.*?</w:r>", re.S)
RPR_RE = re.compile(r"<w:rPr>.*?</w:rPr>", re.S)

SPACING = {
    "Heading1": '<w:spacing w:before="0" w:after="240" w:line="240" w:lineRule="auto"/>',
    "Heading2": '<w:spacing w:before="240" w:after="120" w:line="240" w:lineRule="auto"/>',
    "Heading3": '<w:spacing w:before="200" w:after="80" w:line="240" w:lineRule="auto"/>',
}
IND = {
    "Heading1": '<w:ind w:left="0" w:right="0" w:firstLine="0"/>',
    "Heading2": '<w:ind w:left="0" w:right="0" w:firstLine="0"/>',
    "Heading3": '<w:ind w:left="709" w:right="0" w:firstLine="0"/>',
}
JC = {"Heading1": '<w:jc w:val="center"/>', "Heading2": '<w:jc w:val="left"/>', "Heading3": '<w:jc w:val="left"/>'}

PROSE_STARTS = (
    "Penelitian ini diharapkan memberikan kontribusi",
)

counters = {"bab": 0, "sub": 0, "subsub": 0}
report = []


def text_of(p):
    return "".join(T_RE.findall(p))


def build_ppr(style, num_removed, ppr, extra_runs=""):
    keep = []
    for tag in ("keepNext", "keepLines", "pageBreakBefore", "widowControl"):
        m = re.search(r"<w:%s\b[^>]*/>" % tag, ppr)
        if m:
            keep.append(m.group(0))
    sect = re.search(r"<w:sectPr\b.*?</w:sectPr>", ppr, re.S)
    rpr = RPR_RE.search(ppr)
    parts = ['<w:pStyle w:val="%s"/>' % style] + keep
    parts += [SPACING[style], IND[style], JC[style]]
    if rpr:
        parts.append(rpr.group(0))
    if sect:
        parts.append(sect.group(0))
    return "<w:pPr>" + "".join(parts) + "</w:pPr>"


def process(p):
    ppr_m = PPR_RE.search(p)
    ppr = ppr_m.group(0) if ppr_m else ""
    style_m = re.search(r'<w:pStyle w:val="(Heading[0-9])"', ppr)
    style = style_m.group(1) if style_m else None
    text = text_of(p)

    # Body prose that was mistakenly styled as a heading -> normal body paragraph.
    if style == "Heading3" and text.strip().startswith(PROSE_STARTS):
        body = p[ppr_m.end():] if ppr_m else p[p.index(">") + 1:]
        new_ppr = ('<w:pPr><w:spacing w:after="80" w:line="360" w:lineRule="auto"/>'
                   '<w:ind w:firstLine="567"/><w:jc w:val="both"/></w:pPr>')
        report.append(("prose", text[:60]))
        return p[: ppr_m.start()] + new_ppr + body

    if not style:
        return p

    ilvl = re.search(r'<w:ilvl w:val="(\d+)"', ppr)
    ilvl = int(ilvl.group(1)) if ilvl else None

    label = ""
    if style == "Heading1" and ilvl == 0:
        counters["bab"] += 1
        counters["sub"] = counters["subsub"] = 0
        label = "BAB %d" % counters["bab"]
    elif style == "Heading2" and ilvl == 1:
        counters["sub"] += 1
        counters["subsub"] = 0
        label = "%d.%d" % (counters["bab"], counters["sub"])
    elif style == "Heading3" and ilvl in (2, 7):
        counters["subsub"] += 1
        label = "%d.%d.%d" % (counters["bab"], counters["sub"], counters["subsub"])

    body = p[ppr_m.end():] if ppr_m else p[p.index(">") + 1:]

    if label:
        first_run = RUN_RE.search(body)
        rpr = RPR_RE.search(first_run.group(0)) if first_run else None
        rpr_xml = rpr.group(0) if rpr else ""
        sep = "" if style == "Heading1" else " "
        label_run = "<w:r>%s<w:t xml:space=\"preserve\">%s%s</w:t></w:r>" % (rpr_xml, label, sep)
        body = label_run + body

    report.append((style, (label + " " + text).strip()[:70]))
    return p[: ppr_m.start()] + build_ppr(style, bool(label), ppr) + body


z = zipfile.ZipFile(SRC)
xml = z.read("word/document.xml").decode("utf-8")
out = PARA_RE.sub(lambda m: process(m.group(0)), xml)

with zipfile.ZipFile(SRC) as zin, zipfile.ZipFile(DST, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = out.encode("utf-8") if item.filename == "word/document.xml" else zin.read(item.filename)
        zout.writestr(item, data, compress_type=zipfile.ZIP_DEFLATED)

print("wrote", DST.name)
print("headings normalized:", sum(1 for s, _ in report if s != "prose"))
for s, t in report:
    print("  %-9s %s" % (s, t))
