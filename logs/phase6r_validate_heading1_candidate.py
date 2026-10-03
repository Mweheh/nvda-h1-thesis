from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
import json,hashlib,re
R=Path('E:/Thesis');N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};q=lambda k:'{'+N['w']+'}'+k
base=R/'working/SKRIPSI_MASTER_WORKING.docx';candidate=R/'logs/phase6r_heading1_numbering_candidate.docx'
def parts(f):
 with ZipFile(f) as z:assert z.testzip() is None;return {n:z.read(n) for n in z.namelist()}
def tree(e):
 if e is None:return None
 return (e.tag,tuple(sorted((k,v) for k,v in e.attrib.items() if not k.rsplit('}',1)[-1].startswith('rsid'))),e.text if (e.text or '').strip() else None,tuple(tree(c) for c in e if c.tag.rsplit('}',1)[-1] not in ['rsid','lastRenderedPageBreak']))
def text(e):return ''.join(e.xpath('.//w:t/text()',namespaces=N))
a=parts(base);b=parts(candidate);checks=[]
def ck(n,p,detail=None):checks.append({'name':n,'pass':bool(p),'detail':detail})
as_=E.fromstring(a['word/styles.xml']);bs=E.fromstring(b['word/styles.xml']);stylediff=[]
for s in as_.findall('w:style',N):
 sid=s.get(q('styleId'));other=bs.find('w:style[@w:styleId="'+sid+'"]',N)
 if tree(s)!=tree(other):stylediff.append(sid)
 if sid=='Heading1':
  clean=deepcopy(other);np=clean.find('w:pPr/w:numPr',N);ck('Heading1_only_numPr_added',np is not None and np.find('w:numId',N).get(q('val'))=='31');clean.find('w:pPr',N).remove(np);ck('Heading1_font_spacing_outline_unchanged',tree(clean)==tree(s))
 else:ck('style_unchanged:'+sid,tree(s)==tree(other))
ck('only_one_style_metadata_change',stylediff==['Heading1'],stylediff)
ad=E.fromstring(a['word/document.xml']);bd=E.fromstring(b['word/document.xml']);front=[p for p in bd.xpath('//w:body/w:p[w:pPr/w:pStyle[@w:val="Heading1"]]',namespaces=N) if text(p) in ['HALAMAN PERNYATAAN','ABSTRACT','ABSTRAK']]
ck('three_frontmatter_numbering_cancelled',len(front)==3 and all(p.find('w:pPr/w:numPr/w:numId',N).get(q('val'))=='0' for p in front),[text(p) for p in front])
ck('all_table_text',[text(x) for x in ad.xpath('//w:tbl',namespaces=N)]==[text(x) for x in bd.xpath('//w:tbl',namespaces=N)])
mn={'m':'http://schemas.openxmlformats.org/officeDocument/2006/math'};ck('91_formulas_same',len(bd.xpath('//m:oMath',namespaces=mn))==91 and [tree(x) for x in ad.xpath('//m:oMath',namespaces=mn)]==[tree(x) for x in bd.xpath('//m:oMath',namespaces=mn)])
ck('all_media_bytes',[hashlib.sha256(x).hexdigest() for n,x in sorted(a.items()) if n.startswith('word/media/')]==[hashlib.sha256(x).hexdigest() for n,x in sorted(b.items()) if n.startswith('word/media/')])
paras=[text(x) for x in bd.find('w:body',N) if x.tag==q('p')];toc=paras[paras.index('DAFTAR ISI'):paras.index('DAFTAR GAMBAR')]
for roman,title in zip(['I','II','III','IV','V'],['PENDAHULUAN','TINJAUAN PUSTAKA','METODOLOGI PENELITIAN','HASIL DAN PEMBAHASAN','KESIMPULAN DAN SARAN']):ck('native_chapter_TOC:'+roman,any(title in x and x.endswith(roman+'-1') for x in toc))
ck('no_unused_TOCHeading_paragraph',not bd.xpath('//w:p[w:pPr/w:pStyle[@w:val="TOCHeading"]]',namespaces=N))
ck('working_not_overwritten',hashlib.sha256(base.read_bytes()).hexdigest()=='23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b')
result={'status':'PASS_SCOPE_AND_NATIVE_TOC; NOT_FINAL_PDF_PASS' if all(x['pass'] for x in checks) else 'FAIL','candidate':str(candidate),'candidate_sha256':hashlib.sha256(candidate.read_bytes()).hexdigest(),'working_sha256':hashlib.sha256(base.read_bytes()).hexdigest(),'passed':sum(x['pass'] for x in checks),'total':len(checks),'checks':checks,'native_Word_pages':62,'permission_boundary':'Candidate adds numbering metadata to existing Heading1. User explicitly forbids global style alterations. Do not apply to working without clarification/exception. Font/spacing untouched; three front headings direct numId0. Unused TOCHeading basedOnHeading1 would inherit numbering; no paragraph uses it.','pending':['Any applied working version must rerun source/scientific preservation validation','Native printed PAGE prefixes and every page of new final PDF still need visual verification']}
(R/'logs/phase6r_heading1_candidate_validation.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2));print('FAILURES',[x for x in checks if not x['pass']])
