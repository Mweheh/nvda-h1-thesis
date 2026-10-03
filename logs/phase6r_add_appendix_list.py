from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
import json,hashlib
R=Path('E:/Thesis');W=R/'working/SKRIPSI_MASTER_WORKING.docx';N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def q(t):return '{'+N['w']+'}'+t
def text(e):return ''.join(e.xpath('.//w:t/text()',namespaces=N))
with ZipFile(W) as z:parts={n:z.read(n) for n in z.namelist()};infos=z.infolist()
d=E.fromstring(parts['word/document.xml']);body=d.find('w:body',N);B=list(body)
assert not any(text(x)=='DAFTAR LAMPIRAN' for x in B)
anchor=next(x for x in B if text(x)=='BAB I PENDAHULUAN');template=next(x for x in B if text(x)=='DAFTAR TABEL')
heading=deepcopy(template)
for child in list(heading):
 if child.tag!=q('pPr'):heading.remove(child)
r=E.SubElement(heading,q('r'));rp=E.SubElement(r,q('rPr'));E.SubElement(rp,q('sz')).set(q('val'),'24');E.SubElement(rp,q('szCs')).set(q('val'),'24');E.SubElement(r,q('t')).text='DAFTAR LAMPIRAN'
pr=heading.find('w:pPr',N)
if pr.find('w:pageBreakBefore',N) is None:E.SubElement(pr,q('pageBreakBefore'))
jc=pr.find('w:jc',N)
if jc is None:jc=E.SubElement(pr,q('jc'))
jc.set(q('val'),'center');anchor.addprevious(heading)
p=E.Element(q('p'));pr=E.SubElement(p,q('pPr'));E.SubElement(pr,q('spacing')).set(q('line'),'240')
def field(el,code,hidden=False):
 for tag,value in [('fldChar','begin'),('instrText',code),('fldChar','separate'),('fldChar','end')]:
  r=E.SubElement(el,q('r'))
  if hidden:E.SubElement(E.SubElement(r,q('rPr')),q('vanish'))
  node=E.SubElement(r,q(tag))
  if tag=='fldChar':node.set(q('fldCharType'),value)
  else:node.text=value;node.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
field(p,' TOC \\f A \\h \\z ');anchor.addprevious(p)
entries=[]
in_appendices=False
for el in B:
 if text(el)=='LAMPIRAN':in_appendices=True
 if in_appendices and text(el).startswith(('Lampiran 1.','Lampiran 2.','Lampiran 3.')):
  title=text(el);entries.append(title);field(el,' TC "'+title+'" \\f A \\l 1 ',True)
assert len(entries)==3
workflow_hits=0
for node in d.xpath('.//w:t',namespaces=N):
 if node.text and 'dalam kode yang diperbaiki' in node.text:
  node.text=node.text.replace('dalam kode yang diperbaiki','pada wilayah pre-test');workflow_hits+=1
assert workflow_hits==1,workflow_hits
new=E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True)
with ZipFile(W,'w',ZIP_DEFLATED) as z:
 for info in infos:z.writestr(info,new if info.filename=='word/document.xml' else parts[info.filename])
record={'reason':'Guide P398–400 requires appendix list with matching titles and page locators; baseline had no list','original':'No appendix list; existing TOC/figure/table caches populated','replacement':'One new appendix-list heading/TOC field and three hidden TC entries; existing lists untouched','style_impact':'No global styles changed; new heading alone uses 12pt/center per P400; existing appendix properties unchanged','status':'Added, native Word refresh pending','entries':entries,'sha256':hashlib.sha256(W.read_bytes()).hexdigest()}
(R/'logs/phase6r_appendix_list.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
with (R/'PHASE6_RECOVERY_CHANGESET.md').open('a',encoding='utf-8') as f:f.write('\n## Required appendix list\n\nCategory: SOP-INFORMED REQUIRED TEXT CHANGES / specific new formatting.\n\nLocation: after existing List of Tables, before BAB I; existing Lampiran 1–3 headings.\n\nPhase 5 original: no appendix list.\n\nValidated replacement: one new DAFTAR LAMPIRAN heading and native Word TOC field collecting three hidden TC entries with identical appendix titles.\n\nReason/evidence: Guide P398–400 requires this list and matching page locators.\n\nLayout impact: one additional front-matter page; 12pt/center only on the newly added heading. Existing TOC/list structures, cached contents, appendix paragraph/run properties, global styles and all images retained.\n\nStatus: APPLIED; native Word population and page review required.\n')
print(json.dumps(record,ensure_ascii=False))