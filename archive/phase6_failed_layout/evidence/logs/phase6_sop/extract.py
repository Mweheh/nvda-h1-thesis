from pathlib import Path
import zipfile,json,hashlib
from docx import Document
from pypdf import PdfReader
from lxml import etree
root=Path('E:/Thesis'); out=root/'logs/phase6_sop';out.mkdir(parents=True,exist_ok=True)
zpath=root/'SOP Jur TI-20260916T171732Z-1-001.zip';before=hashlib.sha256(zpath.read_bytes()).hexdigest(); manifest=[]
with zipfile.ZipFile(zpath) as z:
 for i,m in enumerate(z.infolist()):
  dest=(out/'extracted'/m.filename).resolve()
  if not dest.is_relative_to((out/'extracted').resolve()):raise ValueError(m.filename)
  manifest.append({'index':i,'name':m.filename,'size':m.file_size})
  if m.is_dir():dest.mkdir(parents=True,exist_ok=True);continue
  dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(z.read(m))
  ext=dest.suffix.lower();txt=out/f'{i:02d}_{dest.stem}.txt'
  if ext=='.docx':
   d=Document(dest);lines=[f'P{j+1}: {p.text}' for j,p in enumerate(d.paragraphs)]
   for ti,t in enumerate(d.tables):
    for ri,r in enumerate(t.rows):lines.append(f'T{ti+1}R{ri+1}: '+ ' | '.join(c.text for c in r.cells))
   txt.write_text('\n'.join(lines),encoding='utf-8')
  elif ext=='.pdf':
   p=PdfReader(dest);txt.write_text('\n'.join(f'\n=== PAGE {j+1} ===\n'+(x.extract_text() or '') for j,x in enumerate(p.pages)),encoding='utf-8')
(out/'archive_manifest.json').write_text(json.dumps({'sha256':before,'members':manifest},ensure_ascii=False,indent=2),encoding='utf-8')
p=root/'working/SKRIPSI_MASTER_WORKING.docx';d=Document(p)
(out/'manuscript_text.txt').write_text('\n'.join(f'P{j+1} [{x.style.name}]: {x.text}' for j,x in enumerate(d.paragraphs)),encoding='utf-8')
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with zipfile.ZipFile(p) as z:
 for name in z.namelist():
  if name in ['word/document.xml','word/styles.xml','word/settings.xml'] or name.startswith(('word/header','word/footer')):
   (out/('manuscript_'+name.replace('/','_'))).write_bytes(z.read(name))
summary={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'paragraphs':len(d.paragraphs),'tables':len(d.tables),'sections':[],'styles':[]}
for s in d.sections:
 summary['sections'].append({'width_cm':s.page_width.cm,'height_cm':s.page_height.cm,'margins_cm':{'top':s.top_margin.cm,'bottom':s.bottom_margin.cm,'left':s.left_margin.cm,'right':s.right_margin.cm},'xml':s._sectPr.xml})
for st in d.styles:
 if st.type==1:summary['styles'].append({'name':st.name,'base':st.base_style.name if st.base_style else None,'font':st.font.name,'pt':st.font.size.pt if st.font.size else None,'bold':st.font.bold,'italic':st.font.italic,'alignment':str(st.paragraph_format.alignment),'line_spacing':str(st.paragraph_format.line_spacing),'before_pt':st.paragraph_format.space_before.pt if st.paragraph_format.space_before else None,'after_pt':st.paragraph_format.space_after.pt if st.paragraph_format.space_after else None,'first_line_cm':st.paragraph_format.first_line_indent.cm if st.paragraph_format.first_line_indent else None})
(out/'manuscript_xml_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(manifest,ensure_ascii=False,indent=2));print('archive hash',before,'unchanged',before==hashlib.sha256(zpath.read_bytes()).hexdigest());print('manuscript',summary['sha256'])
