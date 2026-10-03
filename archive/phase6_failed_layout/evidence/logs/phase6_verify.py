"""Deterministic Phase6 integrity/content/OOXML checks; no model imports/training/inference."""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import json,csv,hashlib,re,posixpath,subprocess
from lxml import etree
from docx import Document
from docx.oxml.ns import qn
R=Path('E:/Thesis');W=R/'working/SKRIPSI_MASTER_WORKING.docx';load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();checks=[]
def check(name,passed,detail=None):checks.append({'name':name,'pass':bool(passed),'detail':detail})
pre=load(R/'logs/phase6_preconditions.json');allowed={'working/SKRIPSI_MASTER_WORKING.docx','REFERENCES_AUDIT.md','CLAIM_EVIDENCE_MATRIX.md','PROJECT_STATE.md','DECISIONS.md','FILE_PROVENANCE.md','PAPER_WALKTHROUGH.md','SIDANG_QA.md'}
protected={p:v for p,v in pre['sha256'].items() if p not in allowed}
for p,v in protected.items():check('immutable:'+p,sha(R/p)==v)
git='C:/Users/fathu/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe'
parent='fb972a16de9e606f6fceae062527b62a5d56460c';head=subprocess.check_output([git,'-c','safe.directory=E:/Thesis','rev-parse','HEAD'],cwd=R,text=True).strip();check('HEAD remains Phase5 before authorized Phase6 commit',head==parent,head)
old_bytes=subprocess.check_output([git,'-c','safe.directory=E:/Thesis','show',parent+':working/SKRIPSI_MASTER_WORKING.docx'],cwd=R);check('Phase5 Git blob matches prescribed working parent hash',hashlib.sha256(old_bytes).hexdigest()==pre['sha256']['working/SKRIPSI_MASTER_WORKING.docx'])
with ZipFile(BytesIO(old_bytes)) as z:oldxml=etree.fromstring(z.read('word/document.xml'))
with ZipFile(W) as z:
 check('ZIP CRC',z.testzip() is None);names=set(z.namelist());roots={}
 for n in sorted(names):
  if n.endswith('.xml') or n.endswith('.rels'):
   try:roots[n]=etree.fromstring(z.read(n));check('XML:'+n,True)
   except Exception as e:check('XML:'+n,False,str(e))
 for n,root in roots.items():
  if n.endswith('.rels'):
   folder=posixpath.dirname(posixpath.dirname(n))
   for rel in root:
    if rel.get('TargetMode')=='External':continue
    target=rel.get('Target','');resolved=target.lstrip('/') if target.startswith('/') else posixpath.normpath(posixpath.join(folder,target));check('relationship:'+n+':'+rel.get('Id',''),resolved in names,resolved)
 media={hashlib.sha256(z.read(n)).hexdigest():n for n in names if n.startswith('word/media/')}
 for p in sorted((R/'figures/phase4').glob('*.png')):check('byte-identical embedded frozen figure:'+p.name,sha(p) in media)
 root=roots['word/document.xml'];text='\n'.join(''.join(e.itertext()) if False else ''.join(x.text or '' for x in e.iter(qn('w:t'))) for e in root.iter(qn('w:p')))
 (R/'logs/phase6_manuscript_text.txt').write_text(text,encoding='utf-8')
 mathns={'m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
 formula=lambda x:[''.join(e.xpath('.//m:t/text()',namespaces=mathns)) for e in x.xpath('//m:oMath',namespaces=mathns)]
 check('all Phase5 mathematical formula content preserved',formula(root)==formula(oldxml),{'before':len(formula(oldxml)),'after':len(formula(root))})
 normalized=re.sub(r'(?<=\d),(?=\d)', '.', text)
 def norm(x):return re.sub(r'(?<=\d),(?=\d)', '.',x)
 for file in ['metrics_final.csv','baseline_metrics.csv']:
  for row in csv.DictReader((R/'results'/file).open()):
   for key in ['RMSE','MAE','MAPE','R2','Directional_Accuracy']:check('exact metric retained:'+row['Model']+':'+key,row[key] in normalized,row[key])
 d=Document(W);mt=next(t for t in d.tables if t.cell(0,0).text=='Metrik' and len(t.columns)==5)
 for j,row in enumerate(csv.DictReader((R/'results/metrics_final.csv').open()),1):
  check('primary model column:'+row['Model'],mt.cell(0,j).text==row['Model'])
  for i,key in enumerate(['RMSE','MAE','MAPE','R2','Directional_Accuracy'],1):check('exact primary table:'+row['Model']+':'+key,norm(mt.cell(i,j).text)==row[key])
 bt=next(t for t in d.tables if t.cell(0,0).text=='Metrik' and len(t.columns)==2)
 baseline=next(csv.DictReader((R/'results/baseline_metrics.csv').open()))
 for i,key in enumerate(['RMSE','MAE','MAPE','R2','Directional_Accuracy'],1):check('exact baseline table:'+key,norm(bt.cell(i,1).text)==baseline[key])
 hp=load(R/'results/hyperparameters_final.json')
 for model,data in hp['models'].items():
  for key,value in data['parameters'].items():check('frozen HP:'+model+':'+key,str(value) in normalized, str(value))
 for name in hp['feature_columns']:check('canonical ordered-feature presence:'+name,name in text)
 for value in hp['counts'].values():check('canonical sample count:'+str(value),str(value) in text)
 for value in ['60','1500','2015-01-02','2024-08-28','2022-10-21','2022-10-20','Close_(t+1)','t-59','TimeSeriesSplit','1670','186','SEED = 42','REFERENCE BASELINE']:check('canonical term:'+value,value in text)
 # Compare methods/results tables against the Phase5 exact content, after locale/caption formatting only.
 olddoc=Document(BytesIO(old_bytes))
 for ti in range(3,len(olddoc.tables)):
  oldcells=[[c.text for c in row.cells] for row in olddoc.tables[ti].rows];newcells=[[norm(c.text) for c in row.cells] for row in d.tables[ti].rows]
  check('scientific table unchanged:'+str(ti+1),oldcells==newcells)
 check('same thesis title',d.paragraphs[0].text==olddoc.paragraphs[0].text)
 stale=['26.9047','33.6128','40.2063','40.1306','-0.3403','-0.3353','18 features','19 features','18 fitur','19 fitur','100 neuron','50 neuron','$800','statistically significant','signifikan secara statistik','definitively','secara definitif','Linear Regression','Ridge Regression']
 hits=[]
 for term in stale:
  for i,line in enumerate(normalized.splitlines(),1):
   if term.lower() in line.lower():hits.append({'term':term,'line':i,'context':line,'classification':'REVIEW_REQUIRED'})
 # Additional contextual cases requested by user; explicit negations/diagnostic/history are legitimate.
 for i,line in enumerate(normalized.splitlines(),1):
  if re.search(r'\bH[01]\b|Target_Diff|\b6442\b',line):
   label='DESCRIPTIVE_BOUNDARY' if re.search(r'\bH[01]\b',line) else 'DIAGNOSTIC_ONLY' if 'Target_Diff' in line else 'RAW1999_2024_NOT_RESEARCH_SUBSET'
   hits.append({'term':'contextual audit','line':i,'context':line,'classification':label})
 check('no stale affirmative score/architecture/investment/model-family claims',not any(x['classification']=='REVIEW_REQUIRED' for x in hits),hits)
 check('no broken Word field messages',not any(t in text for t in ['Error!','Kesalahan!','Bookmark not defined','Reference source not found']))
 # Full bibliography/exact named authorities and reference keys.
 rows=list(csv.DictReader((R/'results/phase6/reference_inventory.csv').open(encoding='utf-8-sig')));check('original44 occur once in46-row inventory',len(rows)==46 and {x['reference_id'] for x in rows}=={f'R{i:03}' for i in range(1,47)})
 check('no pending external verification left unclassified',all(x['verification_status'] in ['VERIFIED','METADATA_CORRECTED','DUPLICATE','SOURCE_NOT_FOUND','REPLACE_SOURCE','CLAIM_NEEDS_QUALIFICATION'] for x in rows))
 ps=d.paragraphs;start=next(i for i,p in enumerate(ps) if p.text=='DAFTAR PUSTAKA');end=next(i for i,p in enumerate(ps) if p.text=='LAMPIRAN');bib=[p.text for p in ps[start+1:end] if p.text.strip()]
 check('final26 bibliography records',len(bib)==26,len(bib));check('bibliography alphabetical',bib==sorted(bib,key=str.casefold));check('inventory matches exact final bibliography',set(bib)=={x['final_bibliography_entry'] for x in rows if x['final_bibliography_entry']})
 check('removed unresolved source keys absent in narrative',not re.search(r'\b(Myer|Rahman|Smith)\b','\n'.join(p.text for p in ps[:start]+ps[end:])))
 # Actual Word-opening/rendering and visual gate remain separate from static checks.
 abstracts={}
 for title in ['ABSTRAK','ABSTRACT']:
  i=next(i for i,p in enumerate(ps) if p.text==title);p=ps[i+1];words=len(p.text.split());check('one-paragraph abstract:'+title,words<=250 and not ps[i+2].text.startswith(('LSTM:','Evaluation','Evaluasi')),words);check('single-spaced abstract:'+title,p.paragraph_format.line_spacing==1);abstracts[title]=words
 check('seven chronological page-number sections',len(d.sections)==7)
 for si,sec in enumerate(d.sections):
  check('A4 and margins section:'+str(si),all(abs(float(a.cm)-b)<.03 for a,b in [(sec.page_width,21),(sec.page_height,29.7),(sec.top_margin,4),(sec.left_margin,4),(sec.bottom_margin,3),(sec.right_margin,3)]))
 result={'phase':6,'static_status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','release_gate':'PENDING_RENDER_AND_ALL_PAGE_VISUAL_REVIEW','parent':parent,'working_sha256':sha(W),'protected_sha256':protected,'checks_passed':sum(x['pass'] for x in checks),'checks_total':len(checks),'checks':checks,'stale_occurrences':hits,'abstract_words':abstracts,'source_integrity_unchanged':all(x['pass'] for x in checks if x['name'].startswith('immutable:')),'no_training_tuning_inference':True}
 (R/'logs/phase6_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({'static_status':result['static_status'],'checks':f"{result['checks_passed']}/{result['checks_total']}",'failures':[x['name'] for x in checks if not x['pass']],'working_sha256':result['working_sha256']},indent=2))
