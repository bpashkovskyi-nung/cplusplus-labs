import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
src='01_practicum_structure_proposal.md'; out='01_practicum_structure_proposal.docx'
doc=Document(); sec=doc.sections[0]
sec.top_margin=Inches(0.8); sec.bottom_margin=Inches(0.8); sec.left_margin=Inches(0.9); sec.right_margin=Inches(0.9)
doc.styles['Normal'].font.name='Calibri'; doc.styles['Normal'].font.size=Pt(10.5)
for n,s,c in [('Heading 1',16,'2E74B5'),('Heading 2',13,'2E74B5'),('Heading 3',11,'1F4D78')]:
    st=doc.styles[n]; st.font.name='Calibri'; st.font.size=Pt(s); st.font.bold=True; st.font.color.rgb=RGBColor.from_string(c)
def shade(cell,fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),fill); tcPr.append(shd)
def add_table(lines):
    rows=[]
    for line in lines:
        parts=[x.strip() for x in line.strip().strip('|').split('|')]
        if parts and not all(set(x)<=set('-: ') for x in parts): rows.append(parts)
    if len(rows)<2:return
    t=doc.add_table(rows=1,cols=len(rows[0])); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,x in enumerate(rows[0]):
        t.rows[0].cells[i].text=x; shade(t.rows[0].cells[i],'E8EEF5')
        for r in t.rows[0].cells[i].paragraphs[0].runs:r.bold=True
    for row in rows[1:]:
        cells=t.add_row().cells
        for i,x in enumerate(row):
            if i<len(cells):cells[i].text=x
lines=open(src,encoding='utf-8').read().splitlines(); i=0
while i<len(lines):
    line=lines[i]
    if line.startswith('---') or line.startswith('title:') or line.startswith('lang:') or line.startswith('format:') or line.startswith('  html:') or line.startswith('    toc:') or line.startswith('    number-sections:'): i+=1; continue
    m=re.match(r'^(#{1,3})\\s+(.*)',line)
    if m: doc.add_heading(m.group(2),level=len(m.group(1))); i+=1; continue
    if line.startswith('|'):
        block=[]
        while i<len(lines) and lines[i].startswith('|'): block.append(lines[i]); i+=1
        add_table(block); continue
    if re.match(r'^\\s*[-*]\\s+',line):
        doc.add_paragraph(re.sub(r'^\\s*[-*]\\s+','',line),style='List Bullet'); i+=1; continue
    if re.match(r'^\\s*\\d+\\.\\s+',line):
        doc.add_paragraph(re.sub(r'^\\s*\\d+\\.\\s+','',line),style='List Number'); i+=1; continue
    if line.strip(): doc.add_paragraph(line)
    i+=1
footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER; footer.add_run('Практикум з C++')
doc.save(out)

