from pathlib import Path
from docx import Document
from docx.shared import Inches,Pt,RGBColor
import re
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
root=Path('.'); out=root/'manual_rewrite'; out.mkdir(exist_ok=True)
names=['lab_01_environment_first_program.qmd','lab_02_variables_linear_calculations.qmd','lab_03_logic_branching.qmd','lab_04_loops.qmd','lab_05_functions_decomposition.qmd','lab_06_one_dimensional_arrays.qmd','lab_07_two_dimensional_arrays.qmd','lab_08_characters_strings.qmd','lab_09_references_pointers_dynamic_memory.qmd','lab_10_text_files.qmd','appendix_a_environment.qmd','appendix_b_number_systems.qmd']
def clean(s):
 lines=s.splitlines(); out=[]; skip=0
 for x in lines:
  m=re.match(r'^(#+) (.*)',x)
  if m:
   lv=len(m.group(1)); title=m.group(2).lower()
   if skip and lv<=skip: skip=0
   if 'audit' in title or 'питання на погодження' in title or 'final scope' in title: skip=lv; continue
  if not skip and not x.startswith('---') and not x.startswith('title:') and not x.startswith('lang:') and not x.startswith('format:') and not x.startswith('  html:') and not x.startswith('    toc:') and not x.startswith('    number-sections:'): out.append(x)
 return '\n'.join(out)+'\n'
doc=Document(); sec=doc.sections[0]
for a in ['top_margin','bottom_margin','left_margin','right_margin']: setattr(sec,a,Inches(.75 if 'margin' in a else .8))
doc.styles['Normal'].font.name='Calibri'; doc.styles['Normal'].font.size=Pt(9.5)
for n,z,c in [('Heading 1',16,'2E74B5'),('Heading 2',13,'2E74B5'),('Heading 3',11,'1F4D78')]:
 st=doc.styles[n]; st.font.name='Calibri'; st.font.size=Pt(z); st.font.bold=True; st.font.color.rgb=RGBColor.from_string(c)
def table(block):
 rows=[]
 for x in block:
  a=[y.strip() for y in x.strip('|').split('|')]
  if a and not all(set(y)<=set('-: ') for y in a): rows.append(a)
 if len(rows)<2:return
 t=doc.add_table(rows=1,cols=len(rows[0])); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
 for j,x in enumerate(rows[0]):
  c=t.rows[0].cells[j]; c.text=x; shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),'E8EEF5'); c._tc.get_or_add_tcPr().append(shd)
 for row in rows[1:]:
  cs=t.add_row().cells
  for j,x in enumerate(row):
   if j<len(cs):cs[j].text=x
def addtext(s):
 lines=s.splitlines(); i=0
 while i<len(lines):
  x=lines[i]; m=re.match(r'^(#{1,3}) (.*)',x)
  if m: doc.add_heading(m.group(2),len(m.group(1))); i+=1; continue
  if x.startswith('|'):
   b=[]
   while i<len(lines) and lines[i].startswith('|'):b.append(lines[i]);i+=1
   table(b); continue
  if re.match(r'^[-*] ',x):doc.add_paragraph(x[2:],style='List Bullet')
  elif re.match(r'^\d+\. ',x):doc.add_paragraph(re.sub(r'^\d+\. ','',x),style='List Number')
  elif x.strip():doc.add_paragraph(x)
  i+=1
addtext('# Програмування мовою C++\n\n## Передмова\n\nЦей практикум призначений для студентів першого курсу. Матеріал послідовно веде від першої програми до роботи з файлами.\n\n## Як працювати з практикумом\n\nВиконуйте лабораторні послідовно, тестуйте програми на нормальних і граничних даних, подавайте код як текст і готуйтеся пояснити рішення. Звіт оформлюйте у DOCX.\n')
for p in names:
 doc.add_page_break(); addtext(clean(Path(p).read_text(encoding='utf-8')))
doc.save('cplusplus_practicum_manual.docx')
