from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json,difflib
R=Path('E:/Thesis'); ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
def root(p):
 with ZipFile(p) as z:return E.fromstring(z.read('word/document.xml'))
b=root(R/'logs/phase6r_baseline.docx');c=root(R/'working/SKRIPSI_MASTER_WORKING.docx')
rows=[]
for i,(x,y) in enumerate(zip(b.xpath('.//m:oMath',namespaces=ns),c.xpath('.//m:oMath',namespaces=ns))):
 if E.tostring(x)!=E.tostring(y):
  rows.append({'index':i,'old_text':''.join(x.itertext()),'new_text':''.join(y.itertext()),'diff':list(difflib.unified_diff(E.tostring(x,pretty_print=True,encoding='unicode').splitlines(),E.tostring(y,pretty_print=True,encoding='unicode').splitlines()))})
paras=[''.join(p.xpath('.//w:t/text()',namespaces=ns)) for p in c.find('w:body',ns) if p.tag.endswith('}p')]; a=paras.index('DAFTAR PUSTAKA');end=paras.index('LAMPIRAN');actual=[t for t in paras[a+1:end] if t.strip()]; expected=[x['final_bibliography_entry'] for x in json.loads((R/'logs/phase6_manuscript_changes.json').read_text())['reference_actions'] if x.get('final_bibliography_entry')]
record={'omml_count_baseline':len(b.xpath('.//m:oMath',namespaces=ns)),'omml_count_current':len(c.xpath('.//m:oMath',namespaces=ns)),'formula_differences':rows,'bibliography_only_current':sorted(set(actual)-set(expected)),'bibliography_only_expected':sorted(set(expected)-set(actual))}
(R/'logs/phase6r_word_serialization_diagnostic.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False)[:12500])