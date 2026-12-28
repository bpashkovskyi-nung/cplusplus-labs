import re
import os
from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
from pathlib import Path
from lxml import etree
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.shared import Inches,Pt,RGBColor,Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
root=Path('.'); out=os.environ.get('DOCX_OUT','cplusplus_practicum_manual_CSHARP_STYLE.docx')
labs=[('manual_book/labs/01_first_program.qmd','Середовище та перша програма'),('manual_book/labs/02_variables_calculations.qmd','Змінні та лінійні обчислення'),('manual_book/labs/03_branching.qmd','Логіка та розгалуження'),('manual_book/labs/04_loops.qmd','Цикли'),('manual_book/labs/05_functions.qmd','Функції та декомпозиція'),('manual_book/labs/06_arrays_1d.qmd','Одновимірні масиви'),('manual_book/labs/07_arrays_2d.qmd','Двовимірні масиви'),('manual_book/labs/08_strings.qmd','Символи та рядки'),('manual_book/labs/09_references_pointers.qmd','Посилання, вказівники та базова динамічна пам’ять'),('manual_book/labs/10_text_files.qmd','Текстові файли')]
apps=[('manual_book/appendices/a_environment.qmd','Додаток А. Встановлення та перевірка середовища розробки'),('manual_book/appendices/b_number_systems.qmd','Додаток Б. Системи числення')]
sources=[('manual_book/technical_sources.qmd','Технічні джерела')]
doc=Document(); sec=doc.sections[0]; sec.different_first_page_header_footer=True
sec.page_width=Mm(210); sec.page_height=Mm(297)
settings=doc.settings._element; update=OxmlElement('w:updateFields'); update.set(qn('w:val'),'true'); settings.append(update)
sec.top_margin=Mm(20); sec.bottom_margin=Mm(20); sec.left_margin=Mm(20); sec.right_margin=Mm(20)
sec.header_distance=Mm(12.7); sec.footer_distance=Mm(12.7)

BODY='000000'; TITLE_COLOR='1F4E79'; H1_COLOR='2F5597'; H2_COLOR='4F81BD'; H3_COLOR='5B9BD5'; MUTED='667085'
CODE_BG='F2F6FA'; OUTPUT_BG='F7F9FB'; INLINE_CODE_BG='EAF2F8'; TABLE_HEADER='D9EAF7'; TABLE_BORDER='9FBAD0'
BLUE='4F81BD'; BLUE_FILL='EAF2F8'; ORANGE='C65911'; ORANGE_FILL='FCE4D6'
CODE_TEXT='263238'; CODE_KEYWORD='1F4E79'; CODE_TYPE='0F6B78'; CODE_STRING='A23E48'; CODE_COMMENT='548235'; CODE_NUMBER='7F6000'; CODE_PREPROCESSOR='7030A0'; CODE_OPERATOR='5F6368'

def set_font(run, name='Times New Roman', size=12, color=BODY, bold=None, italic=None):
 run.font.name=name; run.font.size=Pt(size); run.font.color.rgb=RGBColor.from_string(color)
 rPr=run._element.get_or_add_rPr(); rFonts=rPr.rFonts
 if rFonts is None: rFonts=OxmlElement('w:rFonts'); rPr.append(rFonts)
 for attr in ('ascii','hAnsi','eastAsia','cs'): rFonts.set(qn(f'w:{attr}'),name)
 if bold is not None: run.bold=bold
 if italic is not None: run.italic=italic

def style_font(style, name, size, color=BODY, bold=None, italic=None):
 style.font.name=name; style.font.size=Pt(size); style.font.color.rgb=RGBColor.from_string(color)
 if bold is not None: style.font.bold=bold
 if italic is not None: style.font.italic=italic
 rPr=style._element.get_or_add_rPr(); rFonts=rPr.rFonts
 if rFonts is None: rFonts=OxmlElement('w:rFonts'); rPr.append(rFonts)
 for attr in ('ascii','hAnsi','eastAsia','cs'): rFonts.set(qn(f'w:{attr}'),name)

def set_style_language(style, language='uk-UA', no_proof=False):
 rPr=style._element.get_or_add_rPr(); lang=rPr.find(qn('w:lang'))
 if lang is None: lang=OxmlElement('w:lang'); rPr.append(lang)
 lang.set(qn('w:val'),language); lang.set(qn('w:eastAsia'),language); lang.set(qn('w:bidi'),language)
 if no_proof:
  proof=rPr.find(qn('w:noProof'))
  if proof is None: proof=OxmlElement('w:noProof'); rPr.append(proof)
  proof.set(qn('w:val'),'1')

def set_style_shading(style, fill):
 pPr=style._element.find(qn('w:pPr'))
 if pPr is None: pPr=OxmlElement('w:pPr'); style._element.append(pPr)
 sh=pPr.find(qn('w:shd'))
 if sh is None: sh=OxmlElement('w:shd'); pPr.append(sh)
 sh.set(qn('w:fill'),fill)

def set_style_borders(style, left_color, edge_color):
 pPr=style._element.get_or_add_pPr(); borders=pPr.find(qn('w:pBdr'))
 if borders is None: borders=OxmlElement('w:pBdr'); pPr.append(borders)
 for edge,color in [('left',left_color),('top',edge_color),('bottom',edge_color)]:
  el=borders.find(qn(f'w:{edge}'))
  if el is None: el=OxmlElement(f'w:{edge}'); borders.append(el)
  el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'6' if edge=='left' else '3'); el.set(qn('w:space'),'4' if edge=='left' else '0'); el.set(qn('w:color'),color)

def set_doc_defaults_language(language='uk-UA'):
 styles_el=doc.styles._element; defaults=styles_el.find(qn('w:docDefaults'))
 if defaults is None: defaults=OxmlElement('w:docDefaults'); styles_el.insert(0,defaults)
 rPr_default=defaults.find(qn('w:rPrDefault'))
 if rPr_default is None: rPr_default=OxmlElement('w:rPrDefault'); defaults.append(rPr_default)
 rPr=rPr_default.find(qn('w:rPr'))
 if rPr is None: rPr=OxmlElement('w:rPr'); rPr_default.append(rPr)
 lang=rPr.find(qn('w:lang'))
 if lang is None: lang=OxmlElement('w:lang'); rPr.append(lang)
 lang.set(qn('w:val'),language); lang.set(qn('w:eastAsia'),language); lang.set(qn('w:bidi'),language)

set_doc_defaults_language()

normal=doc.styles['Normal']; style_font(normal,'Times New Roman',14,BODY); normal.paragraph_format.space_after=Pt(6); normal.paragraph_format.line_spacing=1.15; normal.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
body_style=doc.styles['Body Text']; style_font(body_style,'Times New Roman',14,BODY); body_style.paragraph_format.space_after=Pt(6); body_style.paragraph_format.line_spacing=1.15; body_style.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
title_style=doc.styles['Title']; style_font(title_style,'Times New Roman',24,TITLE_COLOR,bold=True); title_style.paragraph_format.space_before=Pt(0); title_style.paragraph_format.space_after=Pt(8)
subtitle_style=doc.styles['Subtitle']; style_font(subtitle_style,'Times New Roman',16,H2_COLOR,bold=True); subtitle_style.paragraph_format.space_after=Pt(10)
toc_title_style=doc.styles.add_style('TOC Title',WD_STYLE_TYPE.PARAGRAPH); style_font(toc_title_style,'Times New Roman',20,H1_COLOR,bold=True); toc_title_style.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER; toc_title_style.paragraph_format.space_before=Pt(0); toc_title_style.paragraph_format.space_after=Pt(12)
for n,z,before,after,color in [('Heading 1',16,24,9,H1_COLOR),('Heading 2',14,18,0,H2_COLOR),('Heading 3',14,12,4.5,H3_COLOR)]:
 st=doc.styles[n]; style_font(st,'Times New Roman',z,color,bold=True); st.paragraph_format.space_before=Pt(before); st.paragraph_format.space_after=Pt(after); st.paragraph_format.keep_with_next=True; st.paragraph_format.keep_together=True
front_heading_style=doc.styles.add_style('Front Matter Heading',WD_STYLE_TYPE.PARAGRAPH); front_heading_style.base_style=doc.styles['Heading 2']; style_font(front_heading_style,'Times New Roman',14,H2_COLOR,bold=True); front_heading_style.paragraph_format.space_before=Pt(10); front_heading_style.paragraph_format.space_after=Pt(0); front_heading_style.paragraph_format.keep_with_next=True; front_heading_style.paragraph_format.keep_together=True
lab_table_style=doc.styles.add_style('Lab Table',WD_STYLE_TYPE.PARAGRAPH); style_font(lab_table_style,'Times New Roman',14,BODY); lab_table_style.paragraph_format.space_after=Pt(0); lab_table_style.paragraph_format.line_spacing=1.0
lab_table_header=doc.styles.add_style('Lab Table Header',WD_STYLE_TYPE.CHARACTER); style_font(lab_table_header,'Times New Roman',14,H1_COLOR,bold=True)
strong_style=doc.styles.add_style('Strong Text',WD_STYLE_TYPE.CHARACTER); style_font(strong_style,'Times New Roman',14,BODY,bold=True)
inline_code_style=doc.styles.add_style('Inline Code',WD_STYLE_TYPE.CHARACTER); style_font(inline_code_style,'Times New Roman',14,CODE_KEYWORD); set_style_language(inline_code_style,'uk-UA',False)
inline_code_header=doc.styles.add_style('Inline Code Header',WD_STYLE_TYPE.CHARACTER); style_font(inline_code_header,'Times New Roman',14,CODE_KEYWORD,bold=True); set_style_language(inline_code_header,'uk-UA',False)
code_text_style=doc.styles.add_style('Code Text',WD_STYLE_TYPE.CHARACTER); style_font(code_text_style,'Consolas',9,CODE_TEXT); set_style_language(code_text_style,'en-US',True)
output_text_style=doc.styles.add_style('Output Text',WD_STYLE_TYPE.CHARACTER); style_font(output_text_style,'Consolas',9,MUTED); set_style_language(output_text_style,'en-US',True)
callout_header_style=doc.styles.add_style('Callout Header',WD_STYLE_TYPE.PARAGRAPH); style_font(callout_header_style,'Times New Roman',14,H1_COLOR,bold=True); callout_header_style.paragraph_format.space_after=Pt(0)
callout_body_style=doc.styles.add_style('Callout Body',WD_STYLE_TYPE.PARAGRAPH); style_font(callout_body_style,'Times New Roman',14,BODY); callout_body_style.paragraph_format.space_after=Pt(0)
code_style=doc.styles.add_style('Code Block',WD_STYLE_TYPE.PARAGRAPH); style_font(code_style,'Consolas',9,CODE_TEXT); code_style.paragraph_format.left_indent=Mm(0); code_style.paragraph_format.right_indent=Mm(0); code_style.paragraph_format.space_before=Pt(4); code_style.paragraph_format.space_after=Pt(4); code_style.paragraph_format.line_spacing=1.0; code_style.paragraph_format.keep_together=True; set_style_shading(code_style,CODE_BG); set_style_borders(code_style,H2_COLOR,'D9E6F2'); set_style_language(code_style,'en-US',True)
output_style=doc.styles.add_style('Output Block',WD_STYLE_TYPE.PARAGRAPH); style_font(output_style,'Consolas',9,MUTED); output_style.paragraph_format.left_indent=Mm(0); output_style.paragraph_format.right_indent=Mm(0); output_style.paragraph_format.space_before=Pt(2); output_style.paragraph_format.space_after=Pt(4); output_style.paragraph_format.line_spacing=1.0; output_style.paragraph_format.keep_together=True; set_style_shading(output_style,OUTPUT_BG); set_style_borders(output_style,'A6A6A6','E5E7EB'); set_style_language(output_style,'en-US',True)
set_style_language(normal); set_style_language(body_style); set_style_language(title_style); set_style_language(subtitle_style)
for n in ('List Bullet','List Number'):
 st=doc.styles[n]; style_font(st,'Times New Roman',14,BODY); st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT; st.paragraph_format.space_after=Pt(0); st.paragraph_format.line_spacing=1.0
 if n=='List Number':
  st.paragraph_format.left_indent=Mm(12); st.paragraph_format.first_line_indent=Mm(-7); st.paragraph_format.tab_stops.add_tab_stop(Mm(12),WD_TAB_ALIGNMENT.LEFT)
 else:
  st.paragraph_format.left_indent=Mm(8); st.paragraph_format.first_line_indent=Mm(-5)

def add_dash_numbering():
 numbering=doc.part.numbering_part.element
 abstract_ids=[int(x.get(qn('w:abstractNumId'))) for x in numbering.findall(qn('w:abstractNum')) if x.get(qn('w:abstractNumId')) is not None]
 num_ids=[int(x.get(qn('w:numId'))) for x in numbering.findall(qn('w:num')) if x.get(qn('w:numId')) is not None]
 abstract_id=max(abstract_ids,default=0)+1; num_id=max(num_ids,default=0)+1
 abstract=OxmlElement('w:abstractNum'); abstract.set(qn('w:abstractNumId'),str(abstract_id))
 multi=OxmlElement('w:multiLevelType'); multi.set(qn('w:val'),'singleLevel'); abstract.append(multi)
 lvl=OxmlElement('w:lvl'); lvl.set(qn('w:ilvl'),'0'); abstract.append(lvl)
 start=OxmlElement('w:start'); start.set(qn('w:val'),'1'); lvl.append(start)
 fmt=OxmlElement('w:numFmt'); fmt.set(qn('w:val'),'bullet'); lvl.append(fmt)
 text=OxmlElement('w:lvlText'); text.set(qn('w:val'),'-'); lvl.append(text)
 jc=OxmlElement('w:lvlJc'); jc.set(qn('w:val'),'left'); lvl.append(jc)
 ppr=OxmlElement('w:pPr'); ind=OxmlElement('w:ind'); ind.set(qn('w:left'),'454'); ind.set(qn('w:hanging'),'283'); ppr.append(ind); lvl.append(ppr)
 rpr=OxmlElement('w:rPr'); fonts=OxmlElement('w:rFonts'); fonts.set(qn('w:ascii'),'Times New Roman'); fonts.set(qn('w:hAnsi'),'Times New Roman'); rpr.append(fonts); lvl.append(rpr)
 numbering.append(abstract)
 num=OxmlElement('w:num'); num.set(qn('w:numId'),str(num_id)); link=OxmlElement('w:abstractNumId'); link.set(qn('w:val'),str(abstract_id)); num.append(link); numbering.append(num)
 return num_id

dash_num_id=add_dash_numbering()
list_dash=doc.styles.add_style('List Dash',WD_STYLE_TYPE.PARAGRAPH); list_dash.base_style=doc.styles['List Bullet']; style_font(list_dash,'Times New Roman',14,BODY); list_dash.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT; list_dash.paragraph_format.space_after=Pt(0); list_dash.paragraph_format.line_spacing=1.0; list_dash.paragraph_format.left_indent=Mm(8); list_dash.paragraph_format.first_line_indent=Mm(-5)
dash_ppr=list_dash._element.get_or_add_pPr(); dash_numpr=OxmlElement('w:numPr'); dash_ilvl=OxmlElement('w:ilvl'); dash_ilvl.set(qn('w:val'),'0'); dash_numpr.append(dash_ilvl); dash_num=OxmlElement('w:numId'); dash_num.set(qn('w:val'),str(dash_num_id)); dash_numpr.append(dash_num); dash_ppr.append(dash_numpr)

# Keep list markers as ordinary text.  This makes them visible and copyable
# even in viewers that do not display Word's numbering metadata.
literal_dash=doc.styles.add_style('Literal Dash',WD_STYLE_TYPE.PARAGRAPH); literal_dash.base_style=doc.styles['Normal']; style_font(literal_dash,'Times New Roman',14,BODY); literal_dash.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT; literal_dash.paragraph_format.space_after=Pt(0); literal_dash.paragraph_format.line_spacing=1.0; literal_dash.paragraph_format.left_indent=Mm(8); literal_dash.paragraph_format.first_line_indent=Mm(-5)
literal_number=doc.styles.add_style('Literal Number',WD_STYLE_TYPE.PARAGRAPH); literal_number.base_style=doc.styles['Normal']; style_font(literal_number,'Times New Roman',14,BODY); literal_number.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT; literal_number.paragraph_format.space_after=Pt(0); literal_number.paragraph_format.line_spacing=1.0; literal_number.paragraph_format.left_indent=Mm(12); literal_number.paragraph_format.first_line_indent=Mm(-7)
set_style_language(literal_dash); set_style_language(literal_number)

# Remove the default Word Calibri fallback from every non-code style, including
# built-in styles that are not currently used but can appear in the editor's
# style/font controls.  The visible document uses the explicit exceptions
# below for the title, headings, table of contents, and code.
protected_paragraph_styles={'Title','Subtitle','Heading 1','Heading 2','Heading 3','TOC Title','Front Matter Heading','Callout Header','Code Block','Output Block'}
protected_character_styles={'Inline Code','Inline Code Header','Code Text','Output Text','Lab Table Header'}
for st in doc.styles:
 if st.type==WD_STYLE_TYPE.PARAGRAPH and st.name not in protected_paragraph_styles:
  style_font(st,'Times New Roman',14,BODY)
 elif st.type==WD_STYLE_TYPE.CHARACTER and st.name not in protected_character_styles:
  style_font(st,'Times New Roman',14,BODY)

def shade_paragraph(p, fill):
 pPr=p._p.get_or_add_pPr(); sh=pPr.find(qn('w:shd'))
 if sh is None: sh=OxmlElement('w:shd'); pPr.append(sh)
 sh.set(qn('w:fill'),fill)

def shade_run(run, fill=CODE_BG):
 rPr=run._element.get_or_add_rPr(); sh=rPr.find(qn('w:shd'))
 if sh is None: sh=OxmlElement('w:shd'); rPr.append(sh)
 sh.set(qn('w:fill'),fill)

def shade_cell(c, fill):
 tcPr=c._tc.get_or_add_tcPr(); sh=tcPr.find(qn('w:shd'))
 if sh is None: sh=OxmlElement('w:shd'); tcPr.append(sh)
 sh.set(qn('w:fill'),fill)

def set_cell_margins(c, top=80, start=110, bottom=80, end=110):
 tc=c._tc; tcPr=tc.get_or_add_tcPr(); tcMar=tcPr.first_child_found_in('w:tcMar')
 if tcMar is None: tcMar=OxmlElement('w:tcMar'); tcPr.append(tcMar)
 for m,v in [('top',top),('start',start),('bottom',bottom),('end',end)]:
  node=tcMar.find(qn(f'w:{m}'))
  if node is None: node=OxmlElement(f'w:{m}'); tcMar.append(node)
  node.set(qn('w:w'),str(v)); node.set(qn('w:type'),'dxa')

def set_table_geometry(t, widths=None, center_first=False):
 total=9630
 if widths is None: widths=[total//len(t.columns)]*len(t.columns); widths[-1]+=total-sum(widths)
 tblPr=t._tbl.tblPr; tblW=tblPr.find(qn('w:tblW'))
 if tblW is None: tblW=OxmlElement('w:tblW'); tblPr.append(tblW)
 tblW.set(qn('w:w'),str(total)); tblW.set(qn('w:type'),'dxa')
 layout=tblPr.find(qn('w:tblLayout'))
 if layout is None: layout=OxmlElement('w:tblLayout'); tblPr.append(layout)
 layout.set(qn('w:type'),'fixed')
 grid=t._tbl.tblGrid
 for child in list(grid): grid.remove(child)
 for w in widths:
  col=OxmlElement('w:gridCol'); col.set(qn('w:w'),str(w)); grid.append(col)
 for row in t.rows:
  for idx,c in enumerate(row.cells):
   tcPr=c._tc.get_or_add_tcPr(); tcW=tcPr.find(qn('w:tcW'))
   if tcW is None: tcW=OxmlElement('w:tcW'); tcPr.append(tcW)
   tcW.set(qn('w:w'),str(widths[min(idx,len(widths)-1)])); tcW.set(qn('w:type'),'dxa')
   c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER if center_first and idx==0 else WD_CELL_VERTICAL_ALIGNMENT.TOP; set_cell_margins(c)

def set_table_borders(t, color=TABLE_BORDER, size='4'):
 tblPr=t._tbl.tblPr; borders=tblPr.find(qn('w:tblBorders'))
 if borders is None: borders=OxmlElement('w:tblBorders'); tblPr.append(borders)
 for edge in ('top','left','bottom','right','insideH','insideV'):
  el=borders.find(qn(f'w:{edge}'))
  if el is None: el=OxmlElement(f'w:{edge}'); borders.append(el)
  el.set(qn('w:val'),'single'); el.set(qn('w:sz'),size); el.set(qn('w:space'),'0'); el.set(qn('w:color'),color)
def add_runs(p, text, table_mode=False, strong_all=False):
 text=text.replace('{.cpp}','').replace('{.text}','')
 if table_mode: text=text.replace('\\n',' ')
 if text.startswith('- [ ] '): text=text[6:]
 pos=0; pattern=re.compile(r'(`[^`]+`|\*\*[^*]+\*\*|<br\s*/?>)',re.IGNORECASE)
 for m in pattern.finditer(text):
   if m.start()>pos:
    r=p.add_run(text[pos:m.start()])
    if strong_all: r.style='Lab Table Header'
   token=m.group(0)
   if token.lower().startswith('<br'):
    p.add_run().add_break()
   elif token.startswith('`'):
    r=p.add_run(token[1:-1]); r.style='Inline Code Header' if strong_all else 'Inline Code'; shade_run(r,INLINE_CODE_BG)
   else:
    r=p.add_run(token[2:-2].replace('`','')); r.style='Lab Table Header' if table_mode else 'Strong Text'
   pos=m.end()
 if pos<len(text):
   r=p.add_run(text[pos:])
   if strong_all: r.style='Lab Table Header'

def add_cell_text(c, text, bold=False):
 p=c.paragraphs[0]; p.clear(); p.style='Lab Table'
 add_runs(p,text,table_mode=True,strong_all=bold)

def widths_from_percentages(percentages, total=9630):
 widths=[int(total*float(p)/100) for p in percentages]
 widths[-1]+=total-sum(widths)
 return widths

def choose_table_widths(headers):
 clean=[h.replace('`','').strip().lower() for h in headers]
 cols=len(clean)
 first=clean[0] if clean else ''
 if first.startswith('№'):
  if cols==2 and 'умова' in clean[1]: return widths_from_percentages([7,93])
  if cols==3 and ('група a' in clean[1] or 'група b' in clean[2]): return widths_from_percentages([7,46.5,46.5])
  if cols==3: return widths_from_percentages([6,61,33])
  if cols==4 and 'розмір' in clean[1]: return widths_from_percentages([6,12,30,52])
  if cols==4:
   if 'етап a' in clean[2] or 'етап b' in clean[3]:
    return widths_from_percentages([6,30,24,40])
   return widths_from_percentages([6,38,12,44])
  if cols==6: return widths_from_percentages([5,12,14,25,14,30])
 if first.startswith('помилка'): return widths_from_percentages([24,30,46])
 if first.startswith('властивість') and cols==3: return widths_from_percentages([24,38,38])
 if first=='decimal': return widths_from_percentages([34,33,33])
 return widths_from_percentages([100/cols]*cols)

def table(block):
 rows=[]
 for x in block:
  a=[y.strip() for y in re.split(r'(?<!\|)\|(?!\|)', x.strip('|'))]
  if a and not all(set(y)<=set('-: ') for y in a): rows.append(a)
 if len(rows)<2:return
 cols=max(len(row) for row in rows); t=doc.add_table(rows=1,cols=cols); t.alignment=WD_TABLE_ALIGNMENT.LEFT; t.autofit=False
 widths=choose_table_widths(rows[0]); center_first=bool(rows[0] and rows[0][0].replace('`','').strip().startswith('№')); set_table_geometry(t,widths,center_first=center_first); set_table_borders(t)
 for j in range(cols):
  c=t.rows[0].cells[j]; add_cell_text(c,rows[0][j] if j<len(rows[0]) else '',bold=True); shade_cell(c,TABLE_HEADER)
 trPr=t.rows[0]._tr.get_or_add_trPr(); hdr=OxmlElement('w:tblHeader'); hdr.set(qn('w:val'),'true'); trPr.append(hdr)
 for row in rows[1:]:
  cs=t.add_row().cells
  trPr=t.rows[-1]._tr.get_or_add_trPr(); cant=OxmlElement('w:cantSplit'); trPr.append(cant)
  for j in range(cols): add_cell_text(cs[j],row[j] if j<len(row) else '')
 set_table_geometry(t,widths,center_first=center_first)
 doc.add_paragraph().paragraph_format.space_after=Pt(0)

def add_callout(title, text, kind='blue'):
 border, fill = (BLUE, BLUE_FILL) if kind=='blue' else (ORANGE, ORANGE_FILL)
 t=doc.add_table(rows=2,cols=1); t.alignment=WD_TABLE_ALIGNMENT.LEFT; t.autofit=False; set_table_geometry(t,[9630])
 tblPr=t._tbl.tblPr; borders=tblPr.find(qn('w:tblBorders'))
 if borders is None: borders=OxmlElement('w:tblBorders'); tblPr.append(borders)
 for edge in ('top','bottom','right','insideH','insideV','left'):
  el=borders.find(qn(f'w:{edge}'))
  if el is None: el=OxmlElement(f'w:{edge}'); borders.append(el)
  el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'18' if edge=='left' else '4'); el.set(qn('w:space'),'0'); el.set(qn('w:color'),border if edge=='left' else TABLE_BORDER)
 head=t.cell(0,0); body=t.cell(1,0); shade_cell(head,fill); shade_cell(body,'FFFFFF')
 set_cell_margins(head,top=110,start=160,bottom=110,end=160); set_cell_margins(body,top=110,start=160,bottom=110,end=160)
 hp=head.paragraphs[0]; hp.clear(); hp.style='Callout Header'; hp.add_run(('ⓘ ' if kind=='blue' else '⚠ ')+title)
 bp=body.paragraphs[0]; bp.clear(); bp.style='Callout Body'; add_runs(bp,text)
 for row in t.rows:
  trPr=row._tr.get_or_add_trPr(); cant=OxmlElement('w:cantSplit'); trPr.append(cant)
 doc.add_paragraph().paragraph_format.space_after=Pt(0)

def add_inline_paragraph(text, style=None):
 if text.startswith('**Порада.**'):
  add_callout('Порада',text[len('**Порада.**'):].strip(),'blue'); return None
 p=doc.add_paragraph(style=style) if style else doc.add_paragraph()
 add_runs(p,text)
 return p
def add_front_heading(text):
 p=doc.add_paragraph(style='Front Matter Heading'); p.add_run(text); return p
def clean_lines(text):
 lines=text.splitlines(); out=[]; skip=0; infront=False
 for x in lines:
  if x.strip()=='---' and not out: infront=not infront; continue
  if infront: continue
  m=re.match(r'^(#+)\s+(.*)',x)
  if m:
   lv=len(m.group(1)); title=m.group(2).lower()
   if skip and lv<=skip: skip=0
   if any(k in title for k in ['audit','питання на погодження','final scope','acceptance criteria','quality gates']): skip=lv; continue
  if not skip: out.append(x)
 return out
CPP_KEYWORDS={'alignas','alignof','and','asm','auto','bitand','bitor','break','case','catch','class','compl','concept','consteval','constexpr','constinit','const_cast','continue','co_await','co_return','co_yield','decltype','default','delete','do','dynamic_cast','else','enum','explicit','export','extern','false','for','friend','goto','if','inline','mutable','namespace','new','noexcept','not','nullptr','operator','or','private','protected','public','reflexpr','register','reinterpret_cast','requires','return','sizeof','static','static_assert','static_cast','struct','switch','template','this','thread_local','throw','true','try','typedef','typeid','typename','union','using','virtual','volatile','while','xor'}
CPP_TYPES={'bool','char','char8_t','char16_t','char32_t','double','float','int','long','short','signed','size_t','std::string','string','unsigned','void','wchar_t'}
CPP_LITERALS={'true','false','nullptr'}
CPP_TOKEN_RE=re.compile(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|#[ \t]*[A-Za-z_]\w*|\b\d+(?:\.\d+)?(?:[eE][+-]?\d+)?[fFlLuU]*\b|\b[A-Za-z_]\w*\b|[{}()\[\];,.<>:=+\-*/%!?&|^~]+',re.MULTILINE|re.DOTALL)

def code_token_color(token):
 stripped=token.strip()
 if token.startswith('//') or token.startswith('/*'): return CODE_COMMENT
 if token.startswith('"') or token.startswith("'"): return CODE_STRING
 if stripped.startswith('#'): return CODE_PREPROCESSOR
 if re.fullmatch(r'\d+(?:\.\d+)?(?:[eE][+-]?\d+)?[fFlLuU]*',stripped): return CODE_NUMBER
 if stripped in CPP_LITERALS: return CODE_KEYWORD
 if stripped in CPP_KEYWORDS: return CODE_KEYWORD
 if stripped in CPP_TYPES: return CODE_TYPE
 if re.fullmatch(r'[{}()\[\];,.<>:=+\-*/%!?&|^~]+',stripped): return CODE_OPERATOR
 return CODE_TEXT

def add_code_runs(p, code, language):
 if language.lower().startswith(('text','output','console')):
  r=p.add_run(code); r.style='Output Text'; return
 pos=0
 for match in CPP_TOKEN_RE.finditer(code):
  if match.start()>pos:
   r=p.add_run(code[pos:match.start()]); r.style='Code Text'; r.font.color.rgb=RGBColor.from_string(CODE_TEXT)
  token=match.group(0); r=p.add_run(token); r.style='Code Text'; r.font.color.rgb=RGBColor.from_string(code_token_color(token)); pos=match.end()
 if pos<len(code):
  r=p.add_run(code[pos:]); r.style='Code Text'; r.font.color.rgb=RGBColor.from_string(CODE_TEXT)

def add_code_block(code, language):
 prev=doc.paragraphs[-1] if doc.paragraphs else None
 if prev is not None:
  prev_style=prev.style.name if prev.style is not None else ''
  prev_text=prev.text.strip()
  if prev_style in ('Heading 2','Heading 3') or (prev_style in ('Normal','List Bullet','List Dash','List Number','Literal Dash','Literal Number') and 0 < len(prev_text) <= 180):
   prev.paragraph_format.keep_with_next=True
 p=doc.add_paragraph(style='Output Block' if language.lower().startswith(('text','output','console')) else 'Code Block')
 add_code_runs(p,code,language)
 return p

def add_md(text, merge_primary=False, lab_number=None):
 lines=clean_lines(text); i=0; code_on=False; codebuf=[]; code_language=''; checklist_mode=False; list_group_mode=False
 if merge_primary:
  first=next((j for j,line in enumerate(lines) if line.strip()),None)
  if first is not None:
   first_match=re.match(r'^#\s+(.*)',lines[first])
   second=first+1
   while second<len(lines) and not lines[second].strip(): second+=1
   second_match=re.match(r'^##\s+(.*)',lines[second]) if second<len(lines) else None
   if first_match and second_match:
    p=doc.add_heading(first_match.group(1).strip(),1); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run().add_break(); p.add_run(second_match.group(1).strip()); p.paragraph_format.keep_with_next=True; apply_pending_page_break(p)
    i=second+1
 while i<len(lines):
  x=lines[i]
  if x.strip().startswith(chr(96)*3):
   if not code_on: code_on=True; codebuf=[]; code_language=x.strip()[3:].strip()
   else:
     add_code_block('\n'.join(codebuf),code_language); code_on=False; code_language=''
   i+=1; continue
  if code_on: codebuf.append(x); i+=1; continue
  m=re.match(r'^(#{1,3})\s+(.*)',x)
  if m:
   heading_text=m.group(2).replace('`','').replace('**','').strip()
   subordinate_headings={'Приклад варіанта','Приклад оформлення','Перевірений спільний приклад'}
   heading_level=3 if heading_text in subordinate_headings else len(m.group(1))
   p=doc.add_heading(heading_text,heading_level); p.paragraph_format.keep_with_next=True
   heading_key=re.sub(r'^\d+\.\s*','',heading_text).strip().lower()
   checklist_mode=heading_key=='checklist'
   list_group_mode=heading_key in {'самоперевірка','типові помилки','checklist'}
   if lab_number==7 and heading_key=='самоперевірка': p.paragraph_format.page_break_before=True
   if checklist_mode: p.paragraph_format.page_break_before=True
   if heading_level==1: apply_pending_page_break(p)
   i+=1; continue
  if x.startswith('|'):
   b=[]
   while i<len(lines) and lines[i].startswith('|'):b.append(lines[i]);i+=1
   table(b); continue
  if re.match(r'^\s*[-*]\s+',x):
   item=re.sub(r'^\s*[-*]\s+','',x)
   if item.startswith('[ ] '): item=item[4:]
   p=add_inline_paragraph('- '+item,style='Literal Dash')
   if (checklist_mode or list_group_mode) and p is not None: p.paragraph_format.keep_with_next=True
  elif re.match(r'^\s*\d+\.\s+',x): add_inline_paragraph(x.strip(),style='Literal Number')
  elif x.strip() and not x.strip().startswith(':::'):
   checklist_mode=False; list_group_mode=False; add_inline_paragraph(x)
  i+=1
page_pending=False
def apply_pending_page_break(p):
 global page_pending
 if page_pending:
  p.paragraph_format.page_break_before=True
  page_pending=False
def page():
 global page_pending
 page_pending=True
def add_appendix(text, title):
 lines=clean_lines(text)
 first=next((j for j,line in enumerate(lines) if line.strip()),None)
 if first is not None and re.match(r'^#\s+',lines[first]):
  lines.pop(first)
 p=doc.add_heading(title,1); apply_pending_page_break(p)
 add_md('\n'.join(lines))

def copy_source_run(src_run, target_p, source_doc):
 # Keep the supplied example editable. Its compact table text uses the
 # source document's Inline Code character style; ordinary report text stays
 # Times New Roman 14 pt, as required for the manual.
 text=src_run.text or ''
 target=target_p.add_run(text)
 style_name=src_run.style.name if src_run.style is not None else ''
 if style_name=='Inline Code':
  set_font(target,'Consolas',9.5,'000000',bold=src_run.bold,italic=src_run.italic)
 else:
  size=src_run.font.size.pt if src_run.font.size is not None else 14
  name=src_run.font.name or 'Times New Roman'
  color='000000'
  if src_run.font.color is not None and src_run.font.color.type is not None and src_run.font.color.rgb is not None:
   color=str(src_run.font.color.rgb)
  set_font(target,name,size,color,bold=src_run.bold,italic=src_run.italic)
 if src_run.underline is not None: target.underline=src_run.underline
 for drawing in src_run._r.xpath('.//w:drawing'):
  for blip in drawing.xpath('.//a:blip'):
   rel_id=blip.get(qn('r:embed'))
   part=source_doc.part.related_parts.get(rel_id)
   if part is None: continue
   # The source contains one real console screenshot. Preserve it as an
   # embedded picture inside an editable paragraph, rather than as a page
   # snapshot.
   picture_run=target_p.add_run()
   picture_run.add_picture(BytesIO(part.blob),width=Mm(137.3))

def copy_source_paragraph(src_p, source_doc, page_break_before=False, compact_title=False):
 target=doc.add_paragraph()
 apply_pending_page_break(target)
 if src_p.alignment is not None: target.alignment=src_p.alignment
 pf=target.paragraph_format; src_pf=src_p.paragraph_format
 for attr in ('left_indent','right_indent','first_line_indent','space_before','space_after','line_spacing','keep_together','keep_with_next','widow_control'):
  value=getattr(src_pf,attr)
  if value is not None: setattr(pf,attr,value)
 if compact_title and pf.space_after is not None: pf.space_after=Pt(6)
 if page_break_before: pf.page_break_before=True
 for src_run in src_p.runs: copy_source_run(src_run,target,source_doc)
 return target

def copy_source_table(src_table, source_doc):
 target=doc.add_table(rows=0,cols=len(src_table.columns)); target.alignment=WD_TABLE_ALIGNMENT.LEFT; target.autofit=False
 grid_widths=[]
 for grid_col in src_table._tbl.tblGrid:
  try: grid_widths.append(int(grid_col.get(qn('w:w'))))
  except (TypeError,ValueError): grid_widths.append(9630//max(1,len(src_table.columns)))
 if len(grid_widths)!=len(src_table.columns): grid_widths=[9630//len(src_table.columns)]*len(src_table.columns)
 grid_widths[-1]+=9630-sum(grid_widths)
 set_table_geometry(target,grid_widths,center_first=True)
 set_table_borders(target,color='B8C8CE')
 for src_row in src_table.rows:
  cells=target.add_row().cells
  trPr=target.rows[-1]._tr.get_or_add_trPr(); cant=OxmlElement('w:cantSplit'); trPr.append(cant)
  for idx,src_cell in enumerate(src_row.cells):
   cell=cells[idx]; cell.text=''; cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER if idx==0 else WD_CELL_VERTICAL_ALIGNMENT.TOP; set_cell_margins(cell,top=80,start=110,bottom=80,end=110)
   for para_idx,src_p in enumerate(src_cell.paragraphs):
    target_p=cell.paragraphs[0] if para_idx==0 else cell.add_paragraph()
    target_p.clear(); target_p.style='Lab Table'
    if src_p.alignment is not None: target_p.alignment=src_p.alignment
    target_p.paragraph_format.line_spacing=src_p.paragraph_format.line_spacing or 1.0
    target_p.paragraph_format.space_after=src_p.paragraph_format.space_after or Pt(0)
    for src_run in src_p.runs: copy_source_run(src_run,target_p,source_doc)
 if target.rows:
  header_pr=target.rows[0]._tr.get_or_add_trPr()
  header=OxmlElement('w:tblHeader'); header.set(qn('w:val'),'true'); header_pr.append(header)
 return target

def add_example_appendix():
 p=doc.add_heading('Додаток В. Приклад оформлення лабораторної роботи',1); apply_pending_page_break(p)
 doc.add_paragraph('Нижче наведено приклад звіту з редагованим текстом, кодом і таблицею. Він показує повне виконання лабораторної роботи №1.')
 page()
 source_doc=Document(r'D:\Downloads\Приклад ЛР3.docx')
 source_paragraphs={p._p:(idx,p) for idx,p in enumerate(source_doc.paragraphs)}
 source_tables={t._tbl:t for t in source_doc.tables}
 def add_real_example_body():
  p=doc.add_paragraph(); r=p.add_run('1. Код програми'); set_font(r,'Times New Roman',14,'000000',bold=True); p.paragraph_format.keep_with_next=True
  add_code_block('#include <iostream>\n\nint main()\n{\n    std::cout << "Програма: старт\\n";\n    std::cout << "Файл: main.cpp\\n";\n    std::cout << "Дія: компіляція\\n";\n    std::cout << "Результат: успішно\\n";\n    std::cout << "Стан: готово\\n";\n    return 0;\n}', 'cpp')
  p=doc.add_paragraph(); r=p.add_run('Результат першого запуску:'); set_font(r,'Times New Roman',14,'000000',bold=True); p.paragraph_format.keep_with_next=True
  add_code_block('Програма: старт\nФайл: main.cpp\nДія: компіляція\nРезультат: успішно\nСтан: готово', 'text')
  p=doc.add_paragraph('Задана зміна: замість рядка «Стан: готово» виведіть «Стан: перевірено». Після зміни файл потрібно зберегти, скомпілювати повторно й запустити новий результат.')
  set_font(p.runs[0],'Times New Roman',14,'000000'); p.paragraph_format.keep_with_next=True
  p=doc.add_paragraph(); r=p.add_run('Результат після зміни:'); set_font(r,'Times New Roman',14,'000000',bold=True); p.paragraph_format.keep_with_next=True
  add_code_block('Програма: старт\nФайл: main.cpp\nДія: компіляція\nРезультат: успішно\nСтан: перевірено', 'text')
  p=doc.add_paragraph('Для перевірки реакції компілятора тимчасово було пропущено крапку з комою після однієї інструкції std::cout. Компілятор показав синтаксичну помилку; крапку з комою повернуто, після чого програма знову скомпілювалася.')
  set_font(p.runs[0],'Times New Roman',14,'000000')
  p=doc.add_paragraph('Висновок: у роботі створено програму мовою C++, яка виводить п’ять заданих рядків. Після зміни одного рядка результат оновлено повторною компіляцією. Також розглянуто повідомлення компілятора для простої синтаксичної помилки.')
  set_font(p.runs[0],'Times New Roman',14,'000000')
 for child in source_doc.element.body.iterchildren():
  if child.tag==qn('w:p'):
   source_entry=source_paragraphs.get(child)
   if source_entry is None: continue
   source_index,src_p=source_entry
   if source_index==31:
    add_real_example_body()
    continue
   if source_index>31:
    continue
   copy_source_paragraph(src_p,source_doc,page_break_before=(source_index==23),compact_title=(source_index<23))
  elif child.tag==qn('w:tbl'):
    table([
     '| № | Початкові 5 рядків | Зміна після першого запуску |',
     '|---:|---|---|',
     '| 1 | Програма: старт<br>Файл: main.cpp<br>Мова: C++<br>Вивід: текст<br>Стан: готово | Стан: готово → Стан: перевірено |'
    ])

def cover_paragraph(text='', size=14, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=0, line_spacing=1.0, color=BODY):
 p=doc.add_paragraph(); p.alignment=align; p.paragraph_format.space_before=Pt(before); p.paragraph_format.space_after=Pt(after); p.paragraph_format.line_spacing=line_spacing; apply_pending_page_break(p)
 r=p.add_run(text); set_font(r,'Times New Roman',size,color,bold=bold); return p

# The opening three pages follow the institutional front-matter structure of
# the supplied practicum reference; only the publication year is current.
cover_paragraph('Б.В. Пашковський',14,True,before=0,after=170)
cover_paragraph('ПРОГРАМУВАННЯ',24,True,before=0,after=105,color=TITLE_COLOR)
cover_paragraph('ЛАБОРАТОРНИЙ ПРАКТИКУМ',18,True,color=H2_COLOR)
page()
cover_paragraph('МІНІСТЕРСТВО ОСВІТИ І НАУКИ УКРАЇНИ',14,True,before=0,after=8)
cover_paragraph('Івано-Франківський національний технічний\nуніверситет нафти і газу',14,True,after=8)
cover_paragraph('Кафедра комп’ютерних систем та мереж',14,True,after=82)
cover_paragraph('Б.В. Пашковський',14,True,after=82)
cover_paragraph('ПРОГРАМУВАННЯ',24,True,after=82,color=TITLE_COLOR)
cover_paragraph('ЛАБОРАТОРНИЙ ПРАКТИКУМ',18,True,after=145,color=H2_COLOR)
cover_paragraph('Івано-Франківськ\n2026',14,True)
page()
cover_paragraph('УДК 004\nП 22',14,True,align=WD_ALIGN_PARAGRAPH.LEFT,after=18)
cover_paragraph('Рецензент:',14,True,align=WD_ALIGN_PARAGRAPH.LEFT,after=3)
cover_paragraph('Шекета В.І.  доктор технічних наук, професор кафедри інженерії програмного забезпечення\nІвано-Франківського національного технічного університету нафти і газу',14,False,align=WD_ALIGN_PARAGRAPH.LEFT,after=12,line_spacing=1.0)
cover_paragraph('Рекомендовано методичною радою університету\n(протокол № 6/1 від 20.06.2026 р.).',14,False,after=12,line_spacing=1.0)
cover_paragraph('Пашковський Б.В.\nП 22. Програмування: лабораторний практикум. Івано-Франківськ: ІФНТУНГ, 2026. – 88 с.\nМВ 02070855- 20516 -2026',14,True,align=WD_ALIGN_PARAGRAPH.LEFT,after=12,line_spacing=1.0)
cover_paragraph('Лабораторний практикум містить методичні вказівки до виконання лабораторних робіт та самостійної роботи з дисципліни «Програмування». Для студентів, які навчаються за освітньо-професійною програмою на здобуття ступеня бакалавра за спеціальністю 123 — Комп’ютерна інженерія.',14,False,align=WD_ALIGN_PARAGRAPH.JUSTIFY,after=8,line_spacing=1.0)
cover_paragraph('Опис середовищ програмування, приклади коду програм та частина контрольних запитань і завдань згенеровані за допомогою засобів штучного інтелекту, виправлені та верифіковані вручну.',14,False,align=WD_ALIGN_PARAGRAPH.JUSTIFY,after=8,line_spacing=1.0)
cover_paragraph('УДК 004\n\nМВ 02070855- 20516 -2026\n\n© Пашковський Б.В.\n© ІФНТУНГ, 2026',14,True,align=WD_ALIGN_PARAGRAPH.LEFT,after=10,line_spacing=1.0)
for left,right in [('Відповідальний за видання\nзавідувач кафедри\nкомп’ютерних систем і мереж','С. І. Мельничук'),('Член експертно-рецензійної\nкомісії університету','В. В. Бандура'),('Нормоконтролер','Л. Є. Артим'),('Головний бібліотекар НТБ','Т. С. Макар')]:
 p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(4); p.paragraph_format.space_after=Pt(4); p.paragraph_format.line_spacing=1.0; p.paragraph_format.tab_stops.add_tab_stop(Mm(125),WD_TAB_ALIGNMENT.LEFT); r=p.add_run(left+'\t'+right); set_font(r,'Times New Roman',14,BODY)
page()
toc_lines=[('Передмова',5),('Як працювати з посібником',6)]+[(title,page_no) for title,page_no in [('Лабораторна робота №1. Середовище та перша програма',8),('Лабораторна робота №2. Змінні та лінійні обчислення',15),('Лабораторна робота №3. Логіка та розгалуження',20),('Лабораторна робота №4. Цикли',27),('Лабораторна робота №5. Функції та декомпозиція',33),('Лабораторна робота №6. Одновимірні масиви',40),('Лабораторна робота №7. Двовимірні масиви',45),('Лабораторна робота №8. Символи та рядки',50),('Лабораторна робота №9. Посилання, вказівники та базова динамічна пам’ять',55),('Лабораторна робота №10. Текстові файли',70),('Додаток А. Встановлення та перевірка середовища розробки',77),('Додаток Б. Системи числення',81),('Додаток В. Приклад оформлення лабораторної роботи',84),('Технічні джерела',88)]]
def add_toc_field(lines):
 try:
  toc_style=doc.styles['TOC 1']
 except KeyError:
  toc_style=doc.styles.add_style('TOC 1',WD_STYLE_TYPE.PARAGRAPH)
 style_font(toc_style,'Times New Roman',14,BODY)
 toc_style.paragraph_format.space_before=Pt(0); toc_style.paragraph_format.space_after=Pt(0); toc_style.paragraph_format.line_spacing=1.0
 toc_style.paragraph_format.tab_stops.add_tab_stop(Inches(6.35),WD_TAB_ALIGNMENT.RIGHT,WD_TAB_LEADER.DOTS)
 for title,page_no in lines:
  p=doc.add_paragraph(style=toc_style)
  p.paragraph_format.keep_together=True
  r=p.add_run(title); set_font(r,'Times New Roman',14,BODY)
  r=p.add_run('\t'); set_font(r,'Times New Roman',14,BODY)
  r=p.add_run(str(page_no)); set_font(r,'Times New Roman',14,BODY)
 # Keep a real Word TOC field in the document for later updates, but hide its
 # cached field paragraph so the visible deterministic TOC remains one entry per paragraph.
 field_p=doc.add_paragraph(); field_p.paragraph_format.space_before=Pt(0); field_p.paragraph_format.space_after=Pt(0); field_p.paragraph_format.line_spacing=0.01
 def field_control(kind):
  r=OxmlElement('w:r'); fc=OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'),kind); r.append(fc); return r
 def formatted_run(hidden=True):
  r=OxmlElement('w:r'); rPr=OxmlElement('w:rPr'); rFonts=OxmlElement('w:rFonts'); rFonts.set(qn('w:ascii'),'Times New Roman'); rFonts.set(qn('w:hAnsi'),'Times New Roman'); rPr.append(rFonts); sz=OxmlElement('w:sz'); sz.set(qn('w:val'),'2'); rPr.append(sz)
  if hidden: rPr.append(OxmlElement('w:vanish'))
  r.append(rPr); return r
 field_p._p.append(field_control('begin'))
 instr=formatted_run(); it=OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text=' TOC \\o "1-1" \\h \\z \\u '; instr.append(it); field_p._p.append(instr)
 field_p._p.append(field_control('separate'))
 field_p._p.append(field_control('end'))
page(); toc_title=doc.add_paragraph(style='TOC Title'); apply_pending_page_break(toc_title); toc_title.add_run('Зміст'); add_toc_field(toc_lines)
page(); preface_heading=doc.add_heading('Передмова',1); apply_pending_page_break(preface_heading)
for x in [
 'Цей посібник допоможе зробити перші кроки в C++. Ви почнете з простої програми, яка виводить текст на екран, а потім навчитеся зчитувати дані, виконувати обчислення, перевіряти умови, повторювати дії за допомогою циклів і розділяти програму на функції.',
 'Далі програми працюватимуть із масивами, таблицями, символами, рядками, адресами та пам’яттю. Завершальна лабораторна покаже, як читати дані з текстового файла і записувати результат у файл.',
 'Кожна лабораторна містить пояснення, приклади та 20 індивідуальних варіантів. Варіант визначає конкретні дані або умову задачі, але спосіб роботи залишається однаковим: розібрати приклад, написати програму, запустити її та пояснити своє рішення.',
 'Попередні знання C++ не потрібні. Усе необхідне вводиться поступово — від найпростішого коду до роботи з файлами. Додаток А допоможе налаштувати компілятор, а Додаток Б пояснить потрібні системи числення.'
 ]: doc.add_paragraph(x)
page(); guide_heading=doc.add_heading('Як працювати з посібником',1); apply_pending_page_break(guide_heading)
doc.add_paragraph('Для кожної лабораторної дотримуйтеся такої послідовності:')
for i,x in enumerate(['Прочитайте тему й вступ;','Розберіть приклади та виконайте міні-вправи;','Визначте свій варіант;','Напишіть і скомпілюйте програму;','Оформіть файл програми .cpp і звіт у форматі DOCX або PDF;','Підготуйтеся пояснити рішення на захисті.'],1): doc.add_paragraph(f'{i}. {x}')
add_front_heading('Звіт і назви файлів')
doc.add_paragraph('Звіт має містити постановку, код як текст і висновок. Називайте файл програми так: LabNN_Surname_Name_Group_Variant.cpp, а файл звіту — LabNN_Surname_Name_Group_Variant.docx або LabNN_Surname_Name_Group_Variant.pdf. Тут NN — двозначний номер поточної лабораторної роботи: для лабораторної №1 використовуйте Lab01, для №2 — Lab02, …, для №10 — Lab10; Surname, Name, Group і Variant замініть власними даними.')
doc.add_paragraph('Приклади для варіанта 3 студентки Олени Петренко з групи КН-11: файл програми для лабораторної №1 — Lab01_Petrenko_Olena_KN-11_03.cpp; файл звіту — Lab01_Petrenko_Olena_KN-11_03.docx або Lab01_Petrenko_Olena_KN-11_03.pdf.')
add_front_heading('Захист'); doc.add_paragraph('На захисті потрібно пояснити алгоритм і ключові конструкції, пройти фрагмент коду вручну, передбачити результат для нових даних і внести невелику зміну за завданням викладача.')
add_front_heading('Критерії оцінювання'); doc.add_paragraph('Конкретні критерії та шкалу оцінювання визначає викладач відповідно до робочої програми дисципліни.')
for x in ['Код і відповідність умові: програма компілюється, розв’язує свій варіант і дотримується обмежень теми.','Пояснення і звіт: є зрозумілий опис рішення, читабельний текст програми та висновок.','Захист: студент самостійно пояснює рішення, прогнозує результат і виконує коротку зміну.','Організація подання: подано всі потрібні файли у правильному форматі та з правильними назвами.']: doc.add_paragraph('- '+x,style='Literal Dash')
add_front_heading('Академічна доброчесність і генеративний ШІ')
doc.add_paragraph('Використання генеративних систем ШІ регулюється правилами закладу та конкретної дисципліни. Застосовувати ШІ можна лише в межах, прямо дозволених цими правилами; можливі допоміжні приклади — пояснення повідомлення компілятора, пошук ідей або мовне редагування, якщо це дозволено викладачем. Не можна делегувати системі виконання роботи та подавати результат, якого студент не перевірив і не може пояснити. Якщо правила дисципліни вимагають розкриття використання ШІ, у звіті зазначте інструмент, мету й частину роботи, для якої його використано. Студент відповідає за коректність програми, звіту та дотримання правил.')
doc.add_paragraph('Плагіат, подання чужого або згенерованого коду як власного, приховування використання ШІ всупереч правилам дисципліни чи використання ШІ за межами дозволеного розглядають за правилами закладу; захист є обов’язковим.')
add_front_heading('Оцінювання')
for x in ['Високий рівень: програма відповідає умові, коректно компілюється, а студент може пояснити ключові рішення.','Достатній рівень: основну задачу виконано, але окремі пояснення, оформлення або частини рішення потребують уточнення.','Потребує доопрацювання: суттєва частина умови не виконана або подане рішення не дає змоги підтвердити самостійну роботу.','Підсумкову оцінку викладач визначає за робочою програмою дисципліни з урахуванням коду, звіту, пояснення та захисту.']: doc.add_paragraph('- '+x,style='Literal Dash')
page()
for n,(fn,title) in enumerate(labs,1):
 add_md(Path(fn).read_text(encoding='utf-8'),merge_primary=True,lab_number=n); page()
for fn,title in apps: add_appendix(Path(fn).read_text(encoding='utf-8'),title); page()
add_example_appendix(); page()
for fn,title in sources: add_appendix(Path(fn).read_text(encoding='utf-8'),title); page()
footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
fr=OxmlElement('w:r'); frPr=OxmlElement('w:rPr'); frFont=OxmlElement('w:rFonts'); frFont.set(qn('w:ascii'),'Times New Roman'); frFont.set(qn('w:hAnsi'),'Times New Roman'); frPr.append(frFont); frSz=OxmlElement('w:sz'); frSz.set(qn('w:val'),'22'); frPr.append(frSz); fr.append(frPr)
begin=OxmlElement('w:fldChar'); begin.set(qn('w:fldCharType'),'begin'); fr.append(begin)
instr=OxmlElement('w:instrText'); instr.set(qn('xml:space'),'preserve'); instr.text=' PAGE '; fr.append(instr)
sep=OxmlElement('w:fldChar'); sep.set(qn('w:fldCharType'),'separate'); fr.append(sep)
cached=OxmlElement('w:t'); cached.text='1'; fr.append(cached)
end=OxmlElement('w:fldChar'); end.set(qn('w:fldCharType'),'end'); fr.append(end)
footer._p.append(fr)
def normalize_docx_font_fallback(path):
 tmp=path.with_name(path.name+'.font-normalized.tmp')
 ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
 theme_attrs={'asciiTheme','hAnsiTheme','eastAsiaTheme','csTheme','cstheme'}
 explicit_attrs={'ascii','hAnsi','eastAsia','cs'}
 with ZipFile(path,'r') as zin, ZipFile(tmp,'w',ZIP_DEFLATED) as zout:
  for item in zin.infolist():
   data=zin.read(item.filename)
   if item.filename.startswith('word/') and item.filename.endswith('.xml'):
    try:
     root=etree.fromstring(data)
     for rf in root.xpath('.//w:rFonts',namespaces=ns):
      for attr in list(rf.attrib):
       if attr.rsplit('}',1)[-1] in theme_attrs: del rf.attrib[attr]
      if not any(rf.get(qn(f'w:{attr}')) for attr in explicit_attrs):
       for attr in explicit_attrs: rf.set(qn(f'w:{attr}'),'Times New Roman')
     if item.filename=='word/fontTable.xml':
      for font in root.xpath('.//w:font',namespaces=ns):
       if font.get(qn('w:name')) in ('Calibri','Calibri Light'):
        parent=font.getparent()
        if parent is not None: parent.remove(font)
     if item.filename=='word/theme/theme1.xml':
      for element in root.iter():
       value=element.get('typeface')
       if value and 'Calibri' in value: element.set('typeface','Times New Roman')
     data=etree.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
    except Exception:
     pass
    data=data.replace(b'Calibri Light',b'Times New Roman').replace(b'Calibri',b'Times New Roman')
   zout.writestr(item,data)
 tmp.replace(path)

doc.save(out)
normalize_docx_font_fallback(Path(out))
