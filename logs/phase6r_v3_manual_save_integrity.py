from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import json
from lxml import etree as E
R=Path('E:/Thesis');N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def sha(p):return sha256(p.read_bytes()).hexdigest()
def tree(e):
 if e is None:return None
 return(e.tag,tuple(sorted((k,v) for k,v in e.attrib.items() if not E.QName(k).localname.startswith('rsid'))),e.text if (e.text or '').strip() else None,tuple(tree(c) for c in e if E.QName(c).localname not in ['rsid','lastRenderedPageBreak']))
def native_fields(d):
 stack=[];out=[]
 for e in d.iter():
  tag=E.QName(e).localname
  if tag=='fldSimple':out.append(' '.join(e.get('{'+N['w']+'}instr','').split()))
  elif tag=='fldChar':
   kind=e.get('{'+N['w']+'}fldCharType')
   if kind=='begin':stack.append({'text':'','emitted':False})
   elif kind=='separate' and stack:
    v=' '.join(stack[-1]['text'].split())
    if v:out.append(v)
    stack[-1]['emitted']=True
   elif kind=='end' and stack:
    f=stack.pop();v=' '.join(f['text'].split())
    if v and not f['emitted']:out.append(v)
  elif tag=='instrText' and stack:stack[-1]['text']+=e.text or ''
 return out
def inspect(p):
 with ZipFile(p) as z:
  d=E.fromstring(z.read('word/document.xml')); rels={x.get('Id'):x.get('Target') for x in E.fromstring(z.read('word/_rels/document.xml.rels'))}
  imgs=[sha256(z.read('word/'+rels[b.get('{'+N['r']+'}embed')])).hexdigest() for b in d.xpath('//a:blip',namespaces=N)]
  return {'paragraph_texts':[''.join(x.xpath('.//w:t/text()',namespaces=N)) for x in d.xpath('//w:p',namespaces=N)],'table_values':[''.join(x.xpath('.//w:t/text()',namespaces=N)) for x in d.xpath('//w:tbl',namespaces=N)],'formulas':[tree(x) for x in d.xpath('//*[local-name()="oMath"]')],'styles':tree(E.fromstring(z.read('word/styles.xml'))),'visible_images':imgs,'page_geometry':[tree(x) for x in d.xpath('//w:pgSz|//w:pgMar|//w:pgNumType',namespaces=N)],'field_instructions':native_fields(d)}
a=R/'logs/phase6r_v3_local_candidate.docx';b=R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx';av,bv=inspect(a),inspect(b);checks={k:av[k]==bv[k] for k in av};protected={}
for fn in ['phase6_preconditions.json','phase6r_added_sources.json']:
 for path,h in json.loads((R/'logs'/fn).read_text(encoding='utf-8-sig'))['sha256'].items():
  if path=='working/SKRIPSI_MASTER_WORKING.docx':continue
  actual=sha(R/path);protected[path]={'expected':h,'actual':actual,'matches':h==actual}
alt=sha(R/'working/SKRIPSI_MASTER_WORKING.docx');checks['alternative_preserved']=alt=='23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b';checks['protected_unchanged']=all(x['matches'] for x in protected.values())
out={'status':'PASS' if all(checks.values()) else 'FAIL','candidate_sha256':sha(a),'manual_saved_working_sha256':sha(b),'alternative_sha256':alt,'checks':checks,'protected_count':len(protected),'protected':protected,'visible_image_count':len(bv['visible_images']),'formula_count':len(bv['formulas'])};(R/'logs/phase6r_v3_manual_save_integrity.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:v for k,v in out.items() if k!='protected'},indent=2),flush=True)
raise SystemExit(0 if out['status']=='PASS' else 1)
