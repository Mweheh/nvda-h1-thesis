"""Phase 5 deterministic integrity/OOXML/text gate. No model import or execution."""
from pathlib import Path, PurePosixPath
from zipfile import ZipFile
from lxml import etree
from docx import Document
from docx.oxml.ns import qn
from PIL import Image
from pypdf import PdfReader
import hashlib, json, csv, re, posixpath
R=Path('E:/Thesis'); LOG=R/'logs'; W=R/'working/SKRIPSI_MASTER_WORKING.docx'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
checks=[]
def check(name,ok,detail=None):
 checks.append({'name':name,'pass':bool(ok),'detail':detail})
 if not ok:print('FAIL',name,detail)
gate=load(LOG/'phase4_verification.json');pre=load(LOG/'phase5_pre_edit.json')
check('Phase4 PASS',gate['status']=='PASS')
protected={}
for k in ['immutable_input_sha256','phase3_artifact_sha256','protected_control_files']:
 protected.update(gate[k])
protected.pop('working/SKRIPSI_MASTER_WORKING.docx')
for k,v in gate['audit_document_sha256'].items():
 if k not in ['CLAIM_EVIDENCE_MATRIX.md','PROJECT_STATE.md','DECISIONS.md','SIDANG_QA.md']:protected[k]=v
protected['logs/phase4_verification.json']=pre['phase4_verification_sha256']
for k,v in gate['derived_sha256'].items():protected['results/phase4/'+k]=v
for k,v in gate['figures'].items():protected['figures/phase4/'+k]=v['sha256']
for name,expected in protected.items():check('immutable:'+name,sha(R/name)==expected)
check('Source v5 equals pre-edit working',sha(R/'SKRIPSI_FINAL_v5.docx')==pre['working_manuscript_pre_sha256'])
with ZipFile(W) as z:
 check('ZIP CRC',z.testzip() is None)
 names=set(z.namelist()); roots={}
 for name in sorted(names):
  if name.endswith('.xml') or name.endswith('.rels'):
   try:roots[name]=etree.fromstring(z.read(name));check('XML:'+name,True)
   except Exception as e:check('XML:'+name,False,str(e))
 for name,root in roots.items():
  if name.endswith('.rels'):
   folder=posixpath.dirname(posixpath.dirname(name))
   for rel in root:
    if rel.get('TargetMode')=='External':continue
    target=rel.get('Target','');resolved=target.lstrip('/') if target.startswith('/') else posixpath.normpath(posixpath.join(folder,target))
    check('relationship:'+name+':'+rel.get('Id',''),resolved in names,resolved)
 media={hashlib.sha256(z.read(n)).hexdigest():n for n in names if n.startswith('word/media/')}
 for fn,info in gate['figures'].items():check('byte-identical embedded figure:'+fn,info['sha256'] in media)
 for digest,name in media.items():
  import io
  try:im=Image.open(io.BytesIO(z.read(name)));im.verify();check('image decoded:'+name,True)
  except Exception as e:check('image decoded:'+name,False,str(e))
 docroot=roots['word/document.xml']
 text='\n'.join(''.join(x.text or '' for x in el.iter(qn('w:t'))) for el in docroot.iter(qn('w:p')))
 (LOG/'phase5_manuscript_text.txt').write_text(text,encoding='utf-8',newline='\n')
 stale=['26.9047','33.6128','40.2063','40.1306','-0.3403','-0.3353','100 neurons','50 neurons','6,442 rows in 2015-2024','$800','statistically significant','definitively','Linear Regression baseline anomaly']
 stale_hits=[]
 for term in stale:
  patterns=[term,term.replace('.',',')] if re.search(r'\d\.\d',term) else [term]
  for pattern in patterns:
   for line in text.splitlines():
    if pattern.casefold() in line.casefold():stale_hits.append({'term':pattern,'context':line})
 check('required stale claims absent',not stale_hits,stale_hits)
 check('no broken Word field message',not any(x in text for x in ['Error!','Kesalahan!','Bookmark not defined','Reference source not found']))
 for file in ['metrics_final.csv','baseline_metrics.csv']:
  rows=list(csv.DictReader((R/'results'/file).open()))
  for row in rows:
   for key in ['RMSE','MAE','MAPE','R2','Directional_Accuracy']:check('exact Word metric:'+row['Model']+':'+key,row[key] in text,row[key])
 hp=load(R/'results/hyperparameters_final.json')
 for name,data in hp['models'].items():
  for key,value in data['parameters'].items():check('Word HP:'+name+':'+key,str(value) in text,str(value))
 for name in hp['feature_columns']:check('Word feature:'+name,name in text)
 for value in hp['counts'].values():check('Word canonical count:'+str(value),str(value) in text)
 for target in ['Close_(t+1)','Target_Diff','t-59','1500','TimeSeriesSplit','1670','186','SEED = 42','REFERENCE BASELINE']:
  check('canonical term:'+target,target in text)
 # All eight result captions plus two retained theory figures; cached lists may duplicate text.
 d=Document(W);caps=[''.join(x.text or '' for x in p._p.iter(qn('w:t'))) for p in d.paragraphs if p.style.name=='Caption']
 expected=[f'Gambar 4.{i}' for i in range(1,9)]
 check('eight body result captions',all(sum(x.startswith(c+' ') for x in caps)==1 for c in expected),caps)
 check('theory figure captions retained',all(any(x.startswith('Gambar 2.'+str(i)+' ') for x in caps) for i in [1,2]))
 check('body result table captions',all(any(x.startswith('Tabel 4.'+str(i)+' ') for x in caps) for i in range(1,7)))
 check('single primary metric table',sum(t.cell(0,0).text=='Metrik' and len(t.columns)==5 for t in d.tables)==1)
 # Numeric cells are matched in their actual model columns, independent of other prose occurrences.
 mt=next(t for t in d.tables if t.cell(0,0).text=='Metrik' and len(t.columns)==5)
 frozen=list(csv.DictReader((R/'results/metrics_final.csv').open()))
 for j,row in enumerate(frozen,1):
  check('primary table column:'+row['Model'],mt.cell(0,j).text==row['Model'])
  for i,key in enumerate(['RMSE','MAE','MAPE','R2','Directional_Accuracy'],1):check('primary table exact:'+row['Model']+':'+key,mt.cell(i,j).text==row[key])
 # Source cover/front matter and bibliography survive without scientific rewriting.
 src=Document(R/'SKRIPSI_FINAL_v5.docx')
 def txt(e):return ''.join(x.text or '' for x in e.iter(qn('w:t')))
 original_front=[txt(e) for e in list(src.element.body)[:77] if txt(e).strip()]
 current_front=[]
 for e in d.element.body:
  if txt(e)=='ABSTRAK':break
  if txt(e).strip():current_front.append(txt(e))
 check('original title/frontmatter text preserved',current_front==original_front)
 orig_bib=[txt(e) for e in list(src.element.body)[493:540] if txt(e).strip()]
 elems=list(d.element.body);start=next(i for i,e in enumerate(elems) if txt(e)=='DAFTAR PUSTAKA');end=next(i for i in range(start+1,len(elems)) if txt(elems[i])=='LAMPIRAN')
 check('bibliography content preserved',[txt(e) for e in elems[start:end] if txt(e).strip()]==orig_bib)
 headings=[{'text':p.text,'style':p.style.name} for p in d.paragraphs if p.style.name.startswith('Heading') and p.text.strip()]
 (LOG/'phase5_headings.json').write_text(json.dumps(headings,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 for name in ['BAB I PENDAHULUAN','BAB II TINJAUAN PUSTAKA','BAB III METODOLOGI PENELITIAN','BAB IV HASIL DAN PEMBAHASAN','BAB V KESIMPULAN DAN SARAN']:
  check('one chapter heading:'+name,sum(h['text']==name for h in headings)==1)
 info=load(LOG/'phase5_word_render.json');pdf=Path(info['pdf']);pdfreader=PdfReader(pdf)
 check('PDF page count equals Word',len(pdfreader.pages)==info['pages'],info['pages'])
 pagetext=[p.extract_text() or '' for p in pdfreader.pages]
 (LOG/'phase5_rendered_text.txt').write_text('\n\n'.join(f'=== PAGE {i+1} ===\n{x}' for i,x in enumerate(pagetext)),encoding='utf-8')
 empty=[i+1 for i,x in enumerate(pagetext) if len(re.sub(r'\s','',x))<20]
 figurepages={c: [i+1 for i,x in enumerate(pagetext) if c in x] for c in expected}
 check('no empty rendered page',not empty,empty)
 reviewfile=LOG/'phase5_visual_review.json'
 review=load(reviewfile) if reviewfile.exists() else {}
 check('all pages visually reviewed',review.get('status')=='PASS' and review.get('pages_reviewed')==list(range(1,info['pages']+1)) and review.get('manuscript_sha256')==sha(W))
 for name in ['MANUSCRIPT_SYNC_REPORT.md','MANUSCRIPT_CLAIM_DIFF.md','CLAIM_EVIDENCE_MATRIX.md','PAPER_WALKTHROUGH.md','SIDANG_QA.md','FILE_PROVENANCE.md']:
  check('required document:'+name,(R/name).exists())
 check('post hash recorded in provenance',sha(W) in (R/'FILE_PROVENANCE.md').read_text(encoding='utf-8-sig'))
 result={'phase':5,'status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','phase4_parent':pre['phase4_parent'],'pre_sha256':pre['working_manuscript_pre_sha256'],'post_sha256':sha(W),'protected_sha256':protected,'checks_passed':sum(x['pass'] for x in checks),'checks_total':len(checks),'checks':checks,'renderer':info,'figure_pages':figurepages,'stale_hits':stale_hits,'no_training_search_inference':True,'phase6_started':False}
 (LOG/'phase5_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
 print(json.dumps({k:result[k] for k in ['status','post_sha256','checks_passed','checks_total','figure_pages']},ensure_ascii=False,indent=2))
