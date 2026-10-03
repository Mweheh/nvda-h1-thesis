"""Phase6R static recovery gate; no model code executed."""
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from docx import Document
import json,hashlib,csv,re,posixpath
R=Path('E:/Thesis');W=R/'working/SKRIPSI_MASTER_WORKING.docx';BASE=R/'logs/phase6r_baseline.docx';N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def text(e):return ''.join(n.text or '' for n in e.iter('{'+N['w']+'}t'))
def canon(e):return E.tostring(e,method='c14n')
checks=[]
def ck(name,ok,detail=None):checks.append({'name':name,'pass':bool(ok),'detail':detail})
pre=load(R/'logs/phase6_preconditions.json')
for p,h in pre['sha256'].items():
 if p!='working/SKRIPSI_MASTER_WORKING.docx':ck('immutable:'+p,sha(R/p)==h)
ck('Exact recovery baseline',sha(BASE)=='5b08a58cf6cc068c6d12e624dcff0f5972227842601707ba0f39e6016076ec7e')
with ZipFile(BASE) as z:bp={n:z.read(n) for n in z.namelist()}
with ZipFile(W) as z:
 ck('ZIP CRC',z.testzip() is None);cp={n:z.read(n) for n in z.namelist()}
 for n,b in cp.items():
  if n.endswith(('.xml','.rels')):
   try:E.fromstring(b);ck('XML:'+n,True)
   except Exception as e:ck('XML:'+n,False,str(e))
 for n,b in cp.items():
  if n.endswith('.rels'):
   root=E.fromstring(b);folder=posixpath.dirname(posixpath.dirname(n))
   for rel in root:
    if rel.get('TargetMode')=='External':continue
    target=rel.get('Target','');resolved=target.lstrip('/') if target.startswith('/') else posixpath.normpath(posixpath.join(folder,target))
    ck('relationship:'+n+':'+rel.get('Id',''),resolved in cp,resolved)
 doc=E.fromstring(cp['word/document.xml']);base=E.fromstring(bp['word/document.xml']);body=doc.find('w:body',N);bt=base.find('w:body',N);full='\n'.join(text(p) for p in doc.xpath('.//w:p',namespaces=N))
 (R/'logs/phase6r_manuscript_text.txt').write_text(full,encoding='utf-8')
 for n,b in bp.items():
  if n.startswith('word/media/'):ck('Phase5 media byte-identical:'+n,cp.get(n)==b)
 mediahash={hashlib.sha256(b).hexdigest() for n,b in cp.items() if n.startswith('word/media/')}
 for fn,x in load(R/'logs/phase4_verification.json')['figures'].items():ck('Frozen figure embedded:'+fn,x['sha256'] in mediahash)
 ck('All drawing references preserved',sorted(doc.xpath('.//a:blip/@r:embed',namespaces=N))==sorted(base.xpath('.//a:blip/@r:embed',namespaces=N)))
 ck('Original image relationship map',cp['word/_rels/document.xml.rels']==bp['word/_rels/document.xml.rels'])
 ck('Global styles exact',cp['word/styles.xml']==bp['word/styles.xml'])
 for n,b in bp.items():
  if n.startswith(('word/header','word/footer')):ck('Header/footer preserved:'+n,cp.get(n)==b)
 ck('Section properties', [canon(x) for x in doc.xpath('.//w:sectPr',namespaces=N)]==[canon(x) for x in base.xpath('.//w:sectPr',namespaces=N)])
 ck('OMML text unchanged',doc.xpath('.//m:t/text()',namespaces=N)==base.xpath('.//m:t/text()',namespaces=N))
 # Package part byte equality is expected before Word; Word serialization may be recorded separately.
 for n,b in bp.items():
  if n!='word/document.xml':ck('Unrelated package part:'+n,cp.get(n)==b)
 rows=list(csv.DictReader((R/'results/metrics_final.csv').open()))
 d=Document(W);metric=next(t for t in d.tables if len(t.columns)==5 and t.cell(0,0).text=='Metrik')
 for j,row in enumerate(rows,1):
  ck('Model column:'+row['Model'],metric.cell(0,j).text==row['Model'])
  for i,k in enumerate(['RMSE','MAE','MAPE','R2','Directional_Accuracy'],1):ck('Exact metric:'+row['Model']+':'+k,metric.cell(i,j).text==row[k])
 for row in csv.DictReader((R/'results/baseline_metrics.csv').open()):
  for k in ['RMSE','MAE','MAPE','R2','Directional_Accuracy']:ck('Exact baseline metric:'+k,row[k] in full)
 hp=load(R/'results/hyperparameters_final.json')
 for model,x in hp['models'].items():
  for k,v in x['parameters'].items():ck('Frozen configuration:'+model+':'+k,str(v) in full)
 for col in hp['feature_columns']:ck('Feature:'+col,col in full)
 for v in hp['counts'].values():ck('Canonical count:'+str(v),str(v) in full)
 for t in ['Close_(t+1)','Target_Diff','t-59','1500','TimeSeriesSplit','1670','186','SEED = 42','REFERENCE BASELINE']:ck('Contract:'+t,t in full)
 stale=['26.9047','33.6128','40.2063','40.1306','-0.3403','-0.3353','100 neurons','50 neurons','6,442 rows in 2015-2024','$800','statistically significant','definitively','Linear Regression baseline anomaly']
 hits=[t for t in stale if t.casefold() in full.casefold() or (re.search(r'\d\.\d',t) and t.replace('.',',') in full)]
 ck('Stale scientific claims absent',not hits,hits)
 ck('Word field errors absent',not any(t in full for t in ['Error!','Kesalahan!','Bookmark not defined','Reference source not found']))
 ck('No internal phase/audit vocabulary in scientific body',not re.search(r'Phase\s*[45]|persetujuan pembimbing belum|external verification required|audit found|canonical artifact',full,re.I))
 titles=[text(x) for x in list(body)[:next(i for i,x in enumerate(body) if text(x)=='LEMBAR PENGESAHAN')]]
 ck('Single cover title block',sum(x==text(bt[0]) for x in titles)==1)
 cover_end=next(i for i,x in enumerate(body) if text(x)=='LEMBAR PENGESAHAN');cover_blips=[b for x in list(body)[:cover_end] for b in x.xpath('.//a:blip',namespaces=N)]
 ck('One cover logo drawing',len(cover_blips)==1,len(cover_blips))
 ps=d.paragraphs;names=[p.text for p in ps];ck('English before Indonesian',names.index('ABSTRACT')<names.index('ABSTRAK'))
 abstracts={}
 for title,key in [('ABSTRACT','Keywords:'),('ABSTRAK','Kata kunci:')]:
  start=names.index(title);end=next(i for i in range(start+1,len(ps)) if ps[i].text.startswith(key));paras=[p for p in ps[start+1:end] if p.text.strip()];abstracts[title]={'paragraphs':len(paras),'words':sum(len(p.text.split()) for p in paras)};ck(title+' one paragraph <=250 words',len(paras)==1 and len(paras[0].text.split())<=250)
  for row in rows:
   for k in ['RMSE','MAE','MAPE','R2','Directional_Accuracy']:
    value=f'{float(row[k]):.4f}';value=value.replace('.',',') if title=='ABSTRAK' else value;ck(title+' rounded '+row['Model']+':'+k,value in paras[0].text)
 # The restored cached list blocks stay populated before Word refresh.
 list_stats={}
 for title,next_title in [('DAFTAR ISI','DAFTAR GAMBAR'),('DAFTAR GAMBAR','DAFTAR TABEL'),('DAFTAR TABEL','BAB I PENDAHULUAN')]:
  start=names.index(title);end=names.index(next_title);count=sum(bool(x.strip()) for x in names[start+1:end]);list_stats[title]={'nonempty_paragraphs':count};ck('Populated '+title,count>0,count)
 caps=[text(p._p) for p in ps if p.style.name=='Caption']
 for i in range(1,9):ck('Result caption 4.'+str(i),sum(c.startswith('Gambar 4.'+str(i)+' ') for c in caps)==1)
 for i in [1,2]:ck('Retained theory caption 2.'+str(i),any(c.startswith('Gambar 2.'+str(i)+' ') for c in caps))
 figure_audit={'LSTM architecture diagram':{'status':'REQUIRED AND PRESENT','evidence':[c for c in caps if c.startswith('Gambar 2.1 ')]},'Random Forest/bagging diagram':{'status':'REQUIRED AND PRESENT','evidence':[c for c in caps if c.startswith('Gambar 2.2 ')]},'Research workflow/flowchart':{'status':'NOT USED IN CURRENT MANUSCRIPT','evidence':'No workflow/flowchart caption or image exists in exact Phase5 figure inventory; methodology is described in prose. No lost relationship.'},'Sliding-window illustration':{'status':'NOT USED IN CURRENT MANUSCRIPT','evidence':'60-day window is defined in prose/code/table; no separate illustration caption or image in exact Phase5 inventory.'}}
 figure_audit['full_phase5_captions']=caps
 start=names.index('DAFTAR PUSTAKA');end=names.index('LAMPIRAN');bib=[x for x in names[start+1:end] if x.strip()];actions=load(R/'logs/phase6_manuscript_changes.json')['reference_actions'];expected=[x['final_bibliography_entry'] for x in actions if x.get('final_bibliography_entry')]
 ck('Bibliography exact audited selection',sorted(bib)==sorted(expected),{'actual':len(bib),'expected':len(expected)})
 ck('Bibliography alphabetic',bib==sorted(bib,key=str.casefold))
 ck('Original scientific tables unchanged',[canon(x) for x in doc.xpath('.//w:tbl',namespaces=N)][3:]==[canon(x) for x in base.xpath('.//w:tbl',namespaces=N)][3:])
result={'phase':'6R','static_status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','manuscript_sha256':sha(W),'checks_passed':sum(x['pass'] for x in checks),'checks_total':len(checks),'checks':checks,'abstracts':abstracts,'cached_lists':list_stats,'required_figures':figure_audit,'no_training_tuning_inference':True,'phase7_started':False,'visual_gate':'PENDING'}
(R/'logs/phase6r_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');(R/'logs/phase6r_figure_audit.json').write_text(json.dumps(figure_audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:result[k] for k in ['static_status','manuscript_sha256','checks_passed','checks_total','abstracts','cached_lists']}));print('FAILURES',[(x['name'],x['detail']) for x in checks if not x['pass']])