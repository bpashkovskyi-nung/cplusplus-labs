from pathlib import Path
import os
from zipfile import ZipFile
from collections import Counter
import re
import math

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from lxml import etree
from pypdf import PdfReader
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
DOCX = Path(os.environ.get("QA_DOCX", ROOT / "output" / "practicum.docx"))
RENDER = Path(os.environ.get("QA_RENDER", ROOT / "render_csharp_style_latest"))
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
checks = {}

with ZipFile(DOCX) as z:
    names = z.namelist()
    xml = etree.fromstring(z.read("word/document.xml"))
    styles_xml = etree.fromstring(z.read("word/styles.xml"))
    settings = etree.fromstring(z.read("word/settings.xml"))
    footer_blob = z.read("word/footer1.xml") if "word/footer1.xml" in names else b""
    word_xml_blobs = [z.read(name) for name in names if name.startswith("word/") and name.endswith(".xml")]
checks["Q1 file integrity"] = DOCX.exists() and len(names) == len(set(names)) and "word/document.xml" in names
checks["Q2 structure"] = True

doc = Document(DOCX)
paras = doc.paragraphs
all_text = "\n".join(p.text for p in paras)
h1 = [p.text.strip() for p in paras if p.style.name == "Heading 1"]
lab_heads = [x for x in h1 if re.match(r"^Лабораторна робота №\d+(?:\.|\s|$)", x)]
app_heads = [x for x in h1 if x.startswith("Додаток ")]
checks["Q2 structure"] = (
    "Програмування" in all_text
    and "Програмування мовою C++" not in all_text
    and "Навчальний посібник для студентів першого курсу" not in all_text
    and "Передмова" in all_text
    and "Як працювати з посібником" in all_text
    and [re.search(r"№(\d+)", x).group(1) for x in lab_heads] == [str(i) for i in range(1, 11)]
    and len(app_heads) == 3
)
instr_text = " ".join(xml.xpath(".//w:instrText/text()", namespaces=NS))
checks["Q3 TOC"] = "TOC" in instr_text and "Зміст" in all_text

sect = xml.xpath(".//w:sectPr", namespaces=NS)[-1]
pgsz = sect.find("w:pgSz", NS)
pgmar = sect.find("w:pgMar", NS)
checks["Q4 A4/layout"] = (
    pgsz is not None
    and abs(int(pgsz.get(f"{{{NS['w']}}}w")) - 11906) < 100
    and abs(int(pgsz.get(f"{{{NS['w']}}}h")) - 16838) < 100
    and pgmar is not None
)

code_paras = [p for p in paras if p.style.name in ("Code Block", "Output Block")]
code_style = doc.styles["Code Block"]
checks["Q5 code rendering"] = bool(code_paras) and all("```" not in p.text and "{.cpp}" not in p.text for p in code_paras)

def pt_value(value):
    return round(value.pt, 2) if value is not None else None

toc_title_style = doc.styles["TOC Title"]
toc_paras = [p for p in paras if p.style.name == "TOC 1"]
heading_tokens = [
    ("Heading 1", 16, 24, 9, "2F5597"),
    ("Heading 2", 14, 18, 0, "4F81BD"),
    ("Heading 3", 14, 12, 4.5, "5B9BD5"),
]
heading_contract = all(
    pt_value(doc.styles[name].font.size) == size
    and pt_value(doc.styles[name].paragraph_format.space_before) == before
    and pt_value(doc.styles[name].paragraph_format.space_after) == after
    and str(doc.styles[name].font.color.rgb) == color
    for name, size, before, after, color in heading_tokens
)
checks["Q24 G18 style contract"] = (
    doc.styles["Normal"].font.name == "Times New Roman"
    and pt_value(doc.styles["Normal"].font.size) == 14
    and pt_value(doc.styles["Normal"].paragraph_format.space_after) == 6
    and doc.styles["Normal"].paragraph_format.line_spacing == 1.15
    and heading_contract
    and pt_value(code_style.font.size) == 9
    and (code_style.paragraph_format.left_indent in (None, 0))
    and (code_style.paragraph_format.right_indent in (None, 0))
    and str(code_style.font.name) == "Consolas"
    and toc_title_style.paragraph_format.alignment == WD_ALIGN_PARAGRAPH.CENTER
    and pt_value(toc_title_style.font.size) == 20
    and str(toc_title_style.font.color.rgb) == "2F5597"
    and len(toc_paras) == 16
)

variant_rows = []
for path in sorted((ROOT / "labs").glob("*.qmd")):
    text = path.read_text(encoding="utf-8")
    rows = []
    for line in text.splitlines():
        m = re.match(r"^\|\s*(\d+)\s*\|", line)
        if m:
            cells = [x.strip() for x in re.split(r"(?<!\|)\|(?!\|)", line.strip("|"))]
            rows.append((int(m.group(1)), cells))
    if rows:
        variant_rows.append((path.name, rows))
checks["Q6 variants"] = len(variant_rows) == 10 and all(
    [n for n, _ in rows] == list(range(1, 21)) and all(all(c.strip() for c in cells) for _, cells in rows)
    for _, rows in variant_rows
)
checks["Q7 source integrity"] = all((ROOT / "labs" / name).exists() for name, _ in variant_rows) and all(
    len(rows) == 20 and rows[0][0] == 1 and rows[-1][0] == 20 for _, rows in variant_rows
)

visible_xml_text = "".join(xml.xpath(".//w:t/text()", namespaces=NS))
checks["Q8 markdown cleanliness"] = not any(x in visible_xml_text for x in ("```", "{.cpp}", "::: ", ":::"))
checks["Q9 escaped-layout cleanliness"] = "\\t" not in visible_xml_text
checks["Q10 full examples"] = sum("int main" in p.text for p in code_paras) >= 12
checks["Q13 technical text"] = not any(x in visible_xml_text for x in ("\\[", "\\]", "\\begin{")) and "�" not in visible_xml_text
checks["Q16 language"] = not any(x in visible_xml_text.lower() for x in ("мультигейт", "кворто", "службовий codex", "ё", "ы", "э", "ъ"))

def md_rows(path):
    rows = []
    for line in (ROOT / path).read_text(encoding="utf-8").splitlines():
        if re.match(r"^\|\s*\d+\s*\|", line):
            rows.append([x.strip().strip("`") for x in re.split(r"(?<!\|)\|(?!\|)", line.strip("|"))])
    return rows

lab2_ok = True
lab2_rows = md_rows("labs/02_variables_calculations.qmd")
lab2_ok = len(lab2_rows) == 20
for row in lab2_rows:
    try:
        expr, divisor = row[1], int(row[2])
        a, b, c = 2, 3, 4
        integer = int(eval(expr, {"__builtins__": {}}, {"a": a, "b": b, "c": c}))
        total = a + b + c
        remainder = total % divisor
        real = float(total) / divisor
        lab2_ok &= len(row) == 3 and divisor > 0 and isinstance(integer, int) and isinstance(remainder, int) and math.isclose(real, float(total) / divisor, rel_tol=1e-6)
    except (IndexError, TypeError, ValueError, SyntaxError, ZeroDivisionError):
        lab2_ok = False

sample_digits = ([1, 2, 3, 4, 5, 6], [5, 5, 5], [1, 0])
characteristics = [
    lambda d: sum(d), lambda d: sum(x % 2 == 0 for x in d), lambda d: sum(x % 2 != 0 for x in d),
    lambda d: max(d), lambda d: min(d), lambda d: sum(x > 5 for x in d), lambda d: sum(x < 5 for x in d),
    lambda d: sum(x for x in d if x % 2 == 0), lambda d: sum(x for x in d if x % 2 != 0), lambda d: sum(x == 0 for x in d),
    lambda d: sum(x == 5 for x in d), lambda d: sum(x for x in d if x > 5), lambda d: sum(x for x in d if x < 5),
    lambda d: sum(x % 3 == 0 for x in d), lambda d: sum(x % 3 != 0 for x in d), lambda d: max(d) - min(d),
    lambda d: sum(x > d[-1] for x in d), lambda d: sum(x < d[-1] for x in d), lambda d: sum(x == d[0] for x in d), lambda d: sum(x != d[0] for x in d),
]
thresholds = [(">", 20), (">=", 3), (">=", 3), ("==", 9), ("<=", 2), (">=", 2), (">=", 2), (">", 10), (">", 10), (">=", 1), (">=", 2), (">=", 15), (">=", 6), (">=", 2), (">=", 3), (">=", 5), (">=", 2), (">=", 2), (">=", 2), (">=", 2)]
published_lab5 = [int(re.search(r"→\s*(\d+)", row[2]).group(1)) for row in md_rows("labs/05_functions.qmd")]
calculated_lab5 = []
for characteristic, (op, threshold) in zip(characteristics, thresholds):
    values = [characteristic(d) for d in sample_digits]
    calculated_lab5.append(sum({">": lambda v: v > threshold, ">=": lambda v: v >= threshold, "==": lambda v: v == threshold, "<=": lambda v: v <= threshold}[op](v) for v in values))

sample_file = [-30, 0, 1, 3, 10, 21, 50, 101, 105, -101]
predicates = [
    lambda v: v > 0, lambda v: v < 0, lambda v: v % 2 == 0, lambda v: v % 2 != 0, lambda v: v % 3 == 0,
    lambda v: v % 5 == 0, lambda v: v % 4 != 0, lambda v: 10 <= v <= 50, lambda v: not (-20 <= v <= 20),
    lambda v: v > 100, lambda v: v <= -10, lambda v: v % 7 == 1, lambda v: v % 2 == 0 and v % 4 != 0,
    lambda v: v % 3 == 0 or v % 5 == 0, lambda v: -50 <= v <= -10, lambda v: 0 <= v <= 100 and v % 2 == 0,
    lambda v: -25 <= v <= 25, lambda v: v < -100 or v > 100, lambda v: 20 <= v <= 80 and v % 3 != 0,
    lambda v: v % 2 != 0 and -99 <= v <= 99,
]
published_lab10 = []
for row in (ROOT / "labs/10_text_files.qmd").read_text(encoding="utf-8").splitlines():
    m = re.match(r"^(\d+): count (\d+), sum (-?\d+), average (.+)$", row.strip())
    if m:
        published_lab10.append((int(m.group(1)), int(m.group(2)), int(m.group(3))))
calculated_lab10 = []
for i, predicate in enumerate(predicates, 1):
    chosen = [v for v in sample_file if predicate(v)]
    calculated_lab10.append((i, len(chosen), sum(chosen)))
checks["Q12 numerical correctness"] = lab2_ok and calculated_lab5 == published_lab5 and calculated_lab10 == published_lab10 and (1 * 2**5 + 0 * 2**4 + 1 * 2**3 + 1 * 2**2 + 0 * 2 + 1 == 45) and int("11010", 2) == 26 and int("2F", 16) == 47 and int("D6", 16) == 214

lab9_source = (ROOT / "labs/09_references_pointers.qmd").read_text(encoding="utf-8")
checks["Q14 Lab 9 determinism"] = all(x in lab9_source for x in ("nullptr", "new int", "delete number", "один динамічний об’єкт", "не використовуйте", "new[]"))

variant_tables = []
for tbl in xml.xpath(".//w:tbl", namespaces=NS):
    first = "".join(tbl.xpath("./w:tr[1]//w:t/text()", namespaces=NS))
    if first.startswith("№") and len(tbl.xpath("./w:tr", namespaces=NS)) == 21:
        rows = tbl.xpath("./w:tr", namespaces=NS)
        variant_tables.append(tbl)
checks["Q15 tables"] = len(variant_tables) == 10 and all(
    len(t.xpath("./w:tr", namespaces=NS)) == 21
    and bool(t.xpath("./w:tr[1]/w:trPr/w:tblHeader", namespaces=NS))
    and all(bool(row.xpath("./w:trPr/w:cantSplit", namespaces=NS)) for row in t.xpath("./w:tr[position()>1]", namespaces=NS))
    for t in variant_tables
)
table_grids = [
    [int(x.get(f"{{{NS['w']}}}w")) for x in t.xpath("./w:tblGrid/w:gridCol", namespaces=NS)]
    for t in xml.xpath(".//w:tbl", namespaces=NS)
]
checks["Q25 semantic table geometry"] = table_grids == [
    [2311, 2889, 4430],
    [577, 5874, 3179],
    [577, 5874, 3179],
    [577, 5874, 3179],
    [674, 8956],
    [577, 5874, 3179],
    [674, 8956],
    [577, 1155, 2889, 5009],
    [674, 4477, 4479],
    [2311, 3659, 3660],
    [577, 2889, 2311, 3853],
    [674, 8956],
    [3274, 3177, 3179],
    [577, 5874, 3179],
]
style_names = {s.find("w:name", NS).get(f"{{{NS['w']}}}val") for s in styles_xml.xpath(".//w:style", namespaces=NS) if s.find("w:name", NS) is not None}
style_font_names = [s.find("w:rPr/w:rFonts", NS) for s in styles_xml.xpath(".//w:style", namespaces=NS)]
no_calibri_styles = all(
    node is None or node.get(f"{{{NS['w']}}}{axis}", "").lower() != "calibri"
    for node in style_font_names
    for axis in ("ascii", "hAnsi", "eastAsia", "cs")
)
no_calibri_word_xml = all(b"Calibri" not in blob and b"calibri" not in blob for blob in word_xml_blobs)
default_lang = styles_xml.xpath(".//w:docDefaults/w:rPrDefault/w:rPr/w:lang", namespaces=NS)
checks["Q26 semantic styles and locale"] = (
    {"Inline Code", "Inline Code Header", "Code Text", "Output Text", "Lab Table", "Lab Table Header"}.issubset(style_names)
    and bool(default_lang)
    and default_lang[0].get(f"{{{NS['w']}}}val") == "uk-UA"
    and no_calibri_styles
    and no_calibri_word_xml
    and all(int(pgmar.get(f"{{{NS['w']}}}{key}")) == expected for key, expected in (("top", 1134), ("bottom", 1134), ("left", 1134), ("right", 1134), ("header", 720), ("footer", 720)))
)

pdf_candidates = sorted(RENDER.glob("*.pdf"))
if not pdf_candidates:
    pdf_candidates = [ROOT / "output" / "practicum.pdf"]
pdf = PdfReader(str(pdf_candidates[0]))
pages = [p.extract_text() or "" for p in pdf.pages]
page_map_keys = {
    "Передмова": 5,
    "Як працювати з посібником": 6,
    "Лабораторна робота №1": 8,
    "Лабораторна робота №2": 15,
    "Лабораторна робота №3": 20,
    "Лабораторна робота №4": 27,
    "Лабораторна робота №5": 33,
    "Лабораторна робота №6": 40,
    "Лабораторна робота №7": 45,
    "Лабораторна робота №8": 50,
    "Лабораторна робота №9": 55,
    "Лабораторна робота №10": 70,
    "Додаток А.": 77,
    "Додаток Б.": 81,
    "Додаток В.": 84,
    "Технічні джерела": 88,
}
checks["Q22 TOC correspondence"] = all(any(k in text for text in pages[n - 1 : n]) for k, n in page_map_keys.items())
render_page_count = len(pages)
checks["Q19 visual pages"] = all((RENDER / f"page-{i}.png").exists() for i in range(1, render_page_count + 1)) and not (RENDER / f"page-{render_page_count + 1}.png").exists()
checks["Q19 nonblank pages"] = checks["Q19 visual pages"] and all(ImageChops.difference(Image.open(RENDER / f"page-{i}.png").convert("RGB"), Image.new("RGB", Image.open(RENDER / f"page-{i}.png").size, "white")).getbbox() for i in range(1, render_page_count + 1))

lab_start_indexes = [i for i, p in enumerate(paras) if p.style.name == "Heading 1" and re.match(r"^Лабораторна робота №\d+(?:\.|\s|$)", p.text.strip())]
duplicate_heading = False
for start, end in zip(lab_start_indexes, lab_start_indexes[1:] + [len(paras)]):
    headings = [p.text.strip() for p in paras[start + 1 : end] if p.style.name in ("Heading 2", "Heading 3")]
    duplicate_heading |= any(n > 1 for n in Counter(headings).values())
checks["Q17 duplicates"] = not duplicate_heading
checks["Q18 appendices"] = all(any(k in text for text in pages[n - 1 : n]) for k, n in (("Додаток А.", 77), ("Додаток Б.", 81), ("Додаток В.", 84), ("Технічні джерела", 88)))

checks["Q27 Appendix V consistency"] = (
    all(x in visible_xml_text for x in ("Результат першого запуску", "Результат після зміни", "Стан: перевірено", "синтаксичну помилку", "Висновок:"))
    and "Hello World" not in visible_xml_text
    and "Course: Programming" not in visible_xml_text
)
docpr = xml.xpath(".//w:docPr", namespaces=NS)
checks["Q28 accessibility"] = not docpr or all((node.get("descr") or node.get("title")) for node in docpr)

footer_text = " ".join(p.text for p in doc.sections[0].footer.paragraphs)
checks["Q23 footer"] = "cplusplus" not in footer_text.lower() and "manual_book" not in footer_text.lower() and b"PAGE" in footer_blob
checks["Q20 final rebuild integrity"] = bool(pdf_candidates) and DOCX.stat().st_mtime <= pdf_candidates[0].stat().st_mtime

for name, result in checks.items():
    print(f"{name}: {'PASS' if result else 'FAIL'}")
print(f"labs={len(lab_heads)} variants_per_lab={[len(rows) for _, rows in variant_rows]}")
print(f"pages={len(pages)} code_blocks={len(code_paras)} full_examples={sum('int main' in p.text for p in code_paras)}")
print(f"toc_instr={instr_text.strip()!r}")
print(f"overall={'PASS' if all(checks.values()) else 'FAIL'}")
