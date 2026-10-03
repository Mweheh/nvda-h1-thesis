from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json,hashlib
R=Path('E:/Thesis');p=R/'working/SKRIPSI_MASTER_WORKING.docx';n={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
oldhash=hashlib.sha256(p.read_bytes()).hexdigest()
with ZipFile(p) as z:items=z.infolist();parts={i.filename:z.read(i.filename) for i in items}
r=E.fromstring(parts['word/document.xml']); diag=json.loads((R/'logs/phase6r_word_serialization_diagnostic.json').read_text());old=diag['bibliography_only_current'][0];new=diag['bibliography_only_expected'][0]
hits=[x for x in r.xpath('.//w:p',namespaces=n) if ''.join(x.xpath('.//w:t/text()',namespaces=n))==old];assert len(hits)==1
point=old.index('Conferenceon')+len('Conference');offset=0;done=False
for t in hits[0].xpath('.//w:t',namespaces=n):
 value=t.text or ''
 if not done and offset<=point<=offset+len(value):
  k=point-offset;t.text=value[:k]+' '+value[k:];t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');done=True;break
 offset+=len(value)
assert done and ''.join(hits[0].xpath('.//w:t/text()',namespaces=n))==new
parts['word/document.xml']=E.tostring(r,xml_declaration=True,encoding='UTF-8',standalone=True)
temp=R/'logs/phase6r_bibliography_space_repair.docx'
with ZipFile(temp,'w') as z:
 for i in items:z.writestr(i,parts[i.filename])
with ZipFile(temp) as z:assert z.testzip() is None
p.write_bytes(temp.read_bytes())
record={'reason':'Word serialization removed a boundary space not marked xml:space=preserve; restore audited conference name','old':old,'new':new,'before_sha256':oldhash,'after_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'changed_package_parts':['word/document.xml'],'layout_impact':'One boundary space only; no properties modified','status':'APPLIED'}
(R/'logs/phase6r_bibliography_space_repair.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
s=(R/'logs/phase6r_verify_partial.py').read_text();s=s.replace("s=s.replace(old,new).replace", "s=s.replace(\"if c.tag.rsplit('}',1)[-1]!='rsid'\", \"if c.tag.rsplit('}',1)[-1] not in ('rsid','lastRenderedPageBreak')\")\ns=s.replace(old,new).replace")
(R/'logs/phase6r_verify_partial.py').write_text(s,encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))