from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json,copy,hashlib
R=Path('E:/Thesis');N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};q=lambda x:'{'+N['w']+'}'+x;tx=lambda p:''.join(p.xpath('.//w:t/text()',namespaces=N))
def read(p):
 with ZipFile(p) as z:return z.infolist(),{n:z.read(n) for n in z.namelist()}
def tree(e):
 if e is None:return None
 return(e.tag,tuple(sorted((k,v) for k,v in e.attrib.items() if not E.QName(k).localname.startswith('rsid'))),e.text if (e.text or '').strip() else None,tuple(tree(c) for c in e if E.QName(c).localname not in ['rsid','lastRenderedPageBreak']))
_,a=read(R/'logs/phase6r_v3_before_local_repairs.docx');infos,b=read(R/'logs/phase6r_v3_local_candidate.docx');sa=E.fromstring(a['word/styles.xml']);sb=E.fromstring(b['word/styles.xml']);changed=[]
for s in sa.findall('w:style',N):
 sid=s.get(q('styleId'));other=sb.find('w:style[@w:styleId="'+sid+'"]',N)
 if tree(s)!=tree(other):changed.append(sid)
print('POST_NATIVE_CHANGED_STYLE_IDS',changed)
d=E.fromstring(b['word/document.xml']);target=next(p for p in d.findall('.//w:p',N) if tx(p).startswith('2.1.2 Analisis Teknikal') and p.find('w:pPr/w:pStyle',N).get(q('val'))=='TOC3')
print('TARGET_RIGHT_INDENT',[dict(e.attrib) for e in target.findall('w:pPr/w:ind',N)])
assert changed in [[],['TOC3']],changed
if changed:
 b['word/styles.xml']=a['word/styles.xml'];pr=target.find('w:pPr',N);ind=pr.find('w:ind',N)
 if ind is None:ind=E.SubElement(pr,q('ind'))
 ind.set(q('right'),'720');tabs=pr.find('w:tabs',N)
 if tabs is None:tabs=E.SubElement(pr,q('tabs'))
 tab=E.SubElement(tabs,q('tab'));tab.set(q('val'),'right');tab.set(q('leader'),'dot');tab.set(q('pos'),'7927')
 print('REVERTED_AUTOMATIC_TOC3_STYLE_UPDATE; fix stays direct on one entry only')
# Additional confirmed Phase6R-introduced run-boundary space, preserving run formatting.
hits=[]
for p in d.findall('.//w:p',N):
 if 'Forgetgate' in tx(p):
  nodes=p.xpath('.//w:t',namespaces=N);at=tx(p).index('Forgetgate')+6;off=0
  for node in nodes:
   end=off+len(node.text or '')
   if off<=at<=end:j=at-off;node.text=(node.text or '')[:j]+' '+(node.text or '')[j:];node.set('{http://www.w3.org/XML/1998/namespace}space','preserve');break
   off=end
  hits.append(tx(p))
assert len(hits)==1
b['word/document.xml']=E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True)
with ZipFile(R/'logs/phase6r_v3_local_candidate.docx','w') as z:
 for info in infos:z.writestr(info,b[info.filename])
rec={'status':'EXTRA_SPACE_FIXED_SCOPE_VALIDATION_PENDING','post_native_style_change_ids':changed,'automatic_style_reverted':bool(changed),'Forgetgate_correction':hits,'candidate_sha256':hashlib.sha256((R/'logs/phase6r_v3_local_candidate.docx').read_bytes()).hexdigest()};(R/'logs/phase6r_v3_extra_space.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(rec,ensure_ascii=False,indent=2))
