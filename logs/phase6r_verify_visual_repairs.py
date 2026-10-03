from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import hashlib,json,csv,re
R=Path('E:/Thesis');N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def parts(p):
 with ZipFile(p) as z:assert z.testzip() is None;return {n:z.read(n) for n in z.namelist()}
def text(e):return ''.join(e.xpath('.//w:t/text()',namespaces=N))
def tree(e):
 if e is None:return None
 return (e.tag,tuple(sorted((k,v) for k,v in e.attrib.items() if not k.rsplit('}',1)[-1].startswith('rsid'))),e.text if (e.text or '').strip() else None,tuple(tree(c) for c in e if c.tag.rsplit('}',1)[-1] not in ['rsid','lastRenderedPageBreak']))
a=parts(R/'logs/phase6r_before_visual_repairs.docx');b=parts(R/'working/SKRIPSI_MASTER_WORKING.docx');ad=E.fromstring(a['word/document.xml']);bd=E.fromstring(b['word/document.xml']);checks=[]
def ck(n,p,detail=None):checks.append({'name':n,'pass':bool(p),'detail':detail})
for f,h in load(R/'logs/phase6_preconditions.json')['sha256'].items():
 if f!='working/SKRIPSI_MASTER_WORKING.docx':ck('protected:'+f,sha(R/f)==h)
for f,h in load(R/'logs/phase6r_added_sources.json')['sha256'].items():ck('added_source:'+f,sha(R/f)==h)
ck('additional_diagram_zip',sha(R/'diagram.zip')==load(R/'logs/phase6r_continuation_added_input.json')['sha256'])
ast=E.fromstring(a['word/styles.xml']);bst=E.fromstring(b['word/styles.xml']);styles={x.get('{'+N['w']+'}styleId'):x for x in bst if x.tag.endswith('}style')}
ck('same_style_count',len([x for x in ast if x.tag.endswith('}style')])==len(styles))
for x in ast:
 if x.tag.endswith('}style'):ck('unchanged_style:'+x.get('{'+N['w']+'}styleId'),tree(x)==tree(styles.get(x.get('{'+N['w']+'}styleId'))))
ck('91_formula_contents',len(bd.xpath('//m:oMath',namespaces=N))==91 and [tree(x) for x in ad.xpath('//m:oMath',namespaces=N)]==[tree(x) for x in bd.xpath('//m:oMath',namespaces=N)])
ck('all_table_values',[text(x) for x in ad.xpath('//w:tbl',namespaces=N)]==[text(x) for x in bd.xpath('//w:tbl',namespaces=N)])
def images(p,d):
 rs={x.get('Id'):x.get('Target') for x in E.fromstring(p['word/_rels/document.xml.rels'])};return [hashlib.sha256(p['word/'+rs[r]]).hexdigest() for r in d.xpath('//a:blip/@r:embed',namespaces=N)]
ck('all13_images_exact',images(a,ad)==images(b,bd) and len(images(b,bd))==13)
sections=bd.xpath('//w:sectPr',namespaces=N);ck('seven_scoped_sections',len(sections)==7)
for i,s in enumerate(sections):
 for k in ['pgSz']:
  ck(f'section{i+1}_'+k,tree(s.find('w:'+k,N))==tree(ad.xpath('//w:sectPr',namespaces=N)[0].find('w:'+k,N)))
 oldmargin=ad.xpath('//w:sectPr',namespaces=N)[0].find('w:pgMar',N);margin=s.find('w:pgMar',N);ck(f'section{i+1}_body_margins',all(margin.get('{'+N['w']+'}'+k)==oldmargin.get('{'+N['w']+'}'+k) for k in ['top','bottom','left','right','gutter']))
body=bd.find('w:body',N);paras=[text(x) for x in body if x.tag.endswith('}p')];full='\n'.join(text(x) for x in bd.xpath('//w:p',namespaces=N))
for file in ['metrics_final.csv','baseline_metrics.csv']:
 for row in csv.DictReader((R/'results'/file).open()):
  for k in ['RMSE','MAE','MAPE','R2','Directional_Accuracy']:ck('metric:'+row['Model']+':'+k,row[k] in full)
for t in ['PENDAHULUAN','TINJAUAN PUSTAKA','METODOLOGI PENELITIAN','HASIL DAN PEMBAHASAN','KESIMPULAN DAN SARAN']:
 p=next(x for x in body if text(x)==t);ck('direct_outline:'+t,p.find('w:pPr/w:numPr/w:numId',N) is not None and p.find('w:pPr/w:pStyle',N).get('{'+N['w']+'}val')=='Heading1')
bib=[text(x) for x in list(body)[next(i for i,x in enumerate(body) if text(x)=='DAFTAR PUSTAKA')+1:next(i for i,x in enumerate(body) if text(x)=='LAMPIRAN')] if text(x).strip()];expected=[x['final_bibliography_entry'] for x in load(R/'logs/phase6_manuscript_changes.json')['reference_actions'] if x.get('final_bibliography_entry')]+load(R/'logs/phase6r_diagram_insertion.json')['new_reference_entries'];ck('preserved26_plus2_bibliography',sorted(bib)==sorted(expected))
ck('local_word_spaces_fixed','(RMSE)mengukur' not in full and '(MAE)menghitung' not in full and '(RMSE) mengukur' in full and '(MAE) menghitung' in full)
ck('three_appendix_heading_styles',len(bd.xpath('//w:p[w:pPr/w:pStyle[@w:val="Phase6RAppendixEntry"]]',namespaces=N))==3)
info=load(R/'logs/phase6r_native_pagination_v2.json') if (R/'logs/phase6r_native_pagination_v2.json').exists() else {};native=[]
for title,next_title,expected_n in [('DAFTAR ISI','DAFTAR GAMBAR',57),('DAFTAR GAMBAR','DAFTAR TABEL',12),('DAFTAR TABEL','DAFTAR LAMPIRAN',13),('DAFTAR LAMPIRAN','PENDAHULUAN',3)]:
 entries=[x for x in paras[paras.index(title)+1:paras.index(next_title)] if x.strip()];native.append({'list':title,'entries':entries});ck('populated:'+title,len(entries)==expected_n and not any('No table of contents entries found' in x for x in entries),entries)
main=native[0]['entries']
for roman,title in zip(['I','II','III','IV','V'],['PENDAHULUAN','TINJAUAN PUSTAKA','METODOLOGI PENELITIAN','HASIL DAN PEMBAHASAN','KESIMPULAN DAN SARAN']):ck('native_chapter_PAGE_REF:'+roman,any(title in x and re.search(r'(?<![IV])'+roman+r'-1$',x) for x in main),[x for x in main if title in x])
ck('native_refresh_closed',info.get('saved') and info.get('fields_updated') and info.get('closed_cleanly'))
result={'status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','passed':sum(x['pass'] for x in checks),'total':len(checks),'working_sha256':sha(R/'working/SKRIPSI_MASTER_WORKING.docx'),'native_pages':info.get('pages'),'checks':checks,'lists':native,'final_PDF_visual_gate':'PENDING_NEW_EXPORT; old59pagePDF is historical QA only'}
(R/'logs/phase6r_visual_repairs_validation.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:result[k] for k in ['status','passed','total','working_sha256','native_pages']},indent=2));print('FAILURES',[(x['name'],x['detail']) for x in checks if not x['pass']])