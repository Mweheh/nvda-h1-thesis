from pathlib import Path
from docx import Document
from docx.oxml.ns import qn
from docx.shared import Cm,Pt
p=Path('E:/Thesis/working/SKRIPSI_MASTER_WORKING.docx');d=Document(p);title=d.paragraphs[0].text
for x in d.paragraphs:
 for n in x._p.iter(qn('w:t')):
  if n.text and 'Tabel III-5 dan 3.6' in n.text:n.text=n.text.replace('Tabel III-5 dan 3.6','Tabel III-5 dan III-6')
 if x.text==title:
  x.paragraph_format.line_spacing=1;x.paragraph_format.first_line_indent=Cm(0)
  for r in x.runs:r.font.size=Pt(14)
foreword=False
for x in d.paragraphs:
 if x.text.startswith('BAB I\n'):break
 if x.text=='KATA PENGANTAR':foreword=True;continue
 if x.text=='DAFTAR ISI':foreword=False
 x.paragraph_format.line_spacing=2 if foreword else 1
 x.paragraph_format.first_line_indent=Cm(1.25 if foreword else 0)
d.save(p)
