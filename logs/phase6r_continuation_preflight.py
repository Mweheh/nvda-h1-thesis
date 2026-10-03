from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import importlib.util,json,hashlib,shutil
R=Path('E:/Thesis');P=R/'working/SKRIPSI_MASTER_WORKING.docx';N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
frozen=json.loads((R/'logs/phase6_preconditions.json').read_text())['sha256'];mismatch=[x for x,h in frozen.items() if x!='working/SKRIPSI_MASTER_WORKING.docx' and sha(R/x)!=h];assert not mismatch
assert sha(P)=='5e3b01ec9748c5d3a071ec26b796d87ab9fec8c557344f5a63c5dfd446b961c9'
with ZipFile(P) as z:d=E.fromstring(z.read('word/document.xml'));assert z.testzip() is None
body=d.find('w:body',N);rows=[]
for i,p in enumerate(body):
 t=''.join(p.xpath('.//w:t/text()',namespaces=N));f=p.xpath('.//w:instrText/text()',namespaces=N)
 if f or p.xpath('.//a:blip',namespaces=N) or any(k in t for k in ['Gambar 2.','BAB III','3.1','3.2','Lampiran 1.','Lampiran 2.','Lampiran 3.','DAFTAR LAMPIRAN']):rows.append({'body_index':i,'text':t[:800],'fields':f,'embeds':p.xpath('.//a:blip/@r:embed',namespaces=N)})
state={'working_sha256':sha(P),'protected_sources':len(frozen)-1,'source_integrity':'PASS','dependencies':{x:bool(importlib.util.find_spec(x)) for x in ['cairosvg','matplotlib','PIL','lxml','docx','fitz','pypdf','networkx']},'dot':shutil.which('dot'),'relevant_paragraphs':rows,'source_hashes':{x:h for x,h in frozen.items() if x!='working/SKRIPSI_MASTER_WORKING.docx'}}
(R/'logs/phase6r_continuation_preflight.json').write_text(json.dumps(state,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');(R/'logs/phase6r_continuation_before.docx').write_bytes(P.read_bytes())
print(json.dumps({k:state[k] for k in ['working_sha256','protected_sources','source_integrity','dependencies','dot','relevant_paragraphs']},ensure_ascii=False))