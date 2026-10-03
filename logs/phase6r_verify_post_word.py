"""Post-Word semantic regression guard; allows native cached field/page metadata refresh only."""
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
import json,hashlib,re,csv
R=Path('E:/Thesis');W=R/'working/SKRIPSI_MASTER_WORKING.docx';BASE=R/'logs/phase6r_baseline.docx';N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def text(e):return ''.join(e.xpath('.//w:t/text()',namespaces=N))
def tree(e):
 if e is None:return None
 return (e.tag,tuple(sorted((k,v) for k,v in e.attrib.items() if not k.rsplit('}',1)[-1].startswith('rsid'))),e.text if (e.text or '').strip() else None,tuple(tree(c) for c in e if c.tag.rsplit('}',1)[-1]!='rsid'))
with ZipFile(BASE) as z:bp={n:z.read(n) for n in z.namelist()}
with ZipFile(W) as z:cp={n:z.read(n) for n in z.namelist()};assert z.testzip() is None
checks=[]
def ck(n,b,x=None):checks.append({'name':n,'pass':bool(b),'detail':x})
for p,h in load(R/'logs/phase6_preconditions.json')['sha256'].items():
 if p!='working/SKRIPSI_MASTER_WORKING.docx':ck('protected:'+p,sha(R/p)==h)
bs=E.fromstring(bp['word/styles.xml']);cs=E.fromstring(cp['word/styles.xml']);style_rows=[]
for name in ['Normal','Body Text','First Paragraph','Heading 1','Heading 2','Heading 3','Heading 4','Caption']:
 def find(root):return next((s for s in root if (s.find('w:name',N) is not None and s.find('w:name',N).get('{'+N['w']+'}val','').casefold()==name.casefold())),None)
 b=find(bs);c=find(cs);same=tree(b)==tree(c);ck('guarded style:'+name,same);style_rows.append({'style':name,'phase5':E.tostring(b,encoding='unicode') if b is not None else None,'recovered':E.tostring(c,encoding='unicode') if c is not None else None,'unchanged':same})
ck('All pre-existing global styles',all(tree(s)==tree(next((c for c in cs if c.get('{'+N['w']+'}styleId')==s.get('{'+N['w']+'}styleId')),None)) for s in bs if s.tag.endswith('style')))
for n,b in bp.items():
 if n.startswith('word/media/'):ck('media:'+n,cp.get(n)==b)
base=E.fromstring(bp['word/document.xml']);doc=E.fromstring(cp['word/document.xml']);body=doc.find('w:body',N);full='\n'.join(text(p) for p in doc.xpath('.//w:p',namespaces=N));(R/'logs/phase6r_manuscript_text.txt').write_text(full,encoding='utf-8')
ck('All image embeds',sorted(doc.xpath('.//a:blip/@r:embed',namespaces=N))==sorted(base.xpath('.//a:blip/@r:embed',namespaces=N)))
ck('Section properties',[tree(x) for x in doc.xpath('.//w:sectPr',namespaces=N)]==[tree(x) for x in base.xpath('.//w:sectPr',namespaces=N)])
ck('OMML formulas',[tree(x) for x in doc.xpath('.//m:oMath',namespaces=N)]==[tree(x) for x in base.xpath('.//m:oMath',namespaces=N)])
ck('Scientific table values',[text(t) for t in doc.xpath('.//w:tbl',namespaces=N)][3:]==[text(t) for t in base.xpath('.//w:tbl',namespaces=N)][3:])
for n,b in bp.items():
 if n.startswith(('word/header','word/footer')) and n.endswith('.xml'):
  old=E.fromstring(b);new=E.fromstring(cp[n]);ck('Header/footer field structure:'+n,old.xpath('.//w:instrText/text()',namespaces=N)==new.xpath('.//w:instrText/text()',namespaces=N))
for row in csv.DictReader((R/'results/metrics_final.csv').open()):
 for k in ['RMSE','MAE','MAPE','R2','Directional_Accuracy']:ck('exact metric:'+row['Model']+':'+k,row[k] in full)
for row in csv.DictReader((R/'results/baseline_metrics.csv').open()):
 for k in ['RMSE','MAE','MAPE','R2','Directional_Accuracy']:ck('exact baseline:'+k,row[k] in full)
hp=load(R/'results/hyperparameters_final.json')
for name,x in hp['models'].items():
 for k,v in x['parameters'].items():ck('configuration:'+name+':'+k,str(v) in full)
for col in hp['feature_columns']:ck('feature:'+col,col in full)
for v in hp['counts'].values():ck('count:'+str(v),str(v) in full)
ck('No internal phase/repair language',not re.search(r'Phase\s*[45]|dalam kode yang diperbaiki|persetujuan pembimbing belum|external verification required|audit found|canonical artifact',full,re.I))
ck('No field errors',not any(t in full for t in ['Error!','Kesalahan!','Bookmark not defined','Reference source not found']))
paras=[text(p) for p in list(body) if p.tag.endswith('}p')];start=paras.index('DAFTAR PUSTAKA');end=paras.index('LAMPIRAN');bib=[x for x in paras[start+1:end] if x.strip()];expected=[x['final_bibliography_entry'] for x in load(R/'logs/phase6_manuscript_changes.json')['reference_actions'] if x.get('final_bibliography_entry')];ck('Audited bibliography selection',sorted(bib)==sorted(expected),len(bib))
for title,next_title in [('DAFTAR ISI','DAFTAR GAMBAR'),('DAFTAR GAMBAR','DAFTAR TABEL'),('DAFTAR TABEL','DAFTAR LAMPIRAN'),('DAFTAR LAMPIRAN','BAB I PENDAHULUAN')]:
 start=paras.index(title);end=paras.index(next_title);entries=[x for x in paras[start+1:end] if x.strip()];ck('Populated '+title,bool(entries),entries)
ck('One cover',sum(text(x)==text(base.find('w:body',N)[0]) for x in list(body)[:next(i for i,x in enumerate(body) if text(x)=='LEMBAR PENGESAHAN')])==1)
info=load(R/'logs/phase6r_word_render.json');ck('Native Word saved',info.get('save') and info.get('field_update'));ck('Word closed cleanly',info.get('closed_cleanly'))
result={'phase':'6R','post_word_status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','sha256':sha(W),'checks_passed':sum(x['pass'] for x in checks),'checks_total':len(checks),'checks':checks,'styles':style_rows,'byte_changed_package_parts':[n for n,b in bp.items() if cp.get(n)!=b],'visual_gate':'PENDING'}
(R/'logs/phase6r_post_word_verification.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');style=load(R/'logs/phase6r_style_diff.json');style['post_word_status']='PASS' if all(x['unchanged'] for x in style_rows) else 'FAIL';style['post_word_guarded_styles']=style_rows;style['post_word_styles_xml_byte_identical']=cp['word/styles.xml']==bp['word/styles.xml'];(R/'logs/phase6r_style_diff.json').write_text(json.dumps(style,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:result[k] for k in ['post_word_status','sha256','checks_passed','checks_total','byte_changed_package_parts']}));print('FAILURES',[(x['name'],x['detail']) for x in checks if not x['pass']])