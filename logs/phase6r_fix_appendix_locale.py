from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json,hashlib,winreg
R=Path('E:/Thesis');W=R/'working/SKRIPSI_MASTER_WORKING.docx';N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with winreg.OpenKey(winreg.HKEY_CURRENT_USER,r'Control Panel\International') as k:sep=winreg.QueryValueEx(k,'sList')[0]
assert sep==';'
old=W.read_bytes();before=hashlib.sha256(old).hexdigest();assert before=='ae8d4e52a66b20d446ef741ce026d96914e77d40e4b672fff4a8941cadef2604'
with ZipFile(W) as z:infos=z.infolist();parts={i.filename:z.read(i.filename) for i in infos}
d=E.fromstring(parts['word/document.xml']);codes=[x for x in d.xpath('//w:instrText',namespaces=N) if 'Phase6R Appendix Entry,1' in (x.text or '')];assert len(codes)==1
oldcode=codes[0].text;codes[0].text=oldcode.replace('Phase6R Appendix Entry,1','Phase6R Appendix Entry;1');parts['word/document.xml']=E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True)
with ZipFile(W,'w') as z:
 for i in infos:z.writestr(i,parts[i.filename])
record={'status':'STRUCTURAL_FIX_PASS_NATIVE_POPULATION_PENDING','before_sha256':before,'after_sha256':hashlib.sha256(W.read_bytes()).hexdigest(),'host_list_separator':sep,'before_code':oldcode,'after_code':codes[0].text,'only_changed_part':'word/document.xml','only_semantic_change':'Comma to semicolon in isolated appendix TOC style-level mapping','primary_basis':'https://learn.microsoft.com/en-us/openspecs/office_standards/ms-oi29500/68f1577f-0efe-453b-bad9-cfd69f740b30','native_QA':'Manual full field refresh/PDF export required; cached entry/page number not fabricated'}
(R/'logs/phase6r_appendix_locale_fix.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))