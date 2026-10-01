"""Repair visual defects found during Phase5 rendering; preserve all evidence values."""
from pathlib import Path
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
R=Path('E:/Thesis');W=R/'working/SKRIPSI_MASTER_WORKING.docx';d=Document(W)
# Reset inherited first-line indentation and justification that fragmented short numbers.
for table in d.tables:
 for row in table.rows:
  for cell in row.cells:
   for para in cell.paragraphs:
    if para.style.name.startswith('Heading'):para.style='Normal'
    if table not in d.tables[:2]:
     f=para.paragraph_format;f.first_line_indent=Pt(0);f.left_indent=Pt(0);f.right_indent=Pt(0)
     para.alignment=WD_ALIGN_PARAGRAPH.LEFT
# Compact each exact-metric abstract to a single readable page; no number removed.
in_abstract=False
for para in d.paragraphs:
 if para.text in ['ABSTRAK','ABSTRACT']:in_abstract=True;continue
 if para.text=='DAFTAR ISI':in_abstract=False
 if in_abstract and para.text.strip():
  f=para.paragraph_format;f.line_spacing=1.10;f.space_after=Pt(6);f.space_before=Pt(0)
  for run in para.runs:run.font.size=Pt(11)
  if any(para.text.startswith(name+':') for name in ['LSTM','GRU','XGBoost','Random Forest']):
   f.first_line_indent=Pt(0);para.alignment=WD_ALIGN_PARAGRAPH.LEFT
# Audit caution should not inflate the inherited literature mapping over three pages.
for table in d.tables:
 if len(table.columns)==5 and 'Peneliti' in table.cell(0,1).text:
  for row in table.rows[1:5]:row.cells[-1].text='Identitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.'
  for row in table.rows:
   for cell in row.cells:
    for para in cell.paragraphs:
     f=para.paragraph_format;f.first_line_indent=Pt(0);f.line_spacing=1.0;f.space_after=Pt(3);f.space_before=Pt(3);para.alignment=WD_ALIGN_PARAGRAPH.LEFT
     for run in para.runs:run.font.size=Pt(9)
# State return units exactly as the frozen pct_change implementation.
for table in d.tables:
 for row in table.rows:
  if len(row.cells)==3 and row.cells[1].text=='Daily_Return':row.cells[2].text='Return fraksional Close.pct_change()'

# Keep inherited equation labels with their formulas (content unchanged).
import re
from docx.oxml import OxmlElement
for para in d.paragraphs:
 if re.fullmatch(r'\(2\.\d+\)',para.text.strip()):para.paragraph_format.keep_with_next=True
 if para.text.startswith('Target_Close = Close.shift(-1)'):
  para.alignment=WD_ALIGN_PARAGRAPH.LEFT;para.paragraph_format.first_line_indent=Pt(0);para.paragraph_format.line_spacing=1.0
# Fit all exact R2 digits on one line, without rounding or truncation.
for table in d.tables:
 if len(table.columns)==5 and table.cell(0,0).text=='Metrik':
  for row in table.rows:
   for cell in row.cells:
    mar=OxmlElement('w:tcMar')
    for side in ['left','right']:
     el=OxmlElement('w:'+side);el.set(qn('w:w'),'30');el.set(qn('w:type'),'dxa');mar.append(el)
    pr=cell._tc.get_or_add_tcPr();existing=pr.find(qn('w:tcMar'))
    if existing is not None:pr.remove(existing)
    pr.append(mar)
  for cell in table.rows[4].cells:
   for para in cell.paragraphs:
    for run in para.runs:run.font.size=Pt(8)

d.save(W)
print('Visual layout patch saved')
