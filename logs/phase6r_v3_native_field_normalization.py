from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json
R=Path('E:/Thesis');N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};out={}
for name in ['logs/phase6r_v3_local_candidate.docx','working/SKRIPSI_MASTER_NUMBERED_WORKING.docx']:
 with ZipFile(R/name) as z:
  d=E.fromstring(z.read('word/document.xml'));simple=[{'instr':x.get('{'+N['w']+'}instr'),'text':''.join(x.xpath('.//w:t/text()',namespaces=N))} for x in d.xpath('//w:fldSimple',namespaces=N)];caps=[E.tostring(p,encoding='unicode') for p in d.xpath('//w:p',namespaces=N) if ''.join(p.xpath('.//w:t/text()',namespaces=N)).startswith('Gambar 2.1')]
  out[name]={'simple_fields':simple,'caption_xml':caps[-1:]}
(R/'logs/phase6r_v3_native_field_normalization.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2),flush=True)
