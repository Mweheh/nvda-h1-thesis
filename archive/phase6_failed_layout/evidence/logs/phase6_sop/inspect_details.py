from pathlib import Path
import json,re,zipfile,collections
from docx import Document
from lxml import etree
out=Path('E:/Thesis/logs/phase6_sop');d=Document('E:/Thesis/working/SKRIPSI_MASTER_WORKING.docx')
def prop(p,name):
 v=getattr(p.paragraph_format,name)
 if v is not None:return str(v)
 s=p.style
 while s:
  v=getattr(s.paragraph_format,name)
  if v is not None:return str(v)
  s=s.base_style
 return None
print('BODY_EFFECTIVE',collections.Counter((p.style.name,prop(p,'line_spacing'),prop(p,'first_line_indent')) for p in d.paragraphs if p.text))
for i,p in enumerate(d.paragraphs):
 if p.style.name.startswith('Heading') or re.match(r'^(Tabel|Gambar|Lampiran|DAFTAR) ',p.text) or 'Hipotesis' in p.text:
  print(f'P{i+1}',p.style.name,repr(p.text[:220]), 'align',prop(p,'alignment'),'space',prop(p,'line_spacing'),'runpt',[(r.text[:15],r.font.size.pt if r.font.size else None,r.font.name,r.font.bold) for r in p.runs][:4])
print('TABLES',len(d.tables))
for i,t in enumerate(d.tables):print('T',i+1,'rows',len(t.rows),'style',t.style.name,'firstrow',[c.text[:70] for c in t.rows[0].cells])
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with zipfile.ZipFile('E:/Thesis/working/SKRIPSI_MASTER_WORKING.docx') as z:
 xml=etree.fromstring(z.read('word/document.xml'))
 print('SECT',len(xml.xpath('//w:sectPr',namespaces=ns)),'FIELDS',xml.xpath('//w:instrText/text()',namespaces=ns),'DRAWINGS',len(xml.xpath('//w:drawing',namespaces=ns)))
 print('HDR_FTR',[n for n in z.namelist() if n.startswith(('word/header','word/footer'))])
print('GUIDE_ADMIN_AND_FRAME')
g=(out/'20_Panduan Skripsi 2017-rev2.txt').read_text(encoding='utf-8').splitlines()
print('\n'.join(g[32:109]));print('\n'.join(g[330:407]));print('FORM2023');print((out/'09_Lampiran - SOP Proposal dan Skripsi - rev4.txt').read_text(encoding='utf-8'))
print('2021_KEY')
t=(out/'21_SOP Proposal dan Skripsi - 2021-rev2.txt').read_text(encoding='utf-8')
for x in ['SULIET','seminar','SJIA','softcopy','plagiat','PDDIKTI','konsultasi','memuat']:
 for m in list(re.finditer(x,t,re.I))[:4]:print(x,repr(t[max(0,m.start()-100):m.end()+180]))
