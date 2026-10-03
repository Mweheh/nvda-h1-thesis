from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from difflib import SequenceMatcher
import json
R=Path('E:/Thesis');N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def fields(p):
 with ZipFile(p) as z:return E.fromstring(z.read('word/document.xml')).xpath('//w:instrText/text()',namespaces=N)
a=fields(R/'logs/phase6r_v3_local_candidate.docx');b=fields(R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx');diff=[]
for tag,i,j,k,l in SequenceMatcher(a=a,b=b,autojunk=False).get_opcodes():
 if tag!='equal':diff.append({'operation':tag,'before':a[i:j],'after':b[k:l],'before_indices':[i,j],'after_indices':[k,l]})
(R/'logs/phase6r_v3_manual_save_field_diff.json').write_text(json.dumps(diff,indent=2)+'\n');print(json.dumps(diff,indent=2),flush=True)
